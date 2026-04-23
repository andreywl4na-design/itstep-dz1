from datetime import datetime


# Базовий клас
class Person:
    def __init__(self, name, birth_year):
        self.name = name
        self.birth_year = birth_year

    # Метод для отримання віку
    def get_age(self):
        current_year = datetime.now().year
        return current_year - self.birth_year

    # Метод для виводу інформації
    def show_info(self):
        print(f"Ім'я: {self.name}")
        print(f"Рік народження: {self.birth_year}")
        print(f"Вік: {self.get_age()} років")


# Підклас
class Driver(Person):
    def __init__(self, name, birth_year, license_number, experience):
        super().__init__(name, birth_year)
        self.license_number = license_number
        self.experience = experience

    # Перевірка стажу
    def has_enough_experience(self):
        return self.experience > 2

    # Перевизначення методу виводу інформації
    def show_info(self):
        super().show_info()
        print(f"Номер посвідчення: {self.license_number}")
        print(f"Стаж водіння: {self.experience} років")
        print("Достатній стаж:", "Так" if self.has_enough_experience() else "Ні")
        print("-" * 30)


# Створення об'єктів
driver1 = Driver("Іван", 1995, "AB123456", 5)
driver2 = Driver("Марія", 2000, "CD789012", 1)
driver3 = Driver("Олег", 1988, "EF345678", 10)

# Виведення інформації
drivers = [driver1, driver2, driver3]

for driver in drivers:
    driver.show_info()