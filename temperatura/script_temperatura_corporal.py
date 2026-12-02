import json
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/temperatura_corporal"
QOS = 1

SENSOR = "max30205-001"
GRANDEZA = "temperatura_corporal"
UNIDADE = "C"

TEMP_INICIAL = 37.0
VARIACAO_MAXIMA = random.uniform(0.05, 0.15)
LIMITE_MIN = 36.5
LIMITE_MAX = 37.5

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap020", "urubu100")


try:
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    temp_atual = TEMP_INICIAL

    while True:
        valor = temp_atual
        if random.random() < 0.01:
            valor = random.choice([
                LIMITE_MIN - random.uniform(0.5, 1.5),   # hipotermia leve
                LIMITE_MAX + random.uniform(0.5, 1.5)    # febre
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