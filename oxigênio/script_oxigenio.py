import json
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/saturacao_oxigenio"
QOS = 1

SENSOR = "max30102-001"
GRANDEZA = "saturacao_oxigenio"
UNIDADE = "%"

SPO2_INICIAL = 97.5
VARIACAO_MAXIMA = 0.5
LIMITE_MIN = 95
LIMITE_MAX = 100

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap016", "urubu100")


try:
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    spo2_atual = SPO2_INICIAL

    while True:
        valor = spo2_atual
        if random.random() < 0.01:
            valor = 95 - random.uniform(1, 5)
        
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

        spo2_atual += random.uniform(-VARIACAO_MAXIMA, VARIACAO_MAXIMA)
        spo2_atual = max(LIMITE_MIN, min(LIMITE_MAX, spo2_atual))

        time.sleep(2)
except KeyboardInterrupt:
    print("Encerrando publicador")

except Exception as e:
    print(f"Erro MQTT: {e}")

finally:
    client.loop_stop()
    client.disconnect()