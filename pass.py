#Task 3- Password Generator 

import random
import string

length = int(input("Enter the desired password length: "))

uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
digits = string.digits
special = string.punctuation

all_characters = uppercase + lowercase + digits + special

password = [
    random.choice(uppercase),
    random.choice(lowercase),
    random.choice(digits),
    random.choice(special)
]

for i in range(length - 4):
    password.append(random.choice(all_characters))

random.shuffle(password)

password = "".join(password)

print("Generated Password:", password)