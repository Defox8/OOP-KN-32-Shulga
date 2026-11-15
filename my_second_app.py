a = "текст"  # String (str) - текстовий тип
b = 1                   # Integer (int) - ціле число
b1 = 1.1                # Float (float) - дійсне число
c = ["a", 1, 1.25, "Слово", a]        # List (list) - змінний список
d = {"a": "Слово", "b": 1, a: b}     # Dict (dict) - словник (ключ: значення)
e = ("a", a)                          # Tuple (tuple) - незмінний список
f = {"ss", a + str(b)}                # Set (set) - множина (унікальні значення)
# Вивід 
print("Текст (str):", a, "| Тип:", type(a))
print("Ціле число (int):", b, "| Тип:", type(b))
print("Дійсне число (float):", b1, "| Тип:", type(b1))
print("Список (list):", c)
print("Словник (dict):", d)
print("Кортеж (tuple):", e)
print("Множина (set):", f)

import sys

# 1. Вивід зарезервованих (ключових) слів Python
print("--- Зарезервовані слова Python ---")
help("keywords")

# 2. Вивід вбудованих констант
print("\n--- Вбудовані константи ---")
print("Перша константа (булева):", True)
print(f"Форматований вивід константи False: {False}")
print("Константа відсутності значення:", None)
print("Версія інтерпретатора (із модуля sys):", sys.version)

# Демонстрація функцій abs(), len(), min(), max()

number = -12.5
text = "Привіт, Python!"

print("--- Робота вбудованих функцій ---")
print(abs(number), f"є рівним {abs(12.5)}", "і якщо порівняти то:", abs(-12.5) == abs(12.5))
print(f"Довжина рядка '{text}': {len(text)} символів")
print(f"Максимальне число серед (10, 50, 3): {max(10, 50, 3)}")
print(f"Мінімальне число серед (10, 50, 3): {min(10, 50, 3)}")

# Приклад 1: Цикл for з функцією range() та блоком else
letters = ["a", "b", "c"]
print("--- Приклад 1: Цикл for ---")
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Цикл for успішно завершив роботу!\n")

# Приклад 2: Цикл while
print("--- Приклад 2: Цикл while ---")
count = 3
while count > 0:
    print(f"Зворотний відлік: {count}")
    count -= 1

    from random import randint

# Приклад 1: Тернарний (скорочений) оператор if-else
A = randint(0, 1)
print("--- Приклад 1: Тернарний оператор ---")
print(f"Значить А={A}" if A else "Але може бути що А={}".format(A))

# Приклад 2: Класична конструкція if - elif - else
score = 85
print("\n--- Приклад 2: Класичне розгалуження ---")
if score >= 90:
    print("Оцінка: Відмінно")
elif score >= 75:
    print("Оцінка: Добре")
else:
    print("Оцінка: Задовільно")

    print("--- Перехоплення помилок ---")
A = 0
try:
    print("Спроба виконати ділення...")
    result = 10 / A
    print("Це не надрукується, бо станеться помилка:", result)
except ZeroDivisionError as e:
    print("Перехоплено помилку ділення на нуль >", e)
except Exception as e:
    print("Невже це якась інша помилка >", e)
finally:
    print("Блок finally виконується ЗАВЖДИ (навіть якщо була помилка)!")

    # Спочатку створимо тестовий файл для демонстрації
with open("test_file.txt", "w", encoding="utf-8") as f:
    f.write("Рядок 1: Лабораторна робота\n")
    f.write("Рядок 2: Вивчаємо контекстні менеджери\n")

# Зчитуємо файл за допомогою контекстного менеджера згідно із завданням
print("--- Читання файла через with ---")
with open("test_file.txt", "r", encoding="utf-8") as f:
    for index, line in enumerate(f):
        print(f"{index})> {line.strip()}")

        # Звичайна функція
def a_b_func(a, b):
    return a, b

# Лямбда-функція (анонімна однорядкова функція)
this_is_lambda = lambda first, age: f'Цей код написав: {first}, Мені {age} років'

print("--- Порівняння звичайної функції та lambda ---")
print("Це просто функція:", a_b_func)
print("А це лямбда-об'єкт:", this_is_lambda)
print("\nВиклики:")
print("Прямий виклик лямбди:", this_is_lambda('Богдан', 20))

# Розпакування аргументів через зірочку *
args = a_b_func("Олексій", 19)
print("Виклик з розпаковкою кортежу:", this_is_lambda(*args))