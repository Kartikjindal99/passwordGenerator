import random
import time

letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = list("!#$%&()*+-=?@^_")

print("🔐 Welcome to the pyPassword Generator!")

time.sleep(0.5)  # thoda pause

try:
    nr_letters = int(input("How many letters would you like in your password? "))
    nr_symbols = int(input("How many symbols would you like? "))
    nr_numbers = int(input("How many numbers would you like? "))
except ValueError:
    print("❌ Please enter numbers only!")
    exit()

if nr_letters < 0 or nr_symbols < 0 or nr_numbers < 0:
    print("❌ Please enter non-negative values!")
    exit()

if nr_letters + nr_symbols + nr_numbers == 0:
    print("❌ Password length cannot be zero!")
    exit()

print("\n🔄 Generating your ultra-secure password...")
for i in range(3):  # suspense dots
    print(".", end="",flush=True)
    time.sleep(0.6)

password_list = []
password_list.extend(random.choice(letters) for _ in range(nr_letters))
password_list.extend(random.choice(symbols) for _ in range(nr_symbols))
password_list.extend(random.choice(numbers) for _ in range(nr_numbers))

random.shuffle(password_list)

password = ""
for char in password_list:
    password += char
    print(char, end="", flush=True)
    time.sleep(0.08)

print(f"\n✅ Your generated password is ready!")
