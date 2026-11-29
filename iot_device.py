"""
Simulasi perangkat IoT (pengganti ESP32) - Proyek Mini
NIM: 2410010363
Fungsi:
1. Membaca suhu DHT22 (simulasi) dan publish setiap 3 detik
2. Subscribe ke topik kontrol relay ("ON"/"OFF") untuk GPIO 26
3. Subscribe ke topik kontrol PWM (0-255) untuk kecerahan LED GPIO 2
"""

import time
import random
import threading
import paho.mqtt.client as mqtt

# ================= KONFIGURASI =================
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "PythonDevice-2410010363"

TOPIC_SUHU = "iot/2410010363/sensor/suhu"
TOPIC_RELAY = "iot/2410010363/aktuator/relay"
TOPIC_PWM = "iot/2410010363/aktuator/pwm"

INTERVAL_PUBLISH = 3  # Mengirim data suhu setiap 3 detik

# ================= STATE GLOBAL =================
relay_state = "OFF"  # Status aktuator GPIO 26
pwm_value = 0        # Nilai PWM LED GPIO 2 (0 - 255)

# ================= CALLBACK MQTT =================
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("[MQTT] Terhubung ke broker")
        client.subscribe(TOPIC_RELAY, qos=0)
        client.subscribe(TOPIC_PWM, qos=0)
        print(f"[MQTT] Subscribe ke topik: {TOPIC_RELAY}")
        print(f"[MQTT] Subscribe ke topik: {TOPIC_PWM}")
    else:
        print(f"[MQTT] Gagal terhubung, kode: {rc}")

def on_message(client, userdata, msg):
    """Dipanggil setiap ada pesan masuk pada topik yang di-subscribe."""
    global relay_state, pwm_value
    payload = msg.payload.decode("utf-8").strip()
    print(f"[MQTT] Pesan masuk [{msg.topic}]: {payload}")

    # Kontrol Relay pada GPIO 26 ("ON"/"OFF")
    if msg.topic == TOPIC_RELAY:
        if payload in ("ON", "1"):
            relay_state = "ON"
            print("[GPIO 26] Relay MENYALA (ON)")
        elif payload in ("OFF", "0"):
            relay_state = "OFF"
            print("[GPIO 26] Relay MATI (OFF)")
        else:
            print(f"[GPIO 26] Perintah relay tidak dikenal: {payload}")

    # Kontrol Kecerahan LED PWM pada GPIO 2 (0 - 255)
    elif msg.topic == TOPIC_PWM:
        try:
            nilai = int(float(payload))
            pwm_value = max(0, min(255, nilai))
            print(f"[GPIO 2] Kecerahan LED PWM diatur ke: {pwm_value}/255")
        except ValueError:
            print(f"[GPIO 2] Nilai PWM tidak valid: {payload}")

def on_disconnect(client, userdata, rc):
    print(f"[MQTT] Terputus (kode: {rc}). Mencoba reconnect...")

# ================= PEMBACAAN SENSOR =================
def baca_suhu():
    """Simulasi pembacaan suhu sensor DHT22 (24.0 - 30.0 °C)."""
    base = 27.0
    noise = random.uniform(-1.5, 1.5)
    return round(base + noise, 2)

# ================= THREAD PUBLISH SENSOR =================
def publish_loop(client):
    """Loop terpisah untuk mengirim data suhu setiap 3 detik."""
    while True:
        suhu = baca_suhu()
        if suhu is not None:
            client.publish(TOPIC_SUHU, str(suhu), qos=0)
            print(f"[DHT22] Publish suhu: {TOPIC_SUHU} -> {suhu} °C")
        time.sleep(INTERVAL_PUBLISH)

# ================= MAIN =================
def main():
    try:
        client = mqtt.Client(
            mqtt.CallbackAPIVersion.VERSION1,
            client_id=MQTT_CLIENT_ID,
            protocol=mqtt.MQTTv311
        )
    except AttributeError:
        client = mqtt.Client(
            client_id=MQTT_CLIENT_ID,
            protocol=mqtt.MQTTv311
        )

    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect
    client.reconnect_delay_set(min_delay=1, max_delay=30)

    print(f"[MQTT] Menghubungkan ke {MQTT_BROKER}:{MQTT_PORT}...")
    client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
    client.loop_start()
    time.sleep(1)

    publisher = threading.Thread(target=publish_loop, args=(client,), daemon=True)
    publisher.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[MAIN] Menghentikan program...")
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()