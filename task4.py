import math

def calculate_rectangle_area(width, height):
    """
    Вычисляет площадь прямоугольника по его ширине и высоте.

    Args:
        width (float): Ширина прямоугольника.
        height (float): Высота прямоугольника.

    Returns:
        float: Площадь прямоугольника.
    """
    return width * height

def calculate_circle_area(radius):
    """
    Вычисляет площадь круга по его радиусу.

    Args:
        radius (float): Радиус круга.

    Returns:
        float: Площадь круга.
    """
    return math.pi * (radius ** 2)

rect_width, rect_height = map(float, input("Введите ширину и высоту прямоугольника через пробел: ").split())
print(f"Площадь прямоугольника: {calculate_rectangle_area(rect_width, rect_height):.2f}")

circle_radius = float(input("Введите радиус круга: "))
print(f"Площадь круга: {calculate_circle_area(circle_radius):.2f}")
