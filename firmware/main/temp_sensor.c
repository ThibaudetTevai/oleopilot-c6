#include "temp_sensor.h"
#include "app_state.h"
#include "board_pins.h"

#include <math.h>
#include <stdbool.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "driver/gpio.h"
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
#include "esp_log.h"
#include "esp_rom_sys.h"

static const char *TAG = "temp_sensor";

static adc_oneshot_unit_handle_t s_adc1 = NULL;
static adc_cali_handle_t s_cali = NULL;
static bool s_cali_ok = false;
static portMUX_TYPE s_ow_mux = portMUX_INITIALIZER_UNLOCKED;

// ----------------------------------------------------------------------------
// Protocole 1-Wire minimaliste et précis pour DS18B20 sur GPIO0
// ----------------------------------------------------------------------------
static void ow_prepare_gpio(void)
{
    gpio_config_t cfg = {
        .pin_bit_mask = (1ULL << PIN_SONDE_AMBIANCE),
        .mode = GPIO_MODE_INPUT_OUTPUT_OD,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE,
    };
    gpio_config(&cfg);
    gpio_set_level(PIN_SONDE_AMBIANCE, 1);
}

static bool ow_reset(void)
{
    int presence = 1;
    taskENTER_CRITICAL(&s_ow_mux);
    gpio_set_level(PIN_SONDE_AMBIANCE, 0);
    esp_rom_delay_us(480);
    gpio_set_level(PIN_SONDE_AMBIANCE, 1);
    esp_rom_delay_us(70);
    presence = gpio_get_level(PIN_SONDE_AMBIANCE);
    taskEXIT_CRITICAL(&s_ow_mux);
    esp_rom_delay_us(410);
    return (presence == 0);
}

static void ow_write_bit(uint8_t bit)
{
    taskENTER_CRITICAL(&s_ow_mux);
    gpio_set_level(PIN_SONDE_AMBIANCE, 0);
    if (bit) {
        esp_rom_delay_us(6);
        gpio_set_level(PIN_SONDE_AMBIANCE, 1);
        esp_rom_delay_us(64);
    } else {
        esp_rom_delay_us(60);
        gpio_set_level(PIN_SONDE_AMBIANCE, 1);
        esp_rom_delay_us(10);
    }
    taskEXIT_CRITICAL(&s_ow_mux);
}

static uint8_t ow_read_bit(void)
{
    uint8_t bit = 0;
    taskENTER_CRITICAL(&s_ow_mux);
    gpio_set_level(PIN_SONDE_AMBIANCE, 0);
    esp_rom_delay_us(6);
    gpio_set_level(PIN_SONDE_AMBIANCE, 1);
    esp_rom_delay_us(9);
    bit = (uint8_t)gpio_get_level(PIN_SONDE_AMBIANCE);
    esp_rom_delay_us(55);
    taskEXIT_CRITICAL(&s_ow_mux);
    return bit;
}

static void ow_write_byte(uint8_t data)
{
    for (int i = 0; i < 8; i++) {
        ow_write_bit((data >> i) & 0x01);
    }
}

static uint8_t ow_read_byte(void)
{
    uint8_t data = 0;
    for (int i = 0; i < 8; i++) {
        if (ow_read_bit()) {
            data |= (1U << i);
        }
    }
    return data;
}

static uint8_t ow_crc8(const uint8_t *addr, uint8_t len)
{
    uint8_t crc = 0;
    while (len--) {
        uint8_t inbyte = *addr++;
        for (uint8_t i = 8; i; i--) {
            uint8_t mix = (crc ^ inbyte) & 0x01;
            crc >>= 1;
            if (mix) crc ^= 0x8C;
            inbyte >>= 1;
        }
    }
    return crc;
}

static bool read_ds18b20(float *temp_out)
{
    ow_prepare_gpio();
    if (!ow_reset()) {
        return false;
    }

    ow_write_byte(0xCC); // Skip ROM
    ow_write_byte(0x44); // Convert T (12 bits = max 750 ms)
    vTaskDelay(pdMS_TO_TICKS(760));

    if (!ow_reset()) {
        return false;
    }

    ow_write_byte(0xCC); // Skip ROM
    ow_write_byte(0xBE); // Read Scratchpad

    uint8_t sp[9];
    for (int i = 0; i < 9; i++) {
        sp[i] = ow_read_byte();
    }

    if (ow_crc8(sp, 8) != sp[8]) {
        ESP_LOGW(TAG, "DS18B20 CRC invalide");
        return false;
    }

    int16_t raw = (int16_t)((sp[1] << 8) | sp[0]);
    if (raw == 0x0550) { // Valeur de reset 85.0 C -> ignorer
        return false;
    }

    float t = (float)raw / 16.0f;
    if (t < TEMP_RAW_MIN_VALID || t > TEMP_RAW_MAX_VALID) {
        ESP_LOGW(TAG, "DS18B20 hors plage brute : %.2f C", t);
        return false;
    }

    *temp_out = t;
    return true;
}

// ----------------------------------------------------------------------------
// Lecture ADC (repli CTN 10 kOhm B3435 sur GPIO0 + CTN corps optionnelle GPIO1)
// ----------------------------------------------------------------------------
static bool adc_read_mv(adc_channel_t ch, int *mv_out)
{
    if (!s_adc1) return false;

    int sum = 0;
    const int samples = 16;
    for (int i = 0; i < samples; i++) {
        int raw = 0;
        if (adc_oneshot_read(s_adc1, ch, &raw) != ESP_OK) {
            return false;
        }
        sum += raw;
    }
    int avg_raw = sum / samples;

    if (s_cali_ok) {
        return (adc_cali_raw_to_voltage(s_cali, avg_raw, mv_out) == ESP_OK);
    }
    *mv_out = (avg_raw * 3300) / 4095;
    return true;
}

static bool is_pin_floating(gpio_num_t pin, adc_channel_t ch)
{
    int mv_pd = 0, mv_pu = 0;

    gpio_set_pull_mode(pin, GPIO_PULLDOWN_ONLY);
    esp_rom_delay_us(200);
    bool ok1 = adc_read_mv(ch, &mv_pd);

    gpio_set_pull_mode(pin, GPIO_PULLUP_ONLY);
    esp_rom_delay_us(200);
    bool ok2 = adc_read_mv(ch, &mv_pu);

    gpio_set_pull_mode(pin, GPIO_FLOATING);
    esp_rom_delay_us(100);

    if (!ok1 || !ok2) return true;
    // Sur le PCB (R8=4,7k / R9=2,2k + CTN), les pull internes (~45k) font varier la tension de < 400 mV.
    // Une broche flottante hors PCB bascule de ~0 V à ~3,3 V (> 1000 mV d'écart).
    return ((mv_pu - mv_pd) > 800);
}

static bool compute_ntc_temp(int mv, float r_pullup, float r25, float beta, float *temp_out)
{
    if (mv < 150 || mv > 3120) {
        return false; // Court-circuit ou sonde absente / débranchée (~3,3 V)
    }
    float v = (float)mv / 1000.0f;
    const float vcc = 3.3f;
    if (v >= vcc - 0.05f) return false;

    float r_ntc = r_pullup * v / (vcc - v);
    if (r_ntc <= 10.0f) return false;

    float inv_t = (1.0f / 298.15f) + (logf(r_ntc / r25) / beta);
    *temp_out = (1.0f / inv_t) - 273.15f;
    return true;
}

static void configure_adc_channel(adc_channel_t ch)
{
    adc_oneshot_chan_cfg_t ch_cfg = {
        .atten = ADC_ATTEN_DB_12,
        .bitwidth = ADC_BITWIDTH_DEFAULT,
    };
    adc_oneshot_config_channel(s_adc1, ch, &ch_cfg);
}

esp_err_t temp_sensor_init(void)
{
    esp_log_level_set("gpio", ESP_LOG_WARN);

    adc_oneshot_unit_init_cfg_t unit_cfg = {
        .unit_id = ADC_UNIT_1,
    };
    esp_err_t err = adc_oneshot_new_unit(&unit_cfg, &s_adc1);
    if (err != ESP_OK) {
        return err;
    }

    configure_adc_channel(ADC_CHANNEL_1); // GPIO1 : CTN corps optionnelle

    adc_cali_curve_fitting_config_t cali_cfg = {
        .unit_id = ADC_UNIT_1,
        .atten = ADC_ATTEN_DB_12,
        .bitwidth = ADC_BITWIDTH_DEFAULT,
    };
    if (adc_cali_create_scheme_curve_fitting(&cali_cfg, &s_cali) == ESP_OK) {
        s_cali_ok = true;
    }

    ESP_LOGI(TAG, "Module sonde initialise (DS18B20 auto + repli CTN 10k B3435, cali=%d)", s_cali_ok);
    return ESP_OK;
}

void temp_sensor_poll(void)
{
    float temp_c = 0.0f;

    // 1) Essai DS18B20 sur GPIO0 (recommandé par la spec matérielle)
    if (read_ds18b20(&temp_c)) {
        app_state_set_temp(temp_c, true, SENSOR_DS18B20);
    } else {
        // 2) Repli CTN 10 kOhm B3435 sur GPIO0 (pull-up R8 = 4,7 kOhm)
        gpio_reset_pin(PIN_SONDE_AMBIANCE);
        configure_adc_channel(ADC_CHANNEL_0);
        int mv = 0;
        if (!is_pin_floating(PIN_SONDE_AMBIANCE, ADC_CHANNEL_0) &&
            adc_read_mv(ADC_CHANNEL_0, &mv) &&
            compute_ntc_temp(mv, 4700.0f, 10000.0f, 3435.0f, &temp_c) &&
            temp_c >= TEMP_RAW_MIN_VALID && temp_c <= TEMP_RAW_MAX_VALID) {
            app_state_set_temp(temp_c, true, SENSOR_CTN_10K);
        } else {
            app_state_set_temp(0.0f, false, SENSOR_NONE);
        }
    }

    // 3) CTN corps radiateur optionnelle sur GPIO1 (pull-up R9 = 2,2 kOhm, CTN 10k B3950)
    int body_mv = 0;
    float body_c = 0.0f;
    if (!is_pin_floating(PIN_CTN_CORPS, ADC_CHANNEL_1) &&
        adc_read_mv(ADC_CHANNEL_1, &body_mv) &&
        compute_ntc_temp(body_mv, 2200.0f, 10000.0f, 3950.0f, &body_c)) {
        bool overtemp = (body_c >= TEMP_BODY_MAX_C);
        if (overtemp) {
            ESP_LOGE(TAG, "SURCHAUFFE CORPS RADIATEUR : %.1f C (limite %.1f C)", body_c, TEMP_BODY_MAX_C);
        }
        app_state_set_body_temp(body_c, true, overtemp);
    } else {
        app_state_set_body_temp(0.0f, false, false);
    }
}
