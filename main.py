# function

# def print_contact(contact):
#     if contact["мобільний"] != None: print(f"\tМобільний: {contact[key]["мобільний"]}: ")
#     if contact["робочий"] != None: print(f"\tРобочий: {contact[key]["робочий"]}: ")


# contact = {
#     "Аня": {
#         "мобільний": "213481234",
#         "робочий": None
#     },
#     "Антон СТО": {
#         "мобільний": None,
#         "робочий": "32781872389"
#     },
#     "Тимофій Карпати": {
#         "мобільний": "317470112353",
#         "робочий": "2135143817324"
#     }
# }

# print("1 - Продивитись всі контакти \n2 - Знайти контакт\n0 - Вихід ")
# action = int(input("Оберіть дію: "))

# while action != 0:
#     match action:
#         case 1:
#             for key in contact:
#                 print(key)
#                 print_contact(contact[key])
#         case 2:
#             name = input("Введіть імя: ")
#             if name in contact:
#                 print_contact(contact[name])
#             else:
#                 print("Немає такого контакту!")
#         case _:
#             print("Хибний вибір!")
#     print("1 - Знайти контакт: \n2 - Продивитись всі контакти\n0 - Продивитись всі контакти: ")
#     action = int(input("Оберіть дію: "))

# def print_greeting():
#     print("====================")
#     print("=== Hello, User! ===")
#     print("====================")

# def print_name_greeting(name: str = "guest"):
#     print("====================")
#     print(f"=== Hello, {name.upper()}! ===")
#     print("====================")


# print_name_greeting()
# print_name_greeting("Anton")

# def my_sum(num1: float, num2: float) -> float:
#     return num1 + num2

# result = my_sum(10, 12)
# print(result)

# def print_full_name(first_name: str, last_name: str):
#     print(f"{last_name} {first_name}")


# print_full_name(last_name="Коваль", first_name="Антон")
# print_full_name("Антон", "Коваль")

# def print_my_animals(animal, name, age):
#     print(f"I have {animal} {age} years old named {animal}")

# print_my_animals("dog", age=10, name="Патрон")

def only_positional(name, /):
    print(f"Hello {name}")

# only_positional(name = "Vova")

def only_key_word(*, name):
    print(f"Hello {name}")

only_key_word(name="Vova")