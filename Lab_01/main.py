# Лабораторна робота №1. Основи роботи в середовищі Jupyter Notebook
# Варіант: 7
# Виконав: Мерзлікін Микита Олегович, КН-226с

from pathlib import Path
print("Робоча папка:", Path.cwd())

from fractions import Fraction
import re


def task_7(value=None):
    if value is None:
        value = input("Введіть десяткове число: ")

    text = str(value).strip().replace(",", ".")

    if len(text) > 200 or not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", text):
        return "Помилка: введіть коректне десяткове число."

    number = Fraction(text)
    sign = "1" if number < 0 else "0"
    number = abs(number)
    integer = int(number)
    fraction = number - integer

    integer_bits = ""
    while integer > 0:
        integer_bits = str(integer % 2) + integer_bits
        integer //= 2
    if not integer_bits:
        integer_bits = "0"

    fraction_bits = ""
    if fraction != 0:
        for _ in range(32):
            fraction *= 2
            bit = int(fraction)
            fraction_bits += str(bit)
            fraction -= bit
            if fraction == 0:
                break

        fraction_bits = fraction_bits.ljust(3, "0")

    result = sign + "|" + integer_bits
    if fraction_bits:
        result += "." + fraction_bits
    if fraction != 0:
        result += "..."

    return f"{text} у двійковій системі буде {result}"

print(task_7("32"))
print(task_7("-10.25"))
print(task_7("0.1"))
print(task_7("abc"))
print(task_7())
