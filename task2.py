weight, height = map(float, input("Введите ваш вес (в кг) и рост (в метрах) через пробел: ").split())
bmi = weight / (height ** 2)

print(f"Ваш индекс массы тела (ИМТ) составляет: {bmi:.1f}")
