#pragma once

#include "esp_err.h"

esp_err_t temp_sensor_init(void);
void temp_sensor_poll(void);
