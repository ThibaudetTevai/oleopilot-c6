#pragma once

#include "esp_err.h"

esp_err_t heater_ctrl_init(void);
void heater_ctrl_update(void);
void heater_ctrl_emergency_stop(void);
