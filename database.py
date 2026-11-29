
import sqlite3

DATABASE_NAME = "energy_meter.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meter_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            meter_id TEXT NOT NULL,
            area TEXT NOT NULL,
            consumption_kwh REAL NOT NULL,
            bill_amount REAL NOT NULL,
            tamper INTEGER NOT NULL,
            alert TEXT,
            timestamp TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database and table created successfully!")


def save_reading(meter_id, area, consumption,
                 bill, tamper, alert, timestamp):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO meter_readings
        (meter_id, area, consumption_kwh,
         bill_amount, tamper, alert, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        meter_id, area, consumption,
        bill, int(tamper), alert, timestamp
    ))

    connection.commit()
    connection.close()

    print("Meter reading saved successfully!")


def display_readings():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM meter_readings")
    records = cursor.fetchall()

    print("\n--- STORED METER READINGS ---")

    for record in records:
        print(record)

    connection.close()


if __name__ == "__main__":
    create_database()
    display_readings()