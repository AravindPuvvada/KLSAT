
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models import Sensor, SensorReading
from app.schemas import SensorCreate, SensorReadingCreate


# Creates a router to organize sensor-related APIs
router = APIRouter()


# API 1: Register a new sensor
@router.post("/sensors")
def create_sensor(data: SensorCreate, db: Session = Depends(get_db)):

    # Create a sensor object using the received name
    new_sensor = Sensor(sensor_name=data.sensor_name)

    # Save the sensor in PostgreSQL
    db.add(new_sensor)
    db.commit()
    db.refresh(new_sensor)

    return {
        "message": "Sensor registered successfully",
        "sensor_id": new_sensor.sensor_id,
        "sensor_name": new_sensor.sensor_name
    }


# API 2: Store a sensor reading
@router.post("/readings")
def create_reading(data: SensorReadingCreate, db: Session = Depends(get_db)):

    # Check whether the sensor exists
    sensor = db.query(Sensor).filter(
        Sensor.sensor_id == data.sensor_id
    ).first()

    if sensor is None:
        raise HTTPException(status_code=404, detail="Sensor not found")

    # Get the current date and time
    now = datetime.now()

    # Create a reading object
    new_reading = SensorReading(
        sensor_id=data.sensor_id,
        sensor_reading=data.sensor_reading,
        reading_date=now.date(),
        reading_time=now.time().replace(microsecond=0)
    )

    # Save the reading in PostgreSQL
    db.add(new_reading)
    db.commit()
    db.refresh(new_reading)

    return {
        "message": "Reading stored successfully",
        "reading_id": new_reading.reading_id,
        "sensor_id": new_reading.sensor_id,
        "sensor_reading": new_reading.sensor_reading,
        "reading_date": str(new_reading.reading_date),
        "reading_time": str(new_reading.reading_time)
    }


# API 3: Retrieve all sensor readings
@router.get("/readings")
def get_readings(db: Session = Depends(get_db)):

    # Join sensors and sensor_readings to retrieve sensor names
    readings = (
        db.query(Sensor, SensorReading)
        .join(
            SensorReading,
            Sensor.sensor_id == SensorReading.sensor_id
        )
        .all()
    )

    return [
        {
            "sensor_name": sensor.sensor_name,
            "sensor_reading": reading.sensor_reading,
            "reading_date": str(reading.reading_date),
            "reading_time": str(reading.reading_time)
        }
        for sensor, reading in readings
    ]


# API 4: Retrieve all registered sensors
@router.get("/sensors")
def get_sensors(db: Session = Depends(get_db)):

    # Fetch all sensors from PostgreSQL
    sensors = db.query(Sensor).all()

    return [
        {
            "sensor_id": sensor.sensor_id,
            "sensor_name": sensor.sensor_name
        }
        for sensor in sensors
    ]
