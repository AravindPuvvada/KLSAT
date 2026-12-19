
import json
import logging

import paho.mqtt.client as mqtt
from pydantic import ValidationError

from app.db.session import SessionLocal
from app.schemas.sensor import SensorReadingCreate
from app.services.sensor_service import (
    SensorReadingService,
    InvalidSensorFieldError
)

from app.services.api_key_service import InvalidAPIKeyError


# MQTT broker configuration
MQTT_BROKER = "127.0.0.1"
MQTT_PORT = 1883
MQTT_TOPIC = "sensors/readings"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Handle MQTT connection
def on_connect(client, userdata, flags, reason_code, properties):

    if reason_code == 0:
        logger.info("Connected to Mosquitto successfully!")
        client.subscribe(MQTT_TOPIC)
        logger.info("Subscribed to: %s", MQTT_TOPIC)

    else:
        logger.error("MQTT connection failed: %s", reason_code)


# Process incoming sensor messages
def on_message(client, userdata, message):

    try:
        # Decode incoming JSON
        data = json.loads(message.payload.decode("utf-8"))

        # Validate incoming sensor data
        payload = SensorReadingCreate.model_validate(data)

    except (UnicodeDecodeError, json.JSONDecodeError, ValidationError) as error:
        logger.warning("Invalid MQTT message: %s", error)
        return

    # Create an independent database session
    with SessionLocal() as db:

        try:
            # Validate project key and store sensor reading
            reading = SensorReadingService(db).create_reading(payload)

            logger.info(
                "Reading stored | Field ID: %s | Value: %s",
                reading.field_id,
                reading.field_value
            )

        except InvalidAPIKeyError:
            logger.warning("Rejected message: Invalid project API key")

        except InvalidSensorFieldError:
            logger.warning("Rejected message: Field does not belong to project")

        except Exception:
            logger.exception("Failed to store sensor reading")


# Initialize MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="kl-sat-sensor-subscriber"
)

client.on_connect = on_connect
client.on_message = on_message


# Start MQTT subscriber
if __name__ == "__main__":

    logger.info("Starting KL SAT MQTT subscriber...")

    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_forever()
