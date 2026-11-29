
import json
from datetime import datetime

from database import create_database, save_reading
from billing import calculate_bill
from alerts import generate_alert


def process_meter_data(message):

    try:
        # Convert JSON message into Python data
        data = json.loads(message)

        # Extract meter information
        meter_id = data["meter_id"]
        area = data["area"]
        consumption = float(data["consumption_kwh"])
        tamper = data["tamper"]
        timestamp = data.get(
            "timestamp",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        # Validate the incoming reading
        if not isinstance(meter_id, str) or not meter_id.strip():
            raise ValueError("Invalid meter ID")

        if not isinstance(area, str) or not area.strip():
            raise ValueError("Invalid area")

        if consumption < 0:
            raise ValueError("Consumption cannot be negative")

        if not isinstance(tamper, bool):
            raise ValueError("Tamper must be true or false")

        # Calculate electricity bill
        bill = calculate_bill(consumption)

        # Generate alerts
        alert = generate_alert(consumption, tamper)

        # Store information in database
        save_reading(
            meter_id,
            area,
            consumption,
            bill,
            tamper,
            alert,
            timestamp
        )

        # Display processing result
        print("\n========== METER REPORT ==========")
        print("Meter ID:", meter_id)
        print("Residential Area:", area)
        print("Consumption:", consumption, "kWh")
        print("Electricity Bill: Rs.", bill)
        print("Alert Status:", alert)
        print("Timestamp:", timestamp)
        print("==================================")

    except (json.JSONDecodeError, KeyError, ValueError,
            TypeError) as error:
        print("Invalid meter data:", error)


if __name__ == "__main__":

    # Create database if it does not exist
    create_database()

    # Simulated incoming smart meter message
    sample_message = json.dumps({
    "meter_id": "M002",
    "area": "Area1",
    "consumption_kwh": 500,
    "tamper": True,
    "timestamp": "2026-11-29 18:10:00"
})

    # Process the incoming message
    process_meter_data(sample_message)
