import time
import random

chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

password = input("set password : ")

print("\nAccessing Database.......\n")

guess = ""

while guess != password:
    guess = ""
    
    for i in range(len(password)):
        guess +=random.choice(chars)
        
    print("\n Trying...!",guess)
    time.sleep(0.1)
        
print("\n password cracked :", password)