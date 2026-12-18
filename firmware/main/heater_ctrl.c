#include "heater_ctrl.h"
#include "app_state.h"
#include "board_pins.h"

#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "driver/gpio.h"
#include "esp_timer.h"
#include "esp_log.h"

static const char *TAG = "heater_ctrl";

static bool s_relay_closed = false;
static bool s_triac_on = false;
static int64_t s_last_switch_us = 0;
static uint32_t s_led_tick = 0;

#define HYSTERESIS_HALF_C   0.2f
#define MIN_SWITCH_US       (5LL * 1000000LL) // 5 s mini entre bascules triac (zéro-crossing)
#define RELAY_SETTLE_MS     25                // >= 20 ms exigé par la spec matérielle

static void set_triac(bool on)
{
    if (s_triac_on != on) {
        gpio_set_level(PIN_TRIAC_Q1, on ? 1 : 0);
        s_triac_on = on;
        s_last_switch_us = esp_timer_get_time();
        ESP_LOGI(TAG, "Triac Q1 -> %s", on ? "ON" : "OFF");
    }
}

static void safe_open_relay(void)
{
    if (s_triac_on) {
        set_triac(false);
        vTaskDelay(pdMS_TO_TICKS(RELAY_SETTLE_MS));
    }
    if (s_relay_closed) {
        gpio_set_level(PIN_RELAIS_RL1, 0);
        s_relay_closed = false;
        ESP_LOGW(TAG, "Relais RL1 -> OUVERT (securite)");
    }
}

static void safe_close_relay(void)
{
    if (!s_relay_closed) {
        gpio_set_level(PIN_TRIAC_Q1, 0);
        s_triac_on = false;
        gpio_set_level(PIN_RELAIS_RL1, 1);
        s_relay_closed = true;
        vTaskDelay(pdMS_TO_TICKS(RELAY_SETTLE_MS));
        ESP_LOGI(TAG, "Relais RL1 -> FERME");
    }
}

esp_err_t heater_ctrl_init(void)
{
    // S'assurer que les sorties puissance démarrent à 0 avant activation
    gpio_set_level(PIN_TRIAC_Q1, 0);
    gpio_set_level(PIN_RELAIS_RL1, 0);
    gpio_set_level(PIN_LED_VERTE, 0);
    gpio_set_level(PIN_LED_ROUGE, 0);

    gpio_config_t out_cfg = {
        .pin_bit_mask = (1ULL << PIN_TRIAC_Q1) |
                        (1ULL << PIN_RELAIS_RL1) |
                        (1ULL << PIN_LED_VERTE) |
                        (1ULL << PIN_LED_ROUGE),
        .mode = GPIO_MODE_OUTPUT,
        .pull_up_en = GPIO_PULLUP_DISABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE,
    };
    esp_err_t err = gpio_config(&out_cfg);
    if (err != ESP_OK) return err;

    s_relay_closed = false;
    s_triac_on = false;
    s_last_switch_us = 0;

    app_state_set_heater(false, false, true);
    ESP_LOGI(TAG, "Controleur puissance initialise (RL1=OUVERT, Q1=OFF)");
    return ESP_OK;
}

void heater_ctrl_emergency_stop(void)
{
    safe_open_relay();
    app_state_set_heater(false, false, true);
}

void heater_ctrl_update(void)
{
    app_snapshot_t snap;
    app_state_get_snapshot(&snap);

    bool fault = (!snap.temp_valid) || snap.body_overtemp;

    if (fault) {
        safe_open_relay();
    } else {
        safe_close_relay();

        int64_t now = esp_timer_get_time();
        bool can_switch = (s_last_switch_us == 0) || ((now - s_last_switch_us) >= MIN_SWITCH_US);

        if (can_switch) {
            if (!s_triac_on && snap.current_temp_c <= (snap.target_temp_c - HYSTERESIS_HALF_C)) {
                set_triac(true);
            } else if (s_triac_on && snap.current_temp_c >= (snap.target_temp_c + HYSTERESIS_HALF_C)) {
                set_triac(false);
            }
        }
    }

    app_state_set_heater(s_relay_closed, s_triac_on, fault);

    // Mise à jour des voyants bicolores LD1 (appelé toutes les ~250 ms)
    s_led_tick++;
    bool led_v = false;
    if (snap.wifi_state == WIFI_STATE_CONNECTED) {
        led_v = true;
    } else if (snap.wifi_state == WIFI_STATE_CONNECTING || snap.wifi_state == WIFI_STATE_DISCONNECTED) {
        led_v = ((s_led_tick / 4) % 2) == 0; // Clignotement lent 1 Hz
    }
    gpio_set_level(PIN_LED_VERTE, led_v ? 1 : 0);

    bool led_r = false;
    if (fault) {
        led_r = (s_led_tick % 2) == 0; // Clignotement rapide 2 Hz = défaut
    } else {
        led_r = s_triac_on;
    }
    gpio_set_level(PIN_LED_ROUGE, led_r ? 1 : 0);
}
