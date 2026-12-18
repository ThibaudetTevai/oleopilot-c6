#include "display_ui.h"
#include "app_state.h"
#include "board_pins.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "driver/ledc.h"
#include "driver/spi_master.h"
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_ops.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_log.h"

static const char *TAG = "display_ui";

static esp_lcd_panel_handle_t s_panel = NULL;
static uint16_t *s_fb = NULL; // Framebuffer 172 x 320 x 2 = 110 080 octets

// Conversion RGB888 -> RGB565 big-endian (ordre SPI ST7789)
static inline uint16_t rgb565(uint8_t r, uint8_t g, uint8_t b)
{
    uint16_t c = (uint16_t)(((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3));
    return (uint16_t)((c >> 8) | (c << 8));
}

// Palette sombre haute lisibilité pour dalle IPS 1,47"
static uint16_t COL_BG;
static uint16_t COL_CARD;
static uint16_t COL_BORDER;
static uint16_t COL_TEXT;
static uint16_t COL_MUTED;
static uint16_t COL_CYAN;
static uint16_t COL_GREEN;
static uint16_t COL_AMBER;
static uint16_t COL_ORANGE;
static uint16_t COL_RED;
static uint16_t COL_PILL_HEAT;
static uint16_t COL_PILL_IDLE;
static uint16_t COL_PILL_ERR;

static void init_palette(void)
{
    COL_BG        = rgb565(11, 18, 32);
    COL_CARD      = rgb565(20, 30, 48);
    COL_BORDER    = rgb565(38, 56, 84);
    COL_TEXT      = rgb565(248, 250, 252);
    COL_MUTED     = rgb565(148, 163, 184);
    COL_CYAN      = rgb565(56, 189, 248);
    COL_GREEN     = rgb565(34, 197, 94);
    COL_AMBER     = rgb565(245, 158, 11);
    COL_ORANGE    = rgb565(249, 115, 22);
    COL_RED       = rgb565(239, 68, 68);
    COL_PILL_HEAT = rgb565(67, 32, 16);
    COL_PILL_IDLE = rgb565(22, 42, 66);
    COL_PILL_ERR  = rgb565(69, 20, 26);
}

// ----------------------------------------------------------------------------
// Primitives graphiques dans le framebuffer
// ----------------------------------------------------------------------------
static inline void put_px(int x, int y, uint16_t col)
{
    if (x >= 0 && x < LCD_H_RES && y >= 0 && y < LCD_V_RES) {
        s_fb[y * LCD_H_RES + x] = col;
    }
}

static void fill_screen(uint16_t col)
{
    for (int i = 0; i < LCD_H_RES * LCD_V_RES; i++) {
        s_fb[i] = col;
    }
}

static void fill_rect(int x, int y, int w, int h, uint16_t col)
{
    if (x < 0) { w += x; x = 0; }
    if (y < 0) { h += y; y = 0; }
    if (x + w > LCD_H_RES) w = LCD_H_RES - x;
    if (y + h > LCD_V_RES) h = LCD_V_RES - y;
    if (w <= 0 || h <= 0) return;

    for (int row = y; row < y + h; row++) {
        uint16_t *dst = &s_fb[row * LCD_H_RES + x];
        for (int i = 0; i < w; i++) {
            dst[i] = col;
        }
    }
}

static void draw_card(int x, int y, int w, int h, uint16_t fill, uint16_t border)
{
    // Rectangle à coins coupés doux (rayon 3 px)
    fill_rect(x + 2, y + 1, w - 4, h - 2, fill);
    fill_rect(x + 1, y + 2, w - 2, h - 4, fill);

    // Bordures
    fill_rect(x + 2, y, w - 4, 1, border);
    fill_rect(x + 2, y + h - 1, w - 4, 1, border);
    fill_rect(x, y + 2, 1, h - 4, border);
    fill_rect(x + w - 1, y + 2, 1, h - 4, border);

    put_px(x + 1, y + 1, border);
    put_px(x + w - 2, y + 1, border);
    put_px(x + 1, y + h - 2, border);
    put_px(x + w - 2, y + h - 2, border);
}

static void fill_circle(int cx, int cy, int r, uint16_t col)
{
    for (int dy = -r; dy <= r; dy++) {
        for (int dx = -r; dx <= r; dx++) {
            if (dx * dx + dy * dy <= r * r) {
                put_px(cx + dx, cy + dy, col);
            }
        }
    }
}

// ----------------------------------------------------------------------------
// Police bitmap 5x7 complète (ASCII 32..126) + symbole degré
// ----------------------------------------------------------------------------
static const uint8_t FONT5X7[95][5] = {
    {0x00,0x00,0x00,0x00,0x00}, // ' '
    {0x00,0x00,0x5F,0x00,0x00}, // '!'
    {0x00,0x07,0x00,0x07,0x00}, // '"'
    {0x14,0x7F,0x14,0x7F,0x14}, // '#'
    {0x24,0x2A,0x7F,0x2A,0x12}, // '$'
    {0x23,0x13,0x08,0x64,0x62}, // '%'
    {0x36,0x49,0x55,0x22,0x50}, // '&'
    {0x00,0x05,0x03,0x00,0x00}, // '''
    {0x00,0x1C,0x22,0x41,0x00}, // '('
    {0x00,0x41,0x22,0x1C,0x00}, // ')'
    {0x14,0x08,0x3E,0x08,0x14}, // '*'
    {0x08,0x08,0x3E,0x08,0x08}, // '+'
    {0x00,0x50,0x30,0x00,0x00}, // ','
    {0x08,0x08,0x08,0x08,0x08}, // '-'
    {0x00,0x60,0x60,0x00,0x00}, // '.'
    {0x20,0x10,0x08,0x04,0x02}, // '/'
    {0x3E,0x51,0x49,0x45,0x3E}, // '0'
    {0x00,0x42,0x7F,0x40,0x00}, // '1'
    {0x42,0x61,0x51,0x49,0x46}, // '2'
    {0x21,0x41,0x45,0x4B,0x31}, // '3'
    {0x18,0x14,0x12,0x7F,0x10}, // '4'
    {0x27,0x45,0x45,0x45,0x39}, // '5'
    {0x3C,0x4A,0x49,0x49,0x30}, // '6'
    {0x01,0x71,0x09,0x05,0x03}, // '7'
    {0x36,0x49,0x49,0x49,0x36}, // '8'
    {0x06,0x49,0x49,0x29,0x1E}, // '9'
    {0x00,0x36,0x36,0x00,0x00}, // ':'
    {0x00,0x56,0x36,0x00,0x00}, // ';'
    {0x08,0x14,0x22,0x41,0x00}, // '<'
    {0x14,0x14,0x14,0x14,0x14}, // '='
    {0x00,0x41,0x22,0x14,0x08}, // '>'
    {0x02,0x01,0x51,0x09,0x06}, // '?'
    {0x32,0x49,0x79,0x41,0x3E}, // '@'
    {0x7E,0x11,0x11,0x11,0x7E}, // 'A'
    {0x7F,0x49,0x49,0x49,0x36}, // 'B'
    {0x3E,0x41,0x41,0x41,0x22}, // 'C'
    {0x7F,0x41,0x41,0x22,0x1C}, // 'D'
    {0x7F,0x49,0x49,0x49,0x41}, // 'E'
    {0x7F,0x09,0x09,0x09,0x01}, // 'F'
    {0x3E,0x41,0x49,0x49,0x7A}, // 'G'
    {0x7F,0x08,0x08,0x08,0x7F}, // 'H'
    {0x00,0x41,0x7F,0x41,0x00}, // 'I'
    {0x20,0x40,0x41,0x3F,0x01}, // 'J'
    {0x7F,0x08,0x14,0x22,0x41}, // 'K'
    {0x7F,0x40,0x40,0x40,0x40}, // 'L'
    {0x7F,0x02,0x0C,0x02,0x7F}, // 'M'
    {0x7F,0x04,0x08,0x10,0x7F}, // 'N'
    {0x3E,0x41,0x41,0x41,0x3E}, // 'O'
    {0x7F,0x09,0x09,0x09,0x06}, // 'P'
    {0x3E,0x41,0x51,0x21,0x5E}, // 'Q'
    {0x7F,0x09,0x19,0x29,0x46}, // 'R'
    {0x46,0x49,0x49,0x49,0x31}, // 'S'
    {0x01,0x01,0x7F,0x01,0x01}, // 'T'
    {0x3F,0x40,0x40,0x40,0x3F}, // 'U'
    {0x1F,0x20,0x40,0x20,0x1F}, // 'V'
    {0x3F,0x40,0x38,0x40,0x3F}, // 'W'
    {0x63,0x14,0x08,0x14,0x63}, // 'X'
    {0x07,0x08,0x70,0x08,0x07}, // 'Y'
    {0x61,0x51,0x49,0x45,0x43}, // 'Z'
    {0x00,0x7F,0x41,0x41,0x00}, // '['
    {0x02,0x04,0x08,0x10,0x20}, // '\'
    {0x00,0x41,0x41,0x7F,0x00}, // ']'
    {0x04,0x02,0x01,0x02,0x04}, // '^'
    {0x40,0x40,0x40,0x40,0x40}, // '_'
    {0x00,0x01,0x02,0x04,0x00}, // '`'
    {0x20,0x54,0x54,0x54,0x78}, // 'a'
    {0x7F,0x48,0x44,0x44,0x38}, // 'b'
    {0x38,0x44,0x44,0x44,0x20}, // 'c'
    {0x38,0x44,0x44,0x48,0x7F}, // 'd'
    {0x38,0x54,0x54,0x54,0x18}, // 'e'
    {0x08,0x7E,0x09,0x01,0x02}, // 'f'
    {0x0C,0x52,0x52,0x52,0x3E}, // 'g'
    {0x7F,0x08,0x04,0x04,0x78}, // 'h'
    {0x00,0x44,0x7D,0x40,0x00}, // 'i'
    {0x20,0x40,0x44,0x3D,0x00}, // 'j'
    {0x7F,0x10,0x28,0x44,0x00}, // 'k'
    {0x00,0x41,0x7F,0x40,0x00}, // 'l'
    {0x7C,0x04,0x18,0x04,0x78}, // 'm'
    {0x7C,0x08,0x04,0x04,0x78}, // 'n'
    {0x38,0x44,0x44,0x44,0x38}, // 'o'
    {0x7C,0x14,0x14,0x14,0x08}, // 'p'
    {0x08,0x14,0x14,0x18,0x7C}, // 'q'
    {0x7C,0x08,0x04,0x04,0x08}, // 'r'
    {0x48,0x54,0x54,0x54,0x20}, // 's'
    {0x04,0x3F,0x44,0x40,0x20}, // 't'
    {0x3C,0x40,0x40,0x20,0x7C}, // 'u'
    {0x1C,0x20,0x40,0x20,0x1C}, // 'v'
    {0x3C,0x40,0x30,0x40,0x3C}, // 'w'
    {0x44,0x28,0x10,0x28,0x44}, // 'x'
    {0x0C,0x50,0x50,0x50,0x3C}, // 'y'
    {0x44,0x64,0x54,0x4C,0x44}, // 'z'
    {0x00,0x08,0x36,0x41,0x00}, // '{'
    {0x00,0x00,0x7F,0x00,0x00}, // '|'
    {0x00,0x41,0x36,0x08,0x00}, // '}'
    {0x06,0x09,0x09,0x06,0x00}, // '~' -> utilisé pour le symbole degré '°'
};

static int char_advance(char c, int scale)
{
    if (c == '.') return (3 * scale);
    return (6 * scale);
}

static int measure_text(const char *str, int scale)
{
    int w = 0;
    while (*str) {
        w += char_advance(*str++, scale);
    }
    return (w > 0) ? (w - scale) : 0;
}

static void draw_char(int x, int y, char c, int scale, uint16_t col)
{
    if (c < 32 || c > 126) c = '?';
    const uint8_t *glyph = FONT5X7[c - 32];
    int start_col = (c == '.') ? 1 : 0;
    int end_col   = (c == '.') ? 3 : 5;

    for (int col_i = start_col; col_i < end_col; col_i++) {
        uint8_t bits = glyph[col_i];
        for (int row = 0; row < 7; row++) {
            if (bits & (1U << row)) {
                fill_rect(x + (col_i - start_col) * scale, y + row * scale, scale, scale, col);
            }
        }
    }
}

static void draw_text(int x, int y, const char *str, int scale, uint16_t col)
{
    int cx = x;
    while (*str) {
        draw_char(cx, y, *str, scale, col);
        cx += char_advance(*str, scale);
        str++;
    }
}

static void draw_text_centered(int y, const char *str, int scale, uint16_t col)
{
    int w = measure_text(str, scale);
    draw_text((LCD_H_RES - w) / 2, y, str, scale, col);
}

// Rendu compact dédié pour adresse IP (tient sur 152 px même pour 192.168.100.254)
static void draw_ip_centered(int y, const char *ip, uint16_t col)
{
    int scale = 2;
    // Calcul largeur avec espacement serré (chiffre=10 px + 1 px, point=4 px + 1 px)
    int total_w = 0;
    for (const char *p = ip; *p; p++) {
        total_w += (*p == '.') ? 5 : 11;
    }
    if (total_w > 152) {
        // Repli échelle 1 si vraiment exceptionnel (ne devrait jamais arriver en IPv4)
        draw_text_centered(y + 3, ip, 1, col);
        return;
    }
    int cx = (LCD_H_RES - total_w) / 2;
    for (const char *p = ip; *p; p++) {
        draw_char(cx, y, *p, scale, col);
        cx += (*p == '.') ? 5 : 11;
    }
}

// ----------------------------------------------------------------------------
// Initialisation ST7789 (Waveshare ESP32-C6-LCD-1.47) + rétroéclairage PWM
// ----------------------------------------------------------------------------
static void backlight_init(void)
{
    ledc_timer_config_t timer_cfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .duty_resolution = LEDC_TIMER_8_BIT,
        .timer_num = LEDC_TIMER_0,
        .freq_hz = 5000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ledc_timer_config(&timer_cfg);

    ledc_channel_config_t ch_cfg = {
        .gpio_num = PIN_LCD_BL,
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0,
        .timer_sel = LEDC_TIMER_0,
        .duty = 220, // ~86 % luminosité confortable
        .hpoint = 0,
    };
    ledc_channel_config(&ch_cfg);
}

esp_err_t display_ui_init(void)
{
    init_palette();

    s_fb = (uint16_t *)calloc(LCD_H_RES * LCD_V_RES, sizeof(uint16_t));
    if (!s_fb) {
        ESP_LOGE(TAG, "Echec allocation framebuffer");
        return ESP_ERR_NO_MEM;
    }

    spi_bus_config_t buscfg = {
        .mosi_io_num = PIN_LCD_MOSI,
        .miso_io_num = -1,
        .sclk_io_num = PIN_LCD_SCLK,
        .quadwp_io_num = -1,
        .quadhd_io_num = -1,
        .max_transfer_sz = LCD_H_RES * LCD_V_RES * sizeof(uint16_t) + 64,
    };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));

    esp_lcd_panel_io_handle_t io_handle = NULL;
    esp_lcd_panel_io_spi_config_t io_config = {
        .dc_gpio_num = PIN_LCD_DC,
        .cs_gpio_num = PIN_LCD_CS,
        .pclk_hz = 40 * 1000 * 1000,
        .lcd_cmd_bits = 8,
        .lcd_param_bits = 8,
        .spi_mode = 0,
        .trans_queue_depth = 10,
    };
    ESP_ERROR_CHECK(esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_config, &io_handle));

    esp_lcd_panel_dev_config_t panel_config = {
        .reset_gpio_num = PIN_LCD_RST,
        .rgb_ele_order = LCD_RGB_ELEMENT_ORDER_RGB,
        .bits_per_pixel = 16,
    };
    ESP_ERROR_CHECK(esp_lcd_new_panel_st7789(io_handle, &panel_config, &s_panel));
    ESP_ERROR_CHECK(esp_lcd_panel_reset(s_panel));
    ESP_ERROR_CHECK(esp_lcd_panel_init(s_panel));
    ESP_ERROR_CHECK(esp_lcd_panel_invert_color(s_panel, true));
    ESP_ERROR_CHECK(esp_lcd_panel_set_gap(s_panel, LCD_OFFSET_X, LCD_OFFSET_Y));
    ESP_ERROR_CHECK(esp_lcd_panel_disp_on_off(s_panel, true));

    backlight_init();
    display_ui_refresh();

    ESP_LOGI(TAG, "Ecran ST7789 172x320 Portrait initialise");
    return ESP_OK;
}

// ----------------------------------------------------------------------------
// Rendu complet de l'interface Portrait 172 x 320
// ----------------------------------------------------------------------------
void display_ui_refresh(void)
{
    if (!s_panel || !s_fb) return;

    app_snapshot_t s;
    app_state_get_snapshot(&s);

    fill_screen(COL_BG);

    // ------------------------------------------------------------------------
    // 1. Bandeau haut : Statut Wi-Fi (y = 6..42)
    // ------------------------------------------------------------------------
    draw_card(6, 6, 160, 36, COL_CARD, COL_BORDER);

    uint16_t wifi_col = COL_MUTED;
    const char *wifi_lbl = "Pas Wi-Fi";
    switch (s.wifi_state) {
        case WIFI_STATE_CONNECTED:
            wifi_col = COL_GREEN;
            wifi_lbl = "Wi-Fi OK";
            break;
        case WIFI_STATE_CONNECTING:
            wifi_col = COL_AMBER;
            wifi_lbl = "Connexion";
            break;
        case WIFI_STATE_DISCONNECTED:
            wifi_col = COL_RED;
            wifi_lbl = "Hors ligne";
            break;
        default:
            wifi_col = COL_MUTED;
            wifi_lbl = "Pas Wi-Fi";
            break;
    }

    fill_circle(22, 24, 5, wifi_col);
    draw_text(36, 17, wifi_lbl, 2, wifi_col);

    // ------------------------------------------------------------------------
    // 2. Carte principale : Température actuelle (y = 48..166)
    // ------------------------------------------------------------------------
    uint16_t temp_border = s.safety_fault ? COL_RED : (s.heating_active ? COL_ORANGE : COL_BORDER);
    draw_card(6, 48, 160, 118, COL_CARD, temp_border);
    draw_text_centered(58, "AMBIANTE", 1, COL_MUTED);

    char num_buf[16];
    uint16_t temp_col = COL_TEXT;
    if (s.temp_valid) {
        snprintf(num_buf, sizeof(num_buf), "%.1f", s.current_temp_c);
        temp_col = s.heating_active ? COL_ORANGE : COL_TEXT;
    } else {
        snprintf(num_buf, sizeof(num_buf), "--.-");
        temp_col = COL_RED;
    }

    // Choix dynamique d'échelle pour que la température remplisse la carte sans déborder
    int num_scale = (strlen(num_buf) <= 4) ? 5 : 4;
    int unit_scale = 3;
    int w_num = measure_text(num_buf, num_scale);
    int w_unit = measure_text("~C", unit_scale);
    int total_w = w_num + 4 + w_unit;
    int start_x = (LCD_H_RES - total_w) / 2;

    draw_text(start_x, 82, num_buf, num_scale, temp_col);
    draw_text(start_x + w_num + 4, 82, "~C", unit_scale, COL_MUTED);

    // Sous-ligne sonde
    char sensor_buf[24];
    if (s.body_overtemp) {
        snprintf(sensor_buf, sizeof(sensor_buf), "SURCHAUFFE CORPS!");
        draw_text_centered(146, sensor_buf, 1, COL_RED);
    } else if (s.temp_valid) {
        snprintf(sensor_buf, sizeof(sensor_buf), "Sonde : %s", app_state_sensor_name(s.sensor_type));
        draw_text_centered(146, sensor_buf, 1, COL_MUTED);
    } else {
        draw_text_centered(146, "SONDE ABSENTE", 1, COL_RED);
    }

    // ------------------------------------------------------------------------
    // 3. Carte Consigne + État de chauffe (y = 172..252)
    // ------------------------------------------------------------------------
    draw_card(6, 172, 160, 80, COL_CARD, COL_BORDER);
    draw_text_centered(180, "CONSIGNE", 1, COL_MUTED);

    char tgt_buf[16];
    snprintf(tgt_buf, sizeof(tgt_buf), "%.1f", s.target_temp_c);
    int wt_num = measure_text(tgt_buf, 3);
    int wt_unit = measure_text("~C", 2);
    int tx = (LCD_H_RES - (wt_num + 3 + wt_unit)) / 2;
    draw_text(tx, 193, tgt_buf, 3, COL_CYAN);
    draw_text(tx + wt_num + 3, 193, "~C", 2, COL_MUTED);

    // Pastille d'état chauffe
    const char *st_lbl = "VEILLE";
    uint16_t pill_bg = COL_PILL_IDLE;
    uint16_t pill_fg = COL_CYAN;
    if (s.safety_fault) {
        st_lbl = "DEFAUT";
        pill_bg = COL_PILL_ERR;
        pill_fg = COL_RED;
    } else if (s.heating_active) {
        st_lbl = "CHAUFFE";
        pill_bg = COL_PILL_HEAT;
        pill_fg = COL_ORANGE;
    }
    draw_card(26, 223, 120, 22, pill_bg, pill_fg);
    draw_text_centered(227, st_lbl, 2, pill_fg);

    // ------------------------------------------------------------------------
    // 4. Bandeau bas : Adresse IP (si connecté) ou aide USB (y = 258..314)
    // ------------------------------------------------------------------------
    draw_card(6, 258, 160, 56, COL_CARD, (s.wifi_state == WIFI_STATE_CONNECTED) ? COL_CYAN : COL_BORDER);

    if (s.wifi_state == WIFI_STATE_CONNECTED) {
        draw_text_centered(264, "ADRESSE IP", 1, COL_MUTED);
        draw_ip_centered(278, s.ip_str, COL_CYAN);

        char net_info[26];
        snprintf(net_info, sizeof(net_info), "%.13s %ddBm", s.wifi_ssid, (int)s.wifi_rssi);
        draw_text_centered(300, net_info, 1, COL_MUTED);
    } else {
        draw_text_centered(265, "CONFIG WIFI USB", 1, COL_AMBER);
        draw_text_centered(281, "wifi <SSID> <MDP>", 1, COL_TEXT);
        if (s.wifi_ssid[0] != '\0') {
            char ssid_line[26];
            snprintf(ssid_line, sizeof(ssid_line), "SSID: %.17s", s.wifi_ssid);
            draw_text_centered(298, ssid_line, 1, COL_MUTED);
        } else {
            draw_text_centered(298, "Port USB-C (CLI)", 1, COL_MUTED);
        }
    }

    // Envoi DMA du framebuffer complet (0 scintillement)
    esp_lcd_panel_draw_bitmap(s_panel, 0, 0, LCD_H_RES, LCD_V_RES, s_fb);
}
