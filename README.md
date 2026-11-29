# Dashboard Node-RED untuk Kontrol Relay dan Monitoring Suhu

Proyek Mini mata kuliah Internet of Things (IoT) yang mengimplementasikan sistem monitoring suhu dan kontrol aktuator jarak jauh berbasis protokol **MQTT** menggunakan **Mosquitto Broker**, **Node-RED Dashboard**, dan simulasi perangkat **Python** (pengganti ESP32).

## Identitas Mahasiswa

* **Nama:** Salfani Khairussalim
* **NPM:** 2410010363
* **Kelas:** 5N Reguler Pagi

---

## Arsitektur & Topik MQTT

| Fungsi | Topik MQTT | Arah Komunikasi | Keterangan |
| :--- | :--- | :--- | :--- |
| **Sensor Suhu** | `iot/2410010363/sensor/suhu` | Perangkat $\rightarrow$ Node-RED | Mengirim data suhu DHT22 setiap **3 detik** |
| **Kontrol Relay** | `iot/2410010363/aktuator/relay` | Node-RED $\rightarrow$ Perangkat | Payload `"ON"` / `"OFF"` untuk kendali **GPIO 26** |
| **Kontrol PWM** | `iot/2410010363/aktuator/pwm` | Node-RED $\rightarrow$ Perangkat | Nilai `0`–`255` untuk kecerahan LED **GPIO 2** |

---

## Daftar Berkas Repositori

* `iot_device.py` — Kode program Python (simulasi ESP32) untuk publikasi suhu dan eksekusi perintah aktuator.
* `flow-node-red-2410010363.json` — File ekspor flow Node-RED (`mqtt in`, `ui_gauge`, `ui_switch`, `ui_slider`, dan `mqtt out`).
* `screenshot-dashboard.png` — Tangkapan layar tampilan Node-RED Dashboard saat sistem berjalan.
* `video-demo.mp4` — Video demonstrasi singkat (maks. 60 detik) pengujian kontrol dari dashboard ke perangkat.

---

## Cara Menjalankan Proyek

1. **Jalankan Broker MQTT (Mosquitto Lokal)**
   ```bash
   mosquitto -v
   ```

2. **Instal Dependensi & Jalankan Skrip Perangkat Python**
   ```bash
   pip install paho-mqtt
   python iot_device.py
   ```

3. **Impor Flow & Buka Node-RED Dashboard**
   * Jalankan `node-red` di terminal dan buka editor pada `http://localhost:1880`.
   * Klik **Menu ($\equiv$) $\rightarrow$ Import**, pilih file `flow-node-red-2410010363.json`, lalu klik **Deploy**.
   * Buka tampilan dashboard pada `http://localhost:1880/ui`.
