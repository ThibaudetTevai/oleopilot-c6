#pragma once

#include <stdbool.h>
#include <stdint.h>
#include "esp_err.h"

typedef enum {
    SENSOR_NONE = 0,
    SENSOR_DS18B20,
    SENSOR_CTN_10K
} sensor_type_t;

typedef enum {
    WIFI_STATE_UNCONFIGURED = 0,
    WIFI_STATE_CONNECTING,
    WIFI_STATE_CONNECTED,
    WIFI_STATE_DISCONNECTED
} wifi_state_t;

typedef struct {
    // Mesures & consigne
    float current_temp_c;
    bool temp_valid;
    sensor_type_t sensor_type;

    float body_temp_c;
    bool body_present;
    bool body_overtemp;

    float target_temp_c;

    // Étage de puissance
    bool relay_closed;
    bool heating_active;
    bool safety_fault;

    // Réseau Wi-Fi
    wifi_state_t wifi_state;
    char wifi_ssid[33];
    char ip_str[16];
    int8_t wifi_rssi;
} app_snapshot_t;

esp_err_t app_state_init(void);
void app_state_get_snapshot(app_snapshot_t *out);

void app_state_set_temp(float temp_c, bool valid, sensor_type_t type);
void app_state_set_body_temp(float temp_c, bool present, bool overtemp);
void app_state_set_heater(bool relay_closed, bool heating_active, bool safety_fault);

float app_state_set_target_temp(float target_c);
float app_state_adjust_target_temp(float delta_c);

void app_state_set_wifi_status(wifi_state_t state, const char *ip_str, int8_t rssi);
esp_err_t app_state_save_wifi_creds(const char *ssid, const char *password);
esp_err_t app_state_load_wifi_creds(char *ssid_out, size_t ssid_len, char *pass_out, size_t pass_len);
esp_err_t app_state_clear_wifi_creds(void);

const char *app_state_sensor_name(sensor_type_t type);
const char *app_state_wifi_name(wifi_state_t state);
