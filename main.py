import random
import string

# define characters to use in the password
characters = string.ascii_lowercase + string.ascii_uppercase + string.digits

# define password length
password_length = int(input("Enter the desired password length: "))

# generate random password
password = ''.join(random.sample(characters, password_length))

# display password
print("Your random password is:", password)
