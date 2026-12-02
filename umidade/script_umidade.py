import json
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/umidade"
QOS = 1

SENSOR = "dht22-001"
GRANDEZA = "umidade_relativa"
UNIDADE = "%UR"

UMIDADE_INICIAL = 57.5
VARIACAO_MAXIMA = 0.5
LIMITE_MIN = 50
LIMITE_MAX = 65

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap018", "urubu100")


try:
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    umidade_atual = UMIDADE_INICIAL

    while True:
        valor = umidade_atual
        if random.random() < 0.01:
            valor = random.choice([
                LIMITE_MIN - random.uniform(2, 8),
                LIMITE_MAX + random.uniform(2, 8)  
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

        umidade_atual += random.uniform(-VARIACAO_MAXIMA, VARIACAO_MAXIMA)
        umidade_atual = max(LIMITE_MIN, min(LIMITE_MAX, umidade_atual))

        time.sleep(2)
except KeyboardInterrupt:
    print("Encerrando publicador")

except Exception as e:
    print(f"Erro MQTT: {e}")

finally:
    client.loop_stop()
    client.disconnect()