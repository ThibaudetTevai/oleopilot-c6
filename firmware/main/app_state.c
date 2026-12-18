#include "app_state.h"
#include "board_pins.h"

#include <math.h>
#include <string.h>
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "nvs.h"
#include "nvs_flash.h"
#include "esp_log.h"

static const char *TAG = "app_state";
static const char *NVS_NS_APP  = "radiateur";
static const char *NVS_NS_WIFI = "wifi_cfg";

static SemaphoreHandle_t s_mutex = NULL;
static app_snapshot_t s_state = {
    .current_temp_c = 0.0f,
    .temp_valid = false,
    .sensor_type = SENSOR_NONE,
    .body_temp_c = 0.0f,
    .body_present = false,
    .body_overtemp = false,
    .target_temp_c = TEMP_TARGET_DEFAULT,
    .relay_closed = false,
    .heating_active = false,
    .safety_fault = true,
    .wifi_state = WIFI_STATE_UNCONFIGURED,
    .wifi_ssid = {0},
    .ip_str = "0.0.0.0",
    .wifi_rssi = 0,
};

static float clamp_and_round_target(float v)
{
    if (v < TEMP_TARGET_MIN_C) v = TEMP_TARGET_MIN_C;
    if (v > TEMP_TARGET_MAX_C) v = TEMP_TARGET_MAX_C;
    // Arrondi au pas de 0,5 °C
    return roundf(v * 2.0f) * 0.5f;
}

esp_err_t app_state_init(void)
{
    s_mutex = xSemaphoreCreateMutex();
    if (!s_mutex) {
        return ESP_ERR_NO_MEM;
    }

    // Charger la consigne sauvegardée si présente
    nvs_handle_t h;
    if (nvs_open(NVS_NS_APP, NVS_READONLY, &h) == ESP_OK) {
        int32_t target_x10 = 0;
        if (nvs_get_i32(h, "target_x10", &target_x10) == ESP_OK) {
            s_state.target_temp_c = clamp_and_round_target((float)target_x10 / 10.0f);
            ESP_LOGI(TAG, "Consigne chargee depuis NVS : %.1f C", s_state.target_temp_c);
        }
        nvs_close(h);
    }

    // Charger le SSID pour l'affichage initial
    char ssid[33] = {0};
    char pass[65] = {0};
    if (app_state_load_wifi_creds(ssid, sizeof(ssid), pass, sizeof(pass)) == ESP_OK && ssid[0] != '\0') {
        strncpy(s_state.wifi_ssid, ssid, sizeof(s_state.wifi_ssid) - 1);
        s_state.wifi_state = WIFI_STATE_CONNECTING;
    }

    return ESP_OK;
}

void app_state_get_snapshot(app_snapshot_t *out)
{
    if (!out) return;
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    *out = s_state;
    xSemaphoreGive(s_mutex);
}

void app_state_set_temp(float temp_c, bool valid, sensor_type_t type)
{
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.current_temp_c = temp_c;
    s_state.temp_valid = valid;
    s_state.sensor_type = type;
    xSemaphoreGive(s_mutex);
}

void app_state_set_body_temp(float temp_c, bool present, bool overtemp)
{
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.body_temp_c = temp_c;
    s_state.body_present = present;
    s_state.body_overtemp = overtemp;
    xSemaphoreGive(s_mutex);
}

void app_state_set_heater(bool relay_closed, bool heating_active, bool safety_fault)
{
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.relay_closed = relay_closed;
    s_state.heating_active = heating_active;
    s_state.safety_fault = safety_fault;
    xSemaphoreGive(s_mutex);
}

static void save_target_nvs(float target_c)
{
    nvs_handle_t h;
    if (nvs_open(NVS_NS_APP, NVS_READWRITE, &h) == ESP_OK) {
        int32_t target_x10 = (int32_t)lroundf(target_c * 10.0f);
        nvs_set_i32(h, "target_x10", target_x10);
        nvs_commit(h);
        nvs_close(h);
    }
}

float app_state_set_target_temp(float target_c)
{
    float clamped = clamp_and_round_target(target_c);
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.target_temp_c = clamped;
    xSemaphoreGive(s_mutex);
    save_target_nvs(clamped);
    return clamped;
}

float app_state_adjust_target_temp(float delta_c)
{
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    float next = clamp_and_round_target(s_state.target_temp_c + delta_c);
    s_state.target_temp_c = next;
    xSemaphoreGive(s_mutex);
    save_target_nvs(next);
    return next;
}

void app_state_set_wifi_status(wifi_state_t state, const char *ip_str, int8_t rssi)
{
    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.wifi_state = state;
    if (ip_str) {
        strncpy(s_state.ip_str, ip_str, sizeof(s_state.ip_str) - 1);
        s_state.ip_str[sizeof(s_state.ip_str) - 1] = '\0';
    } else if (state != WIFI_STATE_CONNECTED) {
        strncpy(s_state.ip_str, "0.0.0.0", sizeof(s_state.ip_str));
    }
    s_state.wifi_rssi = rssi;
    xSemaphoreGive(s_mutex);
}

esp_err_t app_state_save_wifi_creds(const char *ssid, const char *password)
{
    if (!ssid || ssid[0] == '\0') {
        return ESP_ERR_INVALID_ARG;
    }

    nvs_handle_t h;
    esp_err_t err = nvs_open(NVS_NS_WIFI, NVS_READWRITE, &h);
    if (err != ESP_OK) return err;

    err = nvs_set_str(h, "ssid", ssid);
    if (err == ESP_OK) {
        err = nvs_set_str(h, "pass", password ? password : "");
    }
    if (err == ESP_OK) {
        err = nvs_commit(h);
    }
    nvs_close(h);

    if (err == ESP_OK) {
        xSemaphoreTake(s_mutex, portMAX_DELAY);
        strncpy(s_state.wifi_ssid, ssid, sizeof(s_state.wifi_ssid) - 1);
        s_state.wifi_ssid[sizeof(s_state.wifi_ssid) - 1] = '\0';
        xSemaphoreGive(s_mutex);
    }
    return err;
}

esp_err_t app_state_load_wifi_creds(char *ssid_out, size_t ssid_len, char *pass_out, size_t pass_len)
{
    nvs_handle_t h;
    esp_err_t err = nvs_open(NVS_NS_WIFI, NVS_READONLY, &h);
    if (err != ESP_OK) return err;

    size_t s_len = ssid_len;
    err = nvs_get_str(h, "ssid", ssid_out, &s_len);
    if (err == ESP_OK && pass_out && pass_len > 0) {
        size_t p_len = pass_len;
        esp_err_t p_err = nvs_get_str(h, "pass", pass_out, &p_len);
        if (p_err != ESP_OK) {
            pass_out[0] = '\0';
        }
    }
    nvs_close(h);
    return err;
}

esp_err_t app_state_clear_wifi_creds(void)
{
    nvs_handle_t h;
    esp_err_t err = nvs_open(NVS_NS_WIFI, NVS_READWRITE, &h);
    if (err == ESP_OK) {
        nvs_erase_all(h);
        nvs_commit(h);
        nvs_close(h);
    }

    xSemaphoreTake(s_mutex, portMAX_DELAY);
    s_state.wifi_ssid[0] = '\0';
    strncpy(s_state.ip_str, "0.0.0.0", sizeof(s_state.ip_str));
    s_state.wifi_state = WIFI_STATE_UNCONFIGURED;
    s_state.wifi_rssi = 0;
    xSemaphoreGive(s_mutex);
    return err;
}

const char *app_state_sensor_name(sensor_type_t type)
{
    switch (type) {
        case SENSOR_DS18B20: return "DS18B20";
        case SENSOR_CTN_10K: return "CTN 10k";
        default:             return "Absente";
    }
}

const char *app_state_wifi_name(wifi_state_t state)
{
    switch (state) {
        case WIFI_STATE_CONNECTED:    return "Connecte";
        case WIFI_STATE_CONNECTING:   return "Connexion...";
        case WIFI_STATE_DISCONNECTED: return "Deconnecte";
        default:                      return "Non configure";
    }
}
