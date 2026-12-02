import json
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/temperatura_ar"
QOS = 1

SENSOR = "ds18b20-001"
GRANDEZA = "temperatura_ar"
UNIDADE = "C"

TEMP_INICIAL = 33.0
VARIACAO_MAXIMA = random.uniform(0.1, 0.3)
LIMITE_MIN = 32.0
LIMITE_MAX = 34.0

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap019", "urubu100")


try:
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    temp_atual = TEMP_INICIAL

    while True:
        valor = temp_atual
        if random.random() < 0.01: 
            valor = random.choice([
                LIMITE_MIN - random.uniform(0.5, 2.0),   # abaixo da faixa
                LIMITE_MAX + random.uniform(0.5, 2.0)    # acima da faixa
            ])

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

        temp_atual += random.uniform(-VARIACAO_MAXIMA, VARIACAO_MAXIMA)
        temp_atual = max(LIMITE_MIN, min(LIMITE_MAX, temp_atual))

        time.sleep(2)
except KeyboardInterrupt:
    print("Encerrando publicador")

except Exception as e:
    print(f"Erro MQTT: {e}")

finally:
    client.loop_stop()
    client.disconnect()