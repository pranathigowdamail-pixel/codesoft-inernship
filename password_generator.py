import random
import string

def generate_password(length):
    # Combine uppercase, lowercase, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate a random password of the specified length
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Prompt user for password length
length = int(input("Enter the desired password length: "))
# Generate and display the password
print("Your generated password is:", generate_password(length)) 