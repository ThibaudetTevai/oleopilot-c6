#include "app_state.h"
#include "board_pins.h"
#include "display_ui.h"
#include "heater_ctrl.h"
#include "temp_sensor.h"
#include "usb_console.h"
#include "web_server.h"
#include "wifi_mgr.h"

#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_log.h"
#include "esp_task_wdt.h"
#include "nvs_flash.h"

static const char *TAG = "main";

// Tâche de mesure de température (toutes les 2 s)
static void sensor_task(void *arg)
{
    (void)arg;
    while (1) {
        temp_sensor_poll();
        wifi_mgr_update_rssi();
        vTaskDelay(pdMS_TO_TICKS(1500));
    }
}

// Tâche sécurité, régulation, LED et écran (toutes les 250 ms, surveillée par WDT)
static void control_ui_task(void *arg)
{
    (void)arg;
    ESP_ERROR_CHECK(esp_task_wdt_add(NULL));

    uint32_t tick = 0;
    while (1) {
        heater_ctrl_update();
        if ((tick % 2) == 0) { // Rafraîchissement écran toutes les 500 ms
            display_ui_refresh();
        }
        esp_task_wdt_reset();
        tick++;
        vTaskDelay(pdMS_TO_TICKS(250));
    }
}

void app_main(void)
{
    ESP_LOGI(TAG, "Demarrage firmware Radiateur Acova TAQ-100-078-1 (ESP32-C6)");

    // 1. NVS (consigne + identifiants Wi-Fi)
    esp_err_t ret = nvs_flash_init();
    if (ret == ESP_ERR_NVS_NO_FREE_PAGES || ret == ESP_ERR_NVS_NEW_VERSION_FOUND) {
        ESP_ERROR_CHECK(nvs_flash_erase());
        ret = nvs_flash_init();
    }
    ESP_ERROR_CHECK(ret);

    // 2. Sécurité matérielle en tout premier (RL1 ouvert, Q1 coupé)
    ESP_ERROR_CHECK(app_state_init());
    ESP_ERROR_CHECK(heater_ctrl_init());
    ESP_ERROR_CHECK(temp_sensor_init());

    // 3. Écran TFT 1,47" Portrait 172x320
    ESP_ERROR_CHECK(display_ui_init());

    // 4. Wi-Fi STA + Serveur Web HTTP (port 80) + Console UART USB
    ESP_ERROR_CHECK(wifi_mgr_init());
    ESP_ERROR_CHECK(web_server_start());
    ESP_ERROR_CHECK(usb_console_start());

    // 5. Lancement des tâches métier
    xTaskCreate(sensor_task, "sensor_task", 4096, NULL, 5, NULL);
    xTaskCreate(control_ui_task, "ctrl_ui_task", 4096, NULL, 6, NULL);
}
