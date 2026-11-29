
import json
import paho.mqtt.client as mqtt

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "smartmeter/readings"

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

print("Connecting to MQTT Broker...")

client.connect(BROKER, PORT, 60)
client.loop_start()


meter_data = {
    "meter_id": "M002",
    "area": "Area1",
    "consumption_kwh": 500,
    "tamper": True,
    "timestamp": "2026-11-29 21:00:00"
}


message = json.dumps(meter_data)

result = client.publish(TOPIC, message, qos=1)
result.wait_for_publish()

print("\nMeter data sent successfully!")
print(message)

client.disconnect()
client.loop_stop()
