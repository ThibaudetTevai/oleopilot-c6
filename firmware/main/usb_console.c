#include "usb_console.h"
#include "app_state.h"
#include "wifi_mgr.h"
#include "board_pins.h"

#include <ctype.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "driver/usb_serial_jtag.h"
#include "esp_log.h"

static char s_pending_ssid[33] = {0};
static char s_pending_pass[65] = {0};

static void cli_printf(const char *fmt, ...)
{
    char buf[384];
    va_list args;
    va_start(args, fmt);
    int len = vsnprintf(buf, sizeof(buf), fmt, args);
    va_end(args);
    if (len > 0) {
        if (len >= (int)sizeof(buf)) len = sizeof(buf) - 1;
        usb_serial_jtag_write_bytes((const uint8_t *)buf, (size_t)len, pdMS_TO_TICKS(100));
    }
}

static void print_help(void)
{
    cli_printf(
        "\r\n=== Radiateur Acova ESP32-C6 — Console USB ===\r\n"
        "  wifi <SSID> <MDP>   : Enregistre et connecte le Wi-Fi (guillemets acceptes)\r\n"
        "  ssid <SSID>         : Definit le SSID en attente\r\n"
        "  pass <MDP>          : Definit le mot de passe en attente\r\n"
        "  connect             : Connecte avec ssid + pass definis\r\n"
        "  temp <valeur>       : Regle la consigne (ex: temp 21.5)\r\n"
        "  status              : Affiche temperature, consigne, Wi-Fi et IP\r\n"
        "  forget              : Efface les identifiants Wi-Fi\r\n"
        "  help                : Affiche cette aide\r\n\r\n"
    );
}

static void print_status(void)
{
    app_snapshot_t s;
    app_state_get_snapshot(&s);
    cli_printf("\r\n--- Etat Radiateur Acova ---\r\n");
    if (s.temp_valid) {
        cli_printf("  Temperature : %.1f C (sonde: %s)\r\n", s.current_temp_c, app_state_sensor_name(s.sensor_type));
    } else {
        cli_printf("  Temperature : --.- C (DEFAUT / sonde absente)\r\n");
    }
    if (s.body_present) {
        cli_printf("  Corps rad.  : %.1f C%s\r\n", s.body_temp_c, s.body_overtemp ? " [SURCHAUFFE]" : "");
    }
    cli_printf("  Consigne    : %.1f C\r\n", s.target_temp_c);
    cli_printf("  Chauffe     : %s (RL1=%s, Q1=%s)\r\n",
               s.safety_fault ? "DEFAUT SECURITE" : (s.heating_active ? "ACTIVE" : "VEILLE"),
               s.relay_closed ? "FERME" : "OUVERT",
               s.heating_active ? "ON" : "OFF");
    cli_printf("  Wi-Fi       : %s\r\n", app_state_wifi_name(s.wifi_state));
    if (s.wifi_ssid[0] != '\0') {
        cli_printf("  SSID        : %s\r\n", s.wifi_ssid);
    }
    if (s.wifi_state == WIFI_STATE_CONNECTED) {
        cli_printf("  Adresse IP  : http://%s/ (RSSI %d dBm)\r\n", s.ip_str, s.wifi_rssi);
    }
    cli_printf("\r\n");
}

// Découpe une ligne en tokens (gère les guillemets "..." pour les espaces dans SSID/MDP)
static int tokenize(char *line, char *argv[], int max_args)
{
    int argc = 0;
    char *p = line;

    while (*p && argc < max_args) {
        while (*p && isspace((unsigned char)*p)) p++;
        if (!*p) break;

        if (*p == '"' || *p == '\'') {
            char quote = *p++;
            argv[argc++] = p;
            while (*p && *p != quote) p++;
            if (*p == quote) *p++ = '\0';
        } else {
            argv[argc++] = p;
            while (*p && !isspace((unsigned char)*p)) p++;
            if (*p) *p++ = '\0';
        }
    }
    return argc;
}

static void handle_command(char *line)
{
    char *argv[4] = {0};
    int argc = tokenize(line, argv, 4);
    if (argc == 0) return;

    if (strcasecmp(argv[0], "help") == 0 || strcmp(argv[0], "?") == 0) {
        print_help();
    } else if (strcasecmp(argv[0], "status") == 0) {
        print_status();
    } else if (strcasecmp(argv[0], "wifi") == 0) {
        if (argc < 2) {
            cli_printf("Usage : wifi <SSID> [MOT_DE_PASSE]\r\n");
            return;
        }
        const char *ssid = argv[1];
        const char *pass = (argc >= 3) ? argv[2] : "";
        cli_printf("Connexion au Wi-Fi '%s'...\r\n", ssid);
        esp_err_t err = wifi_mgr_connect_new(ssid, pass);
        if (err != ESP_OK) {
            cli_printf("Erreur Wi-Fi : %s\r\n", esp_err_to_name(err));
        }
    } else if (strcasecmp(argv[0], "ssid") == 0) {
        if (argc < 2) {
            cli_printf("Usage : ssid <SSID>\r\n");
            return;
        }
        strncpy(s_pending_ssid, argv[1], sizeof(s_pending_ssid) - 1);
        s_pending_ssid[sizeof(s_pending_ssid) - 1] = '\0';
        cli_printf("SSID defini : '%s' (tapez 'pass <MDP>' puis 'connect')\r\n", s_pending_ssid);
    } else if (strcasecmp(argv[0], "pass") == 0) {
        if (argc < 2) {
            s_pending_pass[0] = '\0';
            cli_printf("Mot de passe vide defini (reseau ouvert).\r\n");
        } else {
            strncpy(s_pending_pass, argv[1], sizeof(s_pending_pass) - 1);
            s_pending_pass[sizeof(s_pending_pass) - 1] = '\0';
            cli_printf("Mot de passe enregistre en memoire (tapez 'connect').\r\n");
        }
    } else if (strcasecmp(argv[0], "connect") == 0) {
        if (s_pending_ssid[0] == '\0') {
            cli_printf("Definissez d'abord le SSID avec : ssid <SSID>\r\n");
            return;
        }
        cli_printf("Connexion au Wi-Fi '%s'...\r\n", s_pending_ssid);
        wifi_mgr_connect_new(s_pending_ssid, s_pending_pass);
    } else if (strcasecmp(argv[0], "temp") == 0) {
        if (argc < 2) {
            cli_printf("Usage : temp <valeur> (entre %.1f et %.1f)\r\n", TEMP_TARGET_MIN_C, TEMP_TARGET_MAX_C);
            return;
        }
        float val = strtof(argv[1], NULL);
        float applied = app_state_set_target_temp(val);
        cli_printf("Consigne reglee sur %.1f C\r\n", applied);
    } else if (strcasecmp(argv[0], "forget") == 0) {
        wifi_mgr_forget();
        cli_printf("Identifiants Wi-Fi effaces.\r\n");
    } else {
        cli_printf("Commande inconnue '%s'. Tapez 'help'.\r\n", argv[0]);
    }
}

static void console_task(void *arg)
{
    (void)arg;
    char line[160];
    size_t pos = 0;
    uint8_t ch = 0;

    vTaskDelay(pdMS_TO_TICKS(1500));
    print_help();
    cli_printf("> ");

    while (1) {
        int n = usb_serial_jtag_read_bytes(&ch, 1, pdMS_TO_TICKS(100));
        if (n <= 0) {
            continue;
        }

        if (ch == '\r' || ch == '\n') {
            usb_serial_jtag_write_bytes((const uint8_t *)"\r\n", 2, pdMS_TO_TICKS(50));
            line[pos] = '\0';
            if (pos > 0) {
                handle_command(line);
                pos = 0;
            }
            cli_printf("> ");
        } else if (ch == 0x08 || ch == 0x7F) { // Backspace / DEL
            if (pos > 0) {
                pos--;
                usb_serial_jtag_write_bytes((const uint8_t *)"\b \b", 3, pdMS_TO_TICKS(50));
            }
        } else if (ch >= 0x20 && ch < 0x7F) {
            if (pos < sizeof(line) - 1) {
                line[pos++] = (char)ch;
                usb_serial_jtag_write_bytes(&ch, 1, pdMS_TO_TICKS(50));
            }
        }
    }
}

esp_err_t usb_console_start(void)
{
    usb_serial_jtag_driver_config_t cfg = {
        .rx_buffer_size = 512,
        .tx_buffer_size = 512,
    };
    esp_err_t err = usb_serial_jtag_driver_install(&cfg);
    if (err != ESP_OK && err != ESP_ERR_INVALID_STATE) {
        return err;
    }

    BaseType_t ok = xTaskCreate(console_task, "usb_cli", 4096, NULL, 4, NULL);
    return (ok == pdPASS) ? ESP_OK : ESP_ERR_NO_MEM;
}
