import json
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/frequencia_cardiaca"
QOS = 1

SENSOR = "max30102-001"
GRANDEZA = "frequencia_cardiaca"
UNIDADE = "bpm"

BPM_INICIAL = 140
VARIACAO_MAXIMA = random.uniform(1.0, 4.0)
LIMITE_MIN = BPM_INICIAL - random.uniform(10, 20)
LIMITE_MAX = BPM_INICIAL + random.uniform(10, 20)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap015", "urubu100")


try:
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    bpm_atual = BPM_INICIAL

    while True:
        valor = bpm_atual
        if random.random() < 0.01: 
            valor = random.choice([120 - random.uniform(5, 15), 160 + random.uniform(5, 15)])

        payload = {
            "sensor": SENSOR,
            "grandeza": GRANDEZA,
            "valor": round(valor, 1),
            "unidade": UNIDADE,
            "timestamp": int(time.time())
        }
        result = client.publish(TOPIC, json.dumps(payload), qos=QOS)
        result.wait_for_publish()
        print(f"Publicado: {payload}")

        bpm_atual += random.uniform(-VARIACAO_MAXIMA, VARIACAO_MAXIMA)
        bpm_atual = max(LIMITE_MIN, min(LIMITE_MAX, bpm_atual))

        time.sleep(2)
except KeyboardInterrupt:
    print("Encerrando publicador")

except Exception as e:
    print(f"Erro MQTT: {e}")

finally:
    client.loop_stop()
    client.disconnect()