"""                                         Технічне завдання до домашнього завдання HW07

    Ми продовжимо робити консольного бота помічника. Настав час об'єднати наші попередні домашні завдання (HW05 та HW06) в одне (HW07).
    
    
                        Код HW05:
    
def input_error(func):
    # Декоратор для обробки помилок введення користувача.
    # Параметри:
    # func (function): Функція, яку потрібно обгорнути декоратором.
    # Повертає:
    # function: Функція, яка обробляє помилки введення та повертає відповідні повідомлення.
    
    # Внутрішня функція, яка обробляє виклики функції
    def inner(*args, **kwargs):
        # Спробуємо виконати функцію. Якщо виникне помилка, вона буде оброблена в except блоках
        try:
            return func(*args, **kwargs)
        except ValueError:
            # Якщо виникла помилка ValueError, повертаємо повідомлення про помилку
            return "Give me name and phone please."
        except KeyError:
            # Якщо виникла помилка KeyError, повертаємо повідомлення про відсутність контакту
            return "Contact not found. Please check the name."
        except IndexError:
            # Якщо виникла помилка IndexError, повертаємо повідомлення про неправильну кількість аргументів
            return "Invalid command. Please provide the correct number of arguments."
        except Exception as e:
            # Обробка інших винятків, які можуть виникнути
            return f"An unexpected error occurred: {str(e)}"
    # Повертаємо внутрішню функцію
    return inner

def parse_input(user_input):
    Функція для розбору введеного користувачем рядка на команду та аргументи.
    Параметри:
    user_input (str): Рядок, введений користувачем, який містить команду та аргументи.
    Повертає:
    tuple: Кортеж, що містить команду (str) та список аргументів (str).
    # Розбиваємо введений рядок на слова та видаляємо зайві пробіли
    cmd, *args = user_input.split()
    # Перетворюємо команду на нижній регістр для уніфікації
    cmd = cmd.strip().lower()
    # Повертаємо команду та аргументи
    return cmd, *args

@input_error
# Декоратор input_error обгортає функцію add_contact для обробки помилок введення користувача
def add_contact(args, contacts):
    #  Функція для додавання нового контакту до словника контактів.
    # Параметри:
    # args (list): Список, що містить ім'я та номер телефону.
    # contacts (dict): Словник, де зберігаються контакти.
    # Повертає:
    # str: Повідомлення про успішне додавання контакту.
     
    # Розпаковуємо аргументи в змінні name та phone
    # якщо аргументів не два, буде викликана помилка ValueError
    name, phone = args
    
    # Додаемо новий контакт до словника contacts
    # Якщо контакт з таким ім'ям вже існує, він буде перезаписаний
    contacts[name] = phone
    return "Contact added."

@input_error
# Обгортаємо функцію change_contact для обробки помилок введення користувача 
def change_contact(args, contacts):
    # Функція для зміни номера телефону існуючого контакту.
    # Параметри:
    # args (list): Список, що містить ім'я та новий номер телефону.
    # contacts (dict): Словник, де зберігаються контакти.
    # Повертає:
    # str: Повідомлення про успішне оновлення контакту.
          
    # Розпаковуємо аргументи в змінні name та phone
    # якщо аргументів не два, буде викликана помилка ValueError
    name, phone = args
    # Перевіряємо, чи існує контакт з таким ім'ям, провокуючи KeyError у випадку відсутності контакту
    contacts_phone = contacts[name]
    # Якщо контакт існує(немає помилки), оновлюємо його номер телефону
    contacts[name] = phone
    
    # повертаємо повідомлення про успішне оновлення контакту
    return f"Contact {name} is updated from {contacts_phone} to {contacts[name]}."
    
@input_error
# Декоратор input_error обгортає функцію show_phone для обробки помилок введення користувача
def show_phone(args, contacts):
    # Функція для показу номера телефону за ім'ям контакту.
    # Параметри:
    # args (list): Список, що містить ім'я контакту.
    # contacts (dict): Словник, де зберігаються контакти.
    # Повертає:
    # str: Номер телефону контакту.
    
    # Розпаковуємо аргумент в змінну name
    # якщо аргументів менше одного, буде викликана помилка IndexError
    name = args[0]
   
    # Якщо контакт існує, повертаємо його номер телефону, якщо ні - буде викликана помилка KeyError
    return f"{name}'s phone number is {contacts[name]}."
   
@input_error
def show_all(contacts):
    # Функція для показу всіх контактів та їх номерів телефонів.
    # Параметри:
    # contacts (dict): Словник, де зберігаються контакти.
    # Повертає:
    # str: Список всіх контактів з номерами телефонів або повідомлення, якщо контакти відсутні.
    # 
    # # Перевіряємо, чи є контакти в словнику
    if not contacts:
         # Якщо словник порожній, повертаємо повідомлення про відсутність контактів
         return "No contacts found."
    # Форматуємо рядок з усіма контактами
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

def main():
    # Основна функція, яка запускає бот-помічник та обробляє команди користувача.
    # Вона містить нескінченний цикл, який чекає на введення команди користувачем та
    # виконує відповідні дії в залежності від введеної команди.
    # Ініціалізуємо словник для зберігання контактів
    contacts = {}
    # Виводимо привітальне повідомлення
    print("Welcome to the assistant bot!")
    # Починаємо нескінченний цикл для обробки команд
    while True:
        # Отримуємо введення користувача
        user_input = input("Enter a command: ")
        
        # Якщо введення порожнє, пропускаємо ітерацію циклу
        if not user_input.strip():
            continue
        
        # Розбираємо введення користувача на команду та аргументи
        command, *args = parse_input(user_input)
        # Перевіряємо, чи команда є однією з команд для завершення роботи
        if command in ["close", "exit"]:
            # Якщо команда є "close" або "exit", виводимо прощальне повідомлення 
            # та завершуємо роботу
            print("Good bye! ")
            break
        elif command == "hello":
            # Якщо команда є "hello", виводимо повідомлення про допомогу
            # та запитуємо, як можемо допомогти
            print("How can I help you?")
        elif command == "add":
            # Якщо команда є "add", викликаємо функцію для додавання контакту
            # та передаємо аргументи та словник контактів
            print(add_contact(args, contacts))
        elif command == "change":
            # Якщо команда є "change", викликаємо функцію для зміни контакту
            # та передаємо аргументи та словник контактів
            print(change_contact(args, contacts))
        elif command == "phone":
            # Якщо команда є "phone", викликаємо функцію для показу номера телефону
            # та передаємо аргументи та словник контактів
            print(show_phone(args, contacts))
        elif command == "all":
            # Якщо команда є "all", викликаємо функцію для показу всіх контактів
            # та передаємо словник контактів
            print(show_all(contacts))
        else:
            # Якщо команда не розпізнана, виводимо повідомлення про невірну команду
            # та запитуємо ввести правильну команду (йдемо на початок циклу)
            print("Invalid command.")
if __name__ == "__main__":
    main()

    
    
                        Код HW06:


from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty.")
        super().__init__(value)
        

class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must be 10 digits.")
        super().__init__(value)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)
        else:
            raise ValueError("Phone number not found.")

    def edit_phone(self, old_number, new_number):
        phone = self.find_phone(old_number)
        if phone:
            new_phone = Phone(new_number)
            index = self.phones.index(phone)
            self.phones[index] = new_phone
        else:
            raise ValueError("Old phone number not found.")

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name, None)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise ValueError("Record not found.")

    def __str__(self):
        return '\n'.join(str(record) for record in self.data.values())


    
    По перше додамо додатковий функціонал до класів з попередньої домашньої роботи(HW06):

1. Додайте поле birthday для дня народження в клас Record . Це поле має бути класу Birthday. Це поле не обов'язкове, але може бути тільки одне.

class Birthday(Field):
    def __init__(self, value):
        try:
            # Додайте перевірку коректності даних
            # та перетворіть рядок на об'єкт datetime
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

2. Додайте функціонал роботи з Birthday у клас Record, а саме функцію add_birthday, яка додає дату народження до контакту.
3. Додайте функціонал перевірки значення в класі Birthday.
4. Додайте та адаптуйте до класу AddressBook фінальну функцію з автоперевірки, тиждень 3, get_upcoming_birthdays. Ось його код:

from datetime import datetime, date, timedelta
users = [
    {"name": "Bill Gates", "birthday": "1955.3.25"},
    {"name": "Steve Jobs", "birthday": "1955.3.21"},
    {"name": "Jinny Lee", "birthday": "1956.3.22"},
    {"name": "Sarah Lee", "birthday": "1957.3.23"},
    {"name": "Jonny Lee", "birthday": "1958.3.22"},
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"}
]

def string_to_date(date_string):
    return datetime.strptime(date_string, "%Y.%m.%d").date()


def date_to_string(date):
    return date.strftime("%Y.%m.%d")


def prepare_user_list(user_data):
    prepared_list = []
    for user in user_data:
        prepared_list.append({"name": user["name"], "birthday": string_to_date(user["birthday"])})
    return prepared_list


def find_next_weekday(start_date, weekday):
    days_ahead = weekday - start_date.weekday()
    if days_ahead <= 0:
        days_ahead += 7
    return start_date + timedelta(days=days_ahead)


def adjust_for_weekend(birthday):
    if birthday.weekday() >= 5:
        return find_next_weekday(birthday, 0)
    return birthday


def get_upcoming_birthdays(users, days=7):
    upcoming_birthdays = []
    today = date.today()

    for user in users:
        birthday_this_year = user["birthday"].replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
    
        if 0 <= (birthday_this_year - today).days <= days:
            birthday_this_year = adjust_for_weekend(birthday_this_year)
            congratulation_date_str = date_to_string(birthday_this_year)
            upcoming_birthdays.append({"name": user["name"], "congratulation_date": congratulation_date_str})
    return upcoming_birthdays

    Це буде метод, який визначає контакти, у яких день народження припадає вперед на 7 днів включаючи поточний день. Метод має повертати список 
словників. Кожен словник містить 
   два значення - ім’я з ключем "name", та дата привітання з ключем "birthday”. Не забудьте врахувати перенесення дати на наступний робочий день, 
   якщо день народження припадає на вихідний.

    Тепер ваш бот (з HW05) повинен працювати саме з функціоналом класу AddressBook. Це значить, що замість словника contacts 
ми використовуємо book = AddressBook()

    Для реалізації нового функціоналу також додайте функції обробники з наступними командами:
- add-birthday - додаємо до контакту день народження в форматі DD.MM.YYYY
- show-birthday - показуємо день народження контакту
- birthdays - повертає список користувачів, яких потрібно привітати по днях на наступному тижні

@input_error
def add_birthday(args, book):
    # реалізація

@input_error
def show_birthday(args, book):
    # реалізація

@input_error
def birthdays(args, book):
    # реалізація

    Тож в фіналі наш бот повинен підтримувати наступний список команд:

- add [ім'я] [телефон]: Додати або новий контакт з іменем та телефонним номером, або телефонний номер до контакту який вже існує.
- change [ім'я] [старий телефон] [новий телефон]: Змінити телефонний номер для вказаного контакту.
- phone [ім'я]: Показати телефонні номери для вказаного контакту.
- all: Показати всі контакти в адресній книзі.
- add-birthday [ім'я] [дата народження]: Додати дату народження для вказаного контакту.
- show-birthday [ім'я]: Показати дату народження для вказаного контакту.
- birthdays: Показати дні народження на найближчі 7 днів з датами, коли їх треба привітати.
- hello: Отримати вітання від бота.
- close або exit: Закрити програму.


def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            # реалізація

        elif command == "change":
            # реалізація

        elif command == "phone":
            # реалізація

        elif command == "all":
            # реалізація

        elif command == "add-birthday":
            # реалізація

        elif command == "show-birthday":
            # реалізація

        elif command == "birthdays":
            # реалізація

        else:
            print("Invalid command.")


📌Для прикладу розглянемо реалізацію команди add [ім'я] [телефон]. В функції main ми повинні додати обробку цієї команди, в відповідне місце:



         elif command == "add":
            print(add_contact(args, book))


    Сама реалізація функції add_contact може виглядати наступним чином:

@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message

    Наша функція add_contact має два призначення - додавання нового контакту або оновлення телефону для контакту, що вже існує в адресній книзі. 
Параметри функції це список аргументів args та сама адресна книга book.
    Спочатку функція розпаковує список args, отримуючи ім'я name і телефон phone з перших двох елементів списку. Решта аргументів ігнорується 
завдяки використанню *_. Далі метод find об'єкта book виконує пошук запису з іменем name. Якщо запис з таким іменем існує, метод повертає цей запис, 
інакше повертається None. Якщо запис не знайдено, то це новий контакт і функція створює новий об'єкт Record з іменем name і додає його до book 
викликом методу add_record. Після додавання нового запису змінній message присвоюється повідомлення "Contact added." успішності операції. Далі 
незалежно від того, чи був запис знайдений або створений новий, до цього запису додається телефонний номер за допомогою методу add_phone, якщо він 
був наданий. На завершення функція повертає повідомлення про результат своєї роботи: "Contact updated.", якщо контакт був оновлений, або "Contact 
added.", якщо контакт був доданий. Для перехоплення помилок вводу та виведення відповідного повідомлення про помилку використовуємо декоратор 
@input_error.

                        Критерії оцінювання:

1. Реалізовані всі вказані команди до бота.
2. Використані ті класи, що були написані в 6 дз.
3. Доданий клас Birthday, який наслідується від класу Field. Значення зберігається в полі value. Тип - рядок формата DD.MM.YYYY.
4. Доданий метод add_birthday в клас Record.
5. Доданий метод get_upcoming_birthdays в клас AddressBook.
6. Всі дані повинні виводитися у зрозумілому та зручному для користувача форматі.
7. Всі помилки, такі як неправильний ввід чи відсутність контакту, повинні оброблятися інформативно з відповідним повідомленням для користувача за 
допомогою декоратора input_error.
8. Валідація даних:
    - Дата народження має бути у форматі DD.MM.YYYY.
    - Телефонний номер має складатися з 10 цифр.
9. Обробка всіх команд має відбуватись в окремих функція-хендлерах.
10. Програма повинна закриватися коректно після виконання команд close або exit
"""
            
from datetime import datetime, date, timedelta
from collections import UserDict

# Спочатку опишемо класи
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)
class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty.")
        super().__init__(value)
class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must be 10 digits.")
        super().__init__(value)
class Birthday(Field):
    
    def __init__(self, value):
        # Виправлена валідація дати
        if not isinstance(value, str):
            raise ValueError("Birthday must be a string in format DD.MM.YYYY")
        try:
            string_to_date(value)
            
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        # настаток викликаємо ініціалізатор батьківського класу з рядком
        super().__init__(value)
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)
        else:
            raise ValueError("Phone number not found.")

    def edit_phone(self, old_number, new_number):
        phone = self.find_phone(old_number)
        if phone:
            new_phone = Phone(new_number)
            index = self.phones.index(phone)
            self.phones[index] = new_phone
        else:
            raise ValueError("Old phone number not found.")

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def add_birthday(self, birthday_str):
        self.birthday = Birthday(birthday_str)

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones) if self.phones else "No phones"
        birthday_str = self.birthday.value if self.birthday else "No birthday"
        return f"Contact name: {self.name.value}, phones: {phones_str}, birthday: {birthday_str}"
class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name, None)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise ValueError("Record not found.")

    def get_upcoming_birthdays(self, days=7):
        users = []
        for record in self.data.values():
            if record.birthday:
                birthday_date = string_to_date(record.birthday.value)                
                users.append({"name": record.name.value, "birthday": birthday_date})
        return get_upcoming_birthdays(users, days)

    def __str__(self):
        return '\n'.join(str(record) for record in self.data.values())

def string_to_date(date_string):
    return datetime.strptime(date_string, "%d.%m.%Y").date()

def date_to_string(date):
    return date.strftime("%d.%m.%Y")

def find_next_weekday(start_date, weekday):
    days_ahead = weekday - start_date.weekday()
    if days_ahead <= 0:
        days_ahead += 7
    return start_date + timedelta(days=days_ahead)

def adjust_for_weekend(birthday):
    if birthday.weekday() >= 5:
        return find_next_weekday(birthday, 0)
    return birthday

def get_upcoming_birthdays(users, days=7):
    upcoming_birthdays = []
    today = date.today()

    for user in users:
        birthday_this_year = user["birthday"].replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        
        if 0 <= (birthday_this_year - today).days <= days:
            birthday_this_year = adjust_for_weekend(birthday_this_year)
            congratulation_date_str = date_to_string(birthday_this_year)
            upcoming_birthdays.append({"name": user["name"], "congratulation_date": congratulation_date_str})
    return upcoming_birthdays

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as ve:
            return str(ve)
        except KeyError:
            return "Contact not found. Please check the name."
        except IndexError:
            return "Invalid command. Please provide the correct number of arguments."
        except AttributeError:
            # Якщо record є None, при звертанні до його атрибутів виникне AttributeError
            return "Contact not found. Please check the name."
        except Exception as e:
            return f"An unexpected error occurred: {str(e)}"
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    # Якщо запис не знайдено, створюємо новий контакт. Обробка помилки відсутня,
    # оскільки це нормальна ситуація при додаванні нового контакту.
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message

@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    record.edit_phone(old_phone, new_phone)
    return f"Contact {name} phone updated from {old_phone} to {new_phone}."

@input_error
def show_phone(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    phones = ', '.join(phone.value for phone in record.phones) if record.phones else "No phones"
    return f"{name}'s phone numbers: {phones}."

@input_error
def show_all(book: AddressBook):
    if not book.data:
        return "No contacts found."
    return str(book)

@input_error
def add_birthday(args, book: AddressBook):
    name, birthday_str, *_ = args
    record = book.find(name)
    record.add_birthday(birthday_str)
    return f"Birthday {birthday_str} added to contact {name}."

@input_error
def show_birthday(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    if record.birthday is None:
        return f"No birthday set for contact {name}."
    return f"{name}'s birthday is {record.birthday.value}."

@input_error
def birthdays(args, book: AddressBook):
    days = int(args[0]) if args else 7
    upcoming = book.get_upcoming_birthdays(days)
    if not upcoming:
        return "No upcoming birthdays."
    result = []
    for entry in upcoming:
        result.append(f"{entry['name']} - {entry['congratulation_date']}")
    return "\n".join(result)

def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        if not user_input.strip():
            continue
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        else:
            print("Invalid command.")
if __name__ == "__main__":
    main()
