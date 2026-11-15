class MyName:
    """Опис класу / Документація
    Клас для роботи з іменами користувачів.
    Демонструє: class variables, instance variables, properties,
    class methods, static methods, instance methods.
    """
    total_names = 0  # Class Variable — спільна для всіх об'єктів

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        """Ініціалізація класу.
        Якщо name=None — використовується anonymous_user().
        Ім'я завжди починається з великої літери.
        Якщо ім'я містить цифри або символи — піднімається ValueError.
        """
        raw_name = name if name is not None else self.anonymous_user().name

        # ✅ Завдання 7: перевірка — ім'я тільки з літер
        if not raw_name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        # ✅ Завдання 5: ім'я завжди з великої літери
        self.name = raw_name.capitalize()

        # ✅ Завдання 6: домен можна передати при створенні об'єкта
        self.domain = domain

        MyName.total_names += 1  # збільшуємо лічильник класу
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Class property — повертає ім'я."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Class property — повертає email."""
        return self.create_email()

    # ✅ Завдання 8: нова властивість full_name
    @property
    def full_name(self) -> str:
        """Повертає повний запис: User #<id>: <name> (<email>)"""
        return f"User #{self.my_id}: {self.name} ({self.create_email()})"

    def create_email(self) -> str:
        """Instance method — формує email з поточним доменом."""
        return f"{self.name}@{self.domain}"

    # ✅ Завдання 3: підрахунок кількості літер у імені
    def count_letters(self) -> int:
        """Instance method — повертає кількість літер у імені."""
        return len(self.name)

    # ✅ Завдання 9: збереження у файл
    def save_to_file(self, filename="users.txt") -> None:
        """Instance method — додає рядок із записом у файл."""
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")
        print(f"Saved: {self.full_name} -> {filename}")

    @classmethod
    def anonymous_user(cls):
        """Class method — повертає об'єкт з іменем Anonymous."""
        return cls.__new__(cls)  # обходимо __init__ щоб уникнути рекурсії

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method — повертає привітання."""
        return f"You say: {message}"


# ─────────────────────────────────────────────
print("Розпочинаємо створювати об'єкти!")

# ✅ Завдання anonymous_user: задаємо name вручну для Anonymous
MyName.anonymous_user = classmethod(lambda cls: cls("Anonymous"))

# ✅ Завдання 10 (модифікація): додано власне ім'я у список
names = ("Bohdan", "Marta", None, "Arsen")

all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<" * 20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email()}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello()}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
[OK] Kilkist liter u imeni '{me.name}': {me.count_letters()}
[OK] Full name property: {me.full_name}
{"<*>" * 20}""")
    me.save_to_file()

print(f"\nWe are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")

# ─────────────────────────────────────────────
# ✅ Завдання 2: як змінити текст привітання say_hello()
print("\n--- Демонстрація say_hello() ---")
print(MyName.say_hello())                                     # дефолтне
print(MyName.say_hello("Привіт від Арсена!"))                 # кастомне
print(all_names["Bohdan"].say_hello("Всім хорошого дня!"))    # через об'єкт