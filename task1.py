
TAX_RATE = 0.13

total_income = float(input("Введите ваш годовой доход (руб.): "))
tax_amount = total_income * TAX_RATE
net_income = total_income - tax_amount

print(f"Общая сумма дохода: {total_income:,.2f} руб.".replace(",", " "))
print(f"Сумма рассчитанного налога: {tax_amount:,.2f} руб.".replace(",", " "))
print(f"Сумма «на руки» после вычета налога: {net_income:,.2f} руб.".replace(",", " "))
