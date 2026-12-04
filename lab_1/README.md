# Звіт до роботи №1

**Тема:** Вступні заняття: налаштування середовища, початок роботи з Python та Markdown.  
**Мета:** Налаштувати середовище роботи у VS Code, створити репозиторій GitHub та налаштувати інтеграцію з ним, написати першу програму на Python і створити звіт із використанням форматування Markdown.

---

## Виконання роботи

**Файли роботи:**
- Скрипт: [`my_first_app.py`](my_first_app.py)
- Ноутбук: [`my_first_app.ipynb`](my_first_app.ipynb)

**Написали два коди:**

```python
from datetime import datetime
name = "Arsen"
location = "Montenegro"

print(f"{name} start programming at {datetime.now()}. {location} is the best city!")
```

```python
from datetime import datetime

# 1. Запитуємо дані у користувача
name = input("Як тебе звати? ")
birth_year = int(input("Вкажи рік свого народження: "))

# 2. Розраховуємо вік на основі поточного року
current_year = datetime.now().year
age = current_year - birth_year

# 3. Логіка: реакція програми залежно від віку
if age < 18:
    status = "юний дослідник, у тебе все попереду!"
elif age < 60:
    status = "у самому розквіті сил та кар'єри!"
else:
    status = "досвідчений мудрець!"

# 4. Виводимо персоналізоване привітання
print(f"\nПривіт, {name}! У {current_year} році тобі виповнюється {age} р.")
print(f"Ти — {status}")
```

**Результати виконання:**

![Результати виконання](images/image-1.png)
![Також 2 завдання](images/image-2.png)

---

## Висновок

- В роботі написаний код та використаний Markdown
- Так, досягнуто
- Отримав розуміння Markdown, користування пайтоном та ШІ
- Так, вдалося
- Так
- Трохи тупив з тим як закомітити, але розібрався
- Так, все подобається, все супер!
- Навіть не маю що сказати, все детально написано
