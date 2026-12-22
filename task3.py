USD_TO_RUB = 95.50

def convert_usd_to_rub(amount_usd):
    """
    Конвертирует сумму из долларов США в российские рубли.

    Args:
        amount_usd (float): Сумма в долларах.

    Returns:
        float: Рассчитанная сумма в рублях.
    """
    return amount_usd * USD_TO_RUB

usd_input = float(input("Введите сумму в долларах (USD): "))
rub_result = convert_usd_to_rub(usd_input)

print(f"{usd_input:.2f} USD = {rub_result:.2f} RUB (по курсу {USD_TO_RUB})")
