import random

upper_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower_case = upper_case.lower()
digits = "0123456789"
symbols = "':;!@#$%^&*+-?"

combination = lower_case + upper_case + digits + symbols

length_of_password = 20

num_passwords = int(input("Enter the number of passwords to generate: "))

for i in range(num_passwords):
    password = "".join(random.sample(combination, length_of_password))
    print(f"Password {i+1}: {password}")
