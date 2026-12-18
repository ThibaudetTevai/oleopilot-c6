#include "web_server.h"
#include "app_state.h"
#include "board_pins.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "esp_http_server.h"
#include "esp_log.h"

static const char *TAG = "web_server";

static const char INDEX_HTML[] =
"<!DOCTYPE html><html lang=\"fr\"><head>"
"<meta charset=\"utf-8\">"
"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
"<title>Radiateur Acova</title>"
"<style>"
":root{--bg:#0b1220;--card:#141e30;--border:#24344d;--txt:#f8fafc;--muted:#94a3b8;--accent:#38bdf8;--heat:#f97316;--ok:#22c55e;--err:#ef4444;}"
"*{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;}"
"body{background:var(--bg);color:var(--txt);min-height:100vh;display:flex;align-items:center;justify-content:center;padding:16px;}"
".app{width:100%;max-width:400px;display:flex;flex-direction:column;gap:14px;}"
".hdr{display:flex;justify-content:space-between;align-items:center;padding:0 4px;}"
".hdr h1{font-size:1.15rem;font-weight:700;letter-spacing:.3px;}"
".pill{font-size:.78rem;font-weight:600;padding:4px 10px;border-radius:999px;background:#1e293b;color:var(--muted);}"
".pill.heat{background:rgba(249,115,22,.18);color:var(--heat);border:1px solid rgba(249,115,22,.4);}"
".pill.idle{background:rgba(56,189,248,.14);color:var(--accent);border:1px solid rgba(56,189,248,.35);}"
".pill.err{background:rgba(239,68,68,.18);color:var(--err);border:1px solid rgba(239,68,68,.4);}"
".card{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:20px;text-align:center;}"
".lbl{font-size:.78rem;text-transform:uppercase;letter-spacing:1.2px;color:var(--muted);margin-bottom:6px;}"
".temp-now{font-size:3.6rem;font-weight:700;line-height:1.05;font-variant-numeric:tabular-nums;}"
".unit{font-size:1.6rem;color:var(--muted);font-weight:500;margin-left:4px;}"
".ctrl{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-top:10px;}"
".btn{width:68px;height:68px;border-radius:50%;border:1px solid var(--border);background:#1e293b;color:var(--txt);font-size:2rem;font-weight:600;cursor:pointer;transition:transform .08s,background .15s;user-select:none;-webkit-tap-highlight-color:transparent;}"
".btn:hover{background:#293952;}.btn:active{transform:scale(.93);background:var(--accent);color:#0b1220;}"
".target-val{font-size:2.4rem;font-weight:700;color:var(--accent);font-variant-numeric:tabular-nums;}"
".meta{display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:.82rem;color:var(--muted);text-align:left;}"
".meta div{background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:8px 10px;}"
".meta b{display:block;color:var(--txt);font-size:.9rem;margin-top:2px;}"
"</style></head><body>"
"<div class=\"app\">"
"  <div class=\"hdr\"><h1>Radiateur Acova</h1><span id=\"st\" class=\"pill\">Chargement...</span></div>"
"  <div class=\"card\">"
"    <div class=\"lbl\">Temp&eacute;rature actuelle</div>"
"    <div class=\"temp-now\"><span id=\"cur\">--.-</span><span class=\"unit\">&deg;C</span></div>"
"  </div>"
"  <div class=\"card\">"
"    <div class=\"lbl\">Temp&eacute;rature souhait&eacute;e</div>"
"    <div class=\"ctrl\">"
"      <button class=\"btn\" onclick=\"adj(-0.5)\" aria-label=\"Diminuer\">&minus;</button>"
"      <div class=\"target-val\"><span id=\"tgt\">--.-</span>&deg;C</div>"
"      <button class=\"btn\" onclick=\"adj(0.5)\" aria-label=\"Augmenter\">+</button>"
"    </div>"
"  </div>"
"  <div class=\"meta\">"
"    <div>Sonde<b id=\"sns\">--</b></div>"
"    <div>Wi-Fi<b id=\"net\">--</b></div>"
"  </div>"
"</div>"
"<script>"
"function render(d){"
"  document.getElementById('cur').textContent=d.temp_valid?d.temp.toFixed(1):'--.-';"
"  document.getElementById('tgt').textContent=d.target.toFixed(1);"
"  document.getElementById('sns').textContent=d.sensor;"
"  document.getElementById('net').textContent=d.ip+' ('+d.rssi+' dBm)';"
"  const st=document.getElementById('st');"
"  if(d.fault){st.textContent='D\\u00e9faut sonde';st.className='pill err';}"
"  else if(d.heating){st.textContent='En chauffe';st.className='pill heat';}"
"  else{st.textContent='En veille';st.className='pill idle';}"
"}"
"async function poll(){try{const r=await fetch('/api/status');if(r.ok)render(await r.json());}catch(e){}}"
"async function adj(delta){try{const r=await fetch('/api/target?delta='+delta,{method:'POST'});if(r.ok)render(await r.json());}catch(e){}}"
"poll();setInterval(poll,2000);"
"</script></body></html>";

static esp_err_t send_status_json(httpd_req_t *req)
{
    app_snapshot_t s;
    app_state_get_snapshot(&s);

    char json[384];
    int len = snprintf(
        json, sizeof(json),
        "{\"temp\":%.1f,\"temp_valid\":%s,\"sensor\":\"%s\","
        "\"target\":%.1f,\"heating\":%s,\"relay\":%s,\"fault\":%s,"
        "\"wifi_connected\":%s,\"ssid\":\"%s\",\"ip\":\"%s\",\"rssi\":%d}",
        s.current_temp_c,
        s.temp_valid ? "true" : "false",
        app_state_sensor_name(s.sensor_type),
        s.target_temp_c,
        s.heating_active ? "true" : "false",
        s.relay_closed ? "true" : "false",
        s.safety_fault ? "true" : "false",
        (s.wifi_state == WIFI_STATE_CONNECTED) ? "true" : "false",
        s.wifi_ssid,
        s.ip_str,
        (int)s.wifi_rssi
    );

    httpd_resp_set_type(req, "application/json");
    httpd_resp_set_hdr(req, "Cache-Control", "no-store");
    return httpd_resp_send(req, json, len);
}

static esp_err_t root_get_handler(httpd_req_t *req)
{
    httpd_resp_set_type(req, "text/html; charset=utf-8");
    return httpd_resp_send(req, INDEX_HTML, HTTPD_RESP_USE_STRLEN);
}

static esp_err_t status_get_handler(httpd_req_t *req)
{
    return send_status_json(req);
}

static esp_err_t target_post_handler(httpd_req_t *req)
{
    char query[96] = {0};
    char val_str[24] = {0};

    if (httpd_req_get_url_query_str(req, query, sizeof(query)) == ESP_OK) {
        if (httpd_query_key_value(query, "delta", val_str, sizeof(val_str)) == ESP_OK) {
            float delta = strtof(val_str, NULL);
            app_state_adjust_target_temp(delta);
        } else if (httpd_query_key_value(query, "value", val_str, sizeof(val_str)) == ESP_OK) {
            float value = strtof(val_str, NULL);
            app_state_set_target_temp(value);
        }
    }

    return send_status_json(req);
}

esp_err_t web_server_start(void)
{
    httpd_config_t config = HTTPD_DEFAULT_CONFIG();
    config.stack_size = 6144;
    config.lru_purge_enable = true;

    httpd_handle_t server = NULL;
    esp_err_t err = httpd_start(&server, &config);
    if (err != ESP_OK) {
        ESP_LOGE(TAG, "Impossible de demarrer le serveur HTTP : %s", esp_err_to_name(err));
        return err;
    }

    static const httpd_uri_t uri_root = {
        .uri = "/",
        .method = HTTP_GET,
        .handler = root_get_handler,
    };
    static const httpd_uri_t uri_status = {
        .uri = "/api/status",
        .method = HTTP_GET,
        .handler = status_get_handler,
    };
    static const httpd_uri_t uri_target = {
        .uri = "/api/target",
        .method = HTTP_POST,
        .handler = target_post_handler,
    };

    httpd_register_uri_handler(server, &uri_root);
    httpd_register_uri_handler(server, &uri_status);
    httpd_register_uri_handler(server, &uri_target);

    ESP_LOGI(TAG, "Serveur HTTP demarre sur le port %d", config.server_port);
    return ESP_OK;
}
