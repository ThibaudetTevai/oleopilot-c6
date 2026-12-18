#pragma once

#include "driver/gpio.h"

// ============================================================================
// Brochage matériel — Carte KiCad indice K + Waveshare ESP32-C6-LCD-1.47
// Référence : esphome/SPEC-MATERIELLE-ESP32-C6.md
// ============================================================================

// Sondes & potentiomètres (ADC1)
#define PIN_SONDE_AMBIANCE  GPIO_NUM_0   // ADC1_CH0 : DS18B20 (1-Wire) ou CTN 10k B3435 (R8=4.7k)
#define PIN_CTN_CORPS       GPIO_NUM_1   // ADC1_CH1 : CTN corps optionnelle 10k B3950 (R9=2.2k)
#define PIN_POT_MODE        GPIO_NUM_2   // ADC1_CH2 : Potentiomètre MODE (PT1)
#define PIN_POT_TEMP        GPIO_NUM_3   // ADC1_CH3 : Potentiomètre TEMP (PT2)

// Voyants bicolore (LD1, cathode commune, actif HAUT) — UART0 désactivé !
#define PIN_LED_VERTE       GPIO_NUM_16  // État Wi-Fi / système
#define PIN_LED_ROUGE       GPIO_NUM_17  // Chauffe active / défaut

// Étage de puissance 230 V (actif HAUT)
#define PIN_RELAIS_RL1      GPIO_NUM_23  // Relais de sécurité Omron G2RL-1A-E
#define PIN_TRIAC_Q1        GPIO_NUM_20  // Optotriac zéro-crossing MOC3063M -> BTA16-600SW

// Fil pilote 6 ordres (actif BAS, impulsions 50 Hz)
#define PIN_FP_POS          GPIO_NUM_18  // Alternance positive (U4 PC817C)
#define PIN_FP_NEG          GPIO_NUM_19  // Alternance négative (U5 PC817C)

// Écran TFT 1,47" ST7789 (172 x 320, SPI, Portrait)
#define PIN_LCD_MOSI        GPIO_NUM_6
#define PIN_LCD_SCLK        GPIO_NUM_7
#define PIN_LCD_CS          GPIO_NUM_14
#define PIN_LCD_DC          GPIO_NUM_15
#define PIN_LCD_RST         GPIO_NUM_21
#define PIN_LCD_BL          GPIO_NUM_22

#define LCD_H_RES           172
#define LCD_V_RES           320
#define LCD_OFFSET_X        34
#define LCD_OFFSET_Y        0

// Périphériques embarqués Waveshare
#define PIN_RGB_LED         GPIO_NUM_8
#define PIN_BOOT_BTN        GPIO_NUM_9

// Limites métier & sécurité
#define TEMP_TARGET_MIN_C   7.0f
#define TEMP_TARGET_MAX_C   28.0f
#define TEMP_TARGET_DEFAULT 20.0f
#define TEMP_TARGET_STEP    0.5f

#define TEMP_RAW_MIN_VALID  (-10.0f)
#define TEMP_RAW_MAX_VALID  (60.0f)
#define TEMP_BODY_MAX_C     (85.0f)
