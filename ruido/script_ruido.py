import json
import math
import random
import time
import paho.mqtt.client as mqtt

BROKER = "172.209.209.227"
PORT = 1883
TOPIC = "iot/lab/ruido"
QOS = 1

SENSOR = "inmp441-001"
GRANDEZA = "ruido"
UNIDADE = "dB"

# 1 s evita timestamps repetidos (o timestamp do payload é em segundos inteiros)
INTERVALO = 1

# Referência utilizada apenas para a simulação
REFERENCIA = 3

NIVEIS_NORMAIS  = [100, 200, 300]

NIVEIS_ANOMALOS = [700, 1500]

# Quantas leituras seguidas o ambiente permanece no mesmo nível
DURACAO_MIN = 10
DURACAO_MAX = 30


def calcular_db(rms):
    if rms <= 0:
        return 0

    return 20 * math.log10(rms / REFERENCIA)


def gerar_db(nivel_ruido):
    rms = abs(random.gauss(nivel_ruido, nivel_ruido * 0.08))

    return calcular_db(rms)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("sensor_ap017", "urubu100")


try:
    # client.connect(BROKER, PORT, keepalive=60)
    # client.loop_start()

    nivel_atual = random.choice(NIVEIS_ANOMALOS if random.random() < 0.05 else NIVEIS_NORMAIS)
    leituras_restantes = random.randint(DURACAO_MIN, DURACAO_MAX)
    
    while True:
        if leituras_restantes == 0:
            nivel_atual = random.choice(NIVEIS_ANOMALOS if random.random() < 0.05 else NIVEIS_NORMAIS)
            leituras_restantes = random.randint(DURACAO_MIN, DURACAO_MAX)

        payload = {
            "sensor": SENSOR,
            "grandeza": GRANDEZA,
            "valor": round(gerar_db(nivel_atual), 2),
            "unidade": UNIDADE,
            "timestamp": int(time.time())
        }
        # result = client.publish(TOPIC, json.dumps(payload), qos=QOS)
        # result.wait_for_publish()
        print(f"Publicado: {payload}")

        leituras_restantes -= 1
        time.sleep(INTERVALO)
except KeyboardInterrupt:
    print("Encerrando publicador")

except Exception as e:
    print(f"Erro MQTT: {e}")

finally:
    client.loop_stop()
    client.disconnect()