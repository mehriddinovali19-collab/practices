from random import randint
first_name = input("first name: ")
last_name = input("last name: ")

option1 = f'{first_name}.{last_name}'
option2 = f'{first_name}_{last_name}'
option3 = f'{first_name[0]}{last_name}{randint(100, 999)}'
option4 = f'{first_name}{last_name[0]}'
print(option1)
print(option2)
print(option3)
print(option4)