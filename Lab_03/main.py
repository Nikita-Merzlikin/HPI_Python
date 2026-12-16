# Лабораторна робота №3. Робота з рядками та словниками Python
# Варіант: 3
# Виконав: Мерзлікін Микита Олегович, КН-226с

surname = "Мерзлікін"
N = ord(surname[0]) % 3 + 1
print("Номер варіанта:", N)

def make_initials(name, patronymic, surname):
    name = name.strip()
    patronymic = patronymic.strip()
    surname = surname.strip()
    if not name or not patronymic or not surname:
        raise ValueError("Усі поля мають бути заповнені")
    return f"{name[0].upper()}. {patronymic[0].upper()}. {surname}"

assert make_initials("Володимир", "Олександрович", "Зеленський") == "В. О. Зеленський"
assert make_initials("Микита", "Олегович", "Мерзлікін") == "М. О. Мерзлікін"
assert make_initials("Олена", "Іванівна", "Коваль") == "О. І. Коваль"
assert make_initials("  Андрій  ", "  Петрович", " Шевченко ") == "А. П. Шевченко"
assert make_initials("ірина", "олегівна", "Бондар") == "І. О. Бондар"
print("Приклад:", make_initials("Микита", "Олегович", "Мерзлікін"))
print("Завдання 1.1: усі 5 тестів assert пройдено.")

def rename_key(d, old_key, new_key):
    if old_key in d and old_key != new_key:
        d[new_key] = d.pop(old_key)
    return d

assert rename_key({"a": 1, "b": 2}, "a", "c") == {"b": 2, "c": 1}
assert rename_key({"name": "Anna"}, "name", "first_name") == {"first_name": "Anna"}
assert rename_key({"a": 1}, "x", "b") == {"a": 1}
assert rename_key({}, "a", "b") == {}
assert rename_key({"a": 1, "b": 2}, "a", "b") == {"b": 1}
print("Приклад:", rename_key({"a": 1, "b": 2}, "a", "c"))
print("Завдання 1.2: усі 5 тестів assert пройдено.")

import re
from pathlib import Path

file_path = Path(__file__).resolve().parent / "text.txt"
if file_path.exists():
    text = file_path.read_text(encoding="utf-8-sig")
    print("Джерело: text.txt")
else:
    text = "Python is useful. Python's syntax is clear. (Python) helps students.\nStudents learn Python, and they learn code."
    print("Джерело: демонстраційний текст")
print(text)

def word_frequency(text):
    text = text.lower()
    text = re.sub(r"(?<=\w)['’]s\b", "", text)
    words = re.findall(r"[^\W\d_]+", text)
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies

frequency = word_frequency(text)
print(frequency)

assert word_frequency("Python python PYTHON") == {"python": 3}
assert word_frequency("John's book, (book).\nJohn’s pen!") == {"john": 2, "book": 2, "pen": 1}
assert word_frequency("") == {}
assert word_frequency("a,b;a") == {"a": 2, "b": 1}
assert word_frequency("(Word) [word]\nword") == {"word": 3}
print("Завдання 2.1: усі 5 тестів assert пройдено.")

def most_common_word(frequencies):
    if not frequencies:
        return None
    return max(frequencies, key=frequencies.get)

word = most_common_word(frequency)
print("Найуживаніше слово:", word)
if word is not None:
    print("Кількість входжень:", frequency[word])

assert most_common_word({"a": 1, "b": 3}) == "b"
assert most_common_word({"python": 4}) == "python"
assert most_common_word({}) is None
assert most_common_word({"a": 2, "b": 2}) == "a"
assert most_common_word({"one": 1, "two": 2, "three": 3}) == "three"
print("Завдання 2.2: усі 5 тестів assert пройдено.")

def sort_by_key(d):
    return dict(sorted(d.items()))

print(sort_by_key(frequency))

assert list(sort_by_key({"c": 1, "a": 2, "b": 3})) == ["a", "b", "c"]
assert list(sort_by_key({"z": 0, "x": 1})) == ["x", "z"]
assert sort_by_key({}) == {}
assert list(sort_by_key({"b": 5})) == ["b"]
assert list(sort_by_key({"b": 2, "a": 3}).items()) == [("a", 3), ("b", 2)]
print("Завдання 2.3: усі 5 тестів assert пройдено.")

def sort_by_value(d):
    return dict(sorted(d.items(), key=lambda item: item[1]))

print(sort_by_value(frequency))

assert list(sort_by_value({"a": 3, "b": 1, "c": 2}).items()) == [("b", 1), ("c", 2), ("a", 3)]
assert list(sort_by_value({"a": 2, "b": 2})) == ["a", "b"]
assert sort_by_value({}) == {}
assert sort_by_value({"x": 1}) == {"x": 1}
assert list(sort_by_value({"x": 0, "y": 5, "z": 1}).values()) == [0, 1, 5]
print("Завдання 2.4: усі 5 тестів assert пройдено.")
