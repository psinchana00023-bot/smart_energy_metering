
import paho.mqtt.client as mqtt

from database import create_database
from server import process_meter_data

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "smartmeter/readings"


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT Broker successfully!")
        client.subscribe(TOPIC)
        print("Subscribed to topic:", TOPIC)
        print("Waiting for meter readings...")
    else:
        print("MQTT connection failed:", reason_code)


def on_message(client, userdata, msg):
    print("\nMessage received from:", msg.topic)

    try:
        message = msg.payload.decode("utf-8")
        process_meter_data(message)
    except UnicodeDecodeError:
        print("Error: Received message is not valid UTF-8.")


def main():
    create_database()

    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2
    )

    client.on_connect = on_connect
    client.on_message = on_message

    print("Connecting to MQTT Broker...")

    try:
        client.connect(BROKER, PORT, 60)
        client.loop_forever()
    except KeyboardInterrupt:
        print("\nMQTT subscriber stopped.")
        client.disconnect()
    except OSError as error:
        print("MQTT connection error:", error)


if __name__ == "__main__":
    main()
