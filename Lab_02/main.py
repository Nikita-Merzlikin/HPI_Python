# Лабораторна робота №2. Робота зі списками в Python
# Варіант: 2
# Виконав: Мерзлікін Микита Олегович, КН-226с

def read_list(name):
    n = int(input(f"Кількість елементів {name}: "))
    if n < 0:
        raise ValueError("Кількість не може бути від'ємною")
    values = list(map(int, input(f"Елементи {name} через пробіл: ").split()))
    if len(values) != n:
        raise ValueError("Неправильна кількість елементів")
    return values

def task_1(values):
    if len(values) < 5:
        raise ValueError("Потрібно щонайменше 5 елементів")
    result = values.copy()
    result[4] = sum(values) / len(values)
    return result


def run_task_1():
    try:
        values = read_list("списку")
        print(task_1(values))
    except ValueError as error:
        print("Помилка:", error)

examples = [
    [9, 0, 1, 2, 3],
    [12, 12, 12, 12, 12, 12, 12, 12],
    [12, -12, 12, -12, 12, -12, 12, -12]
]
for values in examples:
    print("Input:", len(values), values)
    print("Output:", task_1(values))

def task_2(list1, list2):
    return sorted(list1 + list2, reverse=True)


def run_task_2():
    try:
        list1 = read_list("першого списку")
        list2 = read_list("другого списку")
        print(task_2(list1, list2))
    except ValueError as error:
        print("Помилка:", error)

examples = [
    ([2, 3, 4, 5, 6], [4, 3, 4, 5, 2, 6, 7]),
    ([5, 3, 2, 1], [2, 2, 1, 2, 1, 12]),
    ([], [3, -1, 3])
]
for list1, list2 in examples:
    print("Input:", list1, list2)
    print("Output:", task_2(list1, list2))

def task_3(values):
    return [x for x in values if values.count(x) > 1]


def run_task_3():
    try:
        values = list(map(int, input("Введіть список: ").split()))
        if not values:
            raise ValueError("Список має бути непорожнім")
        print(task_3(values))
    except ValueError as error:
        print("Помилка:", error)

examples = [
    [1, 2, 3, 1, 3],
    [1, 2, 3, 4, 5],
    [5, 5, 5, 5, 5],
    [10, 9, 10, 10, 9, 8]
]
for values in examples:
    print("Input:", values)
    print("Output:", task_3(values))
