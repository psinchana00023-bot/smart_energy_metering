
ELECTRICITY_RATE = 6.0


def calculate_bill(consumption):
    bill = consumption * ELECTRICITY_RATE
    return round(bill, 2)


if __name__ == "__main__":
    units = float(input("Enter electricity consumption (kWh): "))

    amount = calculate_bill(units)

    print("\n--- ELECTRICITY BILL ---")
    print("Units consumed:", units, "kWh")
    print("Rate per unit: Rs.", ELECTRICITY_RATE)
    print("Total bill: Rs.", amount)
