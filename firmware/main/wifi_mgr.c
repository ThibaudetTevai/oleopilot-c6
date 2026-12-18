#include "wifi_mgr.h"
#include "app_state.h"

#include <string.h>
#include "freertos/FreeRTOS.h"
#include "freertos/timers.h"
#include "esp_wifi.h"
#include "esp_event.h"
#include "esp_netif.h"
#include "esp_log.h"

static const char *TAG = "wifi_mgr";

static bool s_has_creds = false;
static bool s_started = false;
static TimerHandle_t s_reconnect_timer = NULL;

static void reconnect_timer_cb(TimerHandle_t timer)
{
    (void)timer;
    if (s_has_creds && s_started) {
        app_state_set_wifi_status(WIFI_STATE_CONNECTING, NULL, 0);
        esp_wifi_connect();
    }
}

static void wifi_event_handler(void *arg, esp_event_base_t event_base,
                               int32_t event_id, void *event_data)
{
    (void)arg;
    if (event_base == WIFI_EVENT) {
        switch (event_id) {
            case WIFI_EVENT_STA_START:
                s_started = true;
                if (s_has_creds) {
                    app_state_set_wifi_status(WIFI_STATE_CONNECTING, NULL, 0);
                    esp_wifi_connect();
                }
                break;

            case WIFI_EVENT_STA_DISCONNECTED: {
                wifi_event_sta_disconnected_t *ev = (wifi_event_sta_disconnected_t *)event_data;
                ESP_LOGW(TAG, "Wi-Fi deconnecte (raison=%d)", ev ? ev->reason : -1);
                if (s_has_creds) {
                    app_state_set_wifi_status(WIFI_STATE_DISCONNECTED, NULL, 0);
                    if (s_reconnect_timer) {
                        xTimerReset(s_reconnect_timer, 0);
                    }
                } else {
                    app_state_set_wifi_status(WIFI_STATE_UNCONFIGURED, NULL, 0);
                }
                break;
            }

            default:
                break;
        }
    } else if (event_base == IP_EVENT && event_id == IP_EVENT_STA_GOT_IP) {
        ip_event_got_ip_t *event = (ip_event_got_ip_t *)event_data;
        char ip_buf[16];
        snprintf(ip_buf, sizeof(ip_buf), IPSTR, IP2STR(&event->ip_info.ip));

        wifi_ap_record_t ap_info;
        int8_t rssi = 0;
        if (esp_wifi_sta_get_ap_info(&ap_info) == ESP_OK) {
            rssi = ap_info.rssi;
        }

        ESP_LOGI(TAG, "Wi-Fi connecte ! IP = %s (RSSI %d dBm)", ip_buf, rssi);
        app_state_set_wifi_status(WIFI_STATE_CONNECTED, ip_buf, rssi);
    }
}

static esp_err_t apply_sta_config(const char *ssid, const char *password)
{
    wifi_config_t wifi_cfg = {0};
    strncpy((char *)wifi_cfg.sta.ssid, ssid, sizeof(wifi_cfg.sta.ssid) - 1);
    if (password && password[0] != '\0') {
        strncpy((char *)wifi_cfg.sta.password, password, sizeof(wifi_cfg.sta.password) - 1);
        wifi_cfg.sta.threshold.authmode = WIFI_AUTH_WPA_WPA2_PSK;
    } else {
        wifi_cfg.sta.threshold.authmode = WIFI_AUTH_OPEN;
    }
    wifi_cfg.sta.pmf_cfg.capable = true;
    wifi_cfg.sta.pmf_cfg.required = false;

    return esp_wifi_set_config(WIFI_IF_STA, &wifi_cfg);
}

esp_err_t wifi_mgr_init(void)
{
    ESP_ERROR_CHECK(esp_netif_init());
    ESP_ERROR_CHECK(esp_event_loop_create_default());
    esp_netif_create_default_wifi_sta();

    wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_wifi_init(&cfg));

    ESP_ERROR_CHECK(esp_event_handler_instance_register(
        WIFI_EVENT, ESP_EVENT_ANY_ID, &wifi_event_handler, NULL, NULL));
    ESP_ERROR_CHECK(esp_event_handler_instance_register(
        IP_EVENT, IP_EVENT_STA_GOT_IP, &wifi_event_handler, NULL, NULL));

    s_reconnect_timer = xTimerCreate("wifi_reconn", pdMS_TO_TICKS(5000), pdFALSE, NULL, reconnect_timer_cb);

    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));

    char ssid[33] = {0};
    char pass[65] = {0};
    if (app_state_load_wifi_creds(ssid, sizeof(ssid), pass, sizeof(pass)) == ESP_OK && ssid[0] != '\0') {
        s_has_creds = true;
        ESP_ERROR_CHECK(apply_sta_config(ssid, pass));
        ESP_LOGI(TAG, "Identifiants Wi-Fi charges depuis NVS (SSID='%s')", ssid);
    } else {
        s_has_creds = false;
        app_state_set_wifi_status(WIFI_STATE_UNCONFIGURED, NULL, 0);
        ESP_LOGI(TAG, "Aucun Wi-Fi configure. Utilisez la console USB : wifi <SSID> <MOT_DE_PASSE>");
    }

    ESP_ERROR_CHECK(esp_wifi_start());
    return ESP_OK;
}

esp_err_t wifi_mgr_connect_new(const char *ssid, const char *password)
{
    if (!ssid || ssid[0] == '\0') {
        return ESP_ERR_INVALID_ARG;
    }

    esp_err_t err = app_state_save_wifi_creds(ssid, password);
    if (err != ESP_OK) return err;

    s_has_creds = true;
    if (s_reconnect_timer) {
        xTimerStop(s_reconnect_timer, 0);
    }

    esp_wifi_disconnect();
    err = apply_sta_config(ssid, password);
    if (err != ESP_OK) return err;

    app_state_set_wifi_status(WIFI_STATE_CONNECTING, NULL, 0);
    return esp_wifi_connect();
}

esp_err_t wifi_mgr_forget(void)
{
    s_has_creds = false;
    if (s_reconnect_timer) {
        xTimerStop(s_reconnect_timer, 0);
    }
    esp_wifi_disconnect();
    return app_state_clear_wifi_creds();
}

void wifi_mgr_update_rssi(void)
{
    app_snapshot_t snap;
    app_state_get_snapshot(&snap);
    if (snap.wifi_state == WIFI_STATE_CONNECTED) {
        wifi_ap_record_t ap_info;
        if (esp_wifi_sta_get_ap_info(&ap_info) == ESP_OK) {
            app_state_set_wifi_status(WIFI_STATE_CONNECTED, snap.ip_str, ap_info.rssi);
        }
    }
}
