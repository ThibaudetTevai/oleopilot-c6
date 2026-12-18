#pragma once

#include "esp_err.h"

esp_err_t wifi_mgr_init(void);
esp_err_t wifi_mgr_connect_new(const char *ssid, const char *password);
esp_err_t wifi_mgr_forget(void);
void wifi_mgr_update_rssi(void);
