
MAX_CONSUMPTION = 200


def check_abnormal_usage(consumption):
    if consumption > MAX_CONSUMPTION:
        return "HIGH USAGE ALERT"

    return "Normal"


def check_tampering(tamper):
    if tamper:
        return "METER TAMPERING ALERT"

    return "Normal"


def generate_alert(consumption, tamper):
    alerts = []

    usage_status = check_abnormal_usage(consumption)
    tamper_status = check_tampering(tamper)

    if usage_status != "Normal":
        alerts.append(usage_status)

    if tamper_status != "Normal":
        alerts.append(tamper_status)

    if not alerts:
        return "Normal"

    return ", ".join(alerts)


if __name__ == "__main__":
    units = float(input("Enter consumption (kWh): "))
    tamper_input = input("Is meter tampering detected? (yes/no): ")

    tamper = tamper_input.lower() == "yes"

    print("\n--- ALERT STATUS ---")
    print(generate_alert(units, tamper))
