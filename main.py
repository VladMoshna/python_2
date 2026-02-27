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

# def only_positional(name, /):
#     print(f"Hello {name}")

# only_positional(name = "Vova")

# def only_key_word(*, name):
#     print(f"Hello {name}")

# only_key_word(name="Vova")

# print("data" + 10, "abc", sep=", ", end="!!!!!!!")

# def my_sum(*nums):
#     result = 0
#     for i in nums:
#         result += 1
#     return result

# print(my_sum(10, 12, 12))
# print(my_sum(10, 12))
# print(my_sum(10))
# print(my_sum(10, 10, 10, 10, 10, 10))

# def my_function(**data):
#     print(type(data))
#     for key in data:
#         print(f"{key}: {data[key]}")

# my_function(name="Vova", city="Odessa", job="Teacher")

# def unpack_list(a, b, c):
#     print(a, b, c, sep=", ")

# my_list = [4, 5, 6]

# unpack_list(*my_list)

# def unpack_dictionary(fname, lname):
#     print(fname, lname)

# person = {
#     "fname": "Anton",
#     "lname": "Koval"
# }

# unpack_dictionary(**person)
# global_var = 16 # глобальна лбласть видимості

# def local_function(local_param):
#     global global_var
#     global_var = 10
#     local_var = 10 # локальна область видимості
#     print(local_param, local_var, global_var)

# local_function(5)

# print(global_var)
# print(local_var)

# def enclosing_func():

#     enclosing_var = 10
#     def inner_func():
#         print("hello fron inner", enclosing_var)
#     inner_func()

# #inner_func()

# enclosing_func()

# def do_somthing():
#     print("doing some stuff...")

# def main():
#     print("Start programm...")
#     do_somthing()
#     print("End of programm.")

# if __name__ == "__main__":
#     main()
