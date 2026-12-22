FUEL_PRICE_PER_LITER = 49.5
DISTANCE_PER_100_KM = 100

def calculate_trip_cost(distance_km, consumption_per_100km, fuel_price=FUEL_PRICE_PER_LITER):
    """
    Рассчитывает необходимый объём топлива и общую стоимость поездки.

    Args:
        distance_km (float): Расстояние поездки в километрах.
        consumption_per_100km (float): Расход топлива на 100 км (в литрах).
        fuel_price (float): Цена за один литр топлива (по умолчанию FUEL_PRICE_PER_LITER).

    Returns:
        tuple[float, float]: Кортеж из двух значений (нужно литров топлива, стоимость поездки).
    """
    total_liters = distance_km * (consumption_per_100km / DISTANCE_PER_100_KM)
    total_cost = total_liters * fuel_price
    return total_liters, total_cost

distance, consumption = map(
    float,
    input("Введите расстояние (км) и расход топлива на 100 км (л) через пробел: ").split()
)

liters_needed, trip_cost = calculate_trip_cost(distance, consumption)

print(f"Необходимо топлива: {liters_needed:.2f} л")
print(f"Итоговая стоимость поездки: {trip_cost:.2f} руб.")
