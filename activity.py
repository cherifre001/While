# password_simulator.py
print("=== Password Entry Simulator ===")

password = "pink"
attempts = 0
user_input = input("ENTER YOUR PASSWORD: ")

while user_input != password and attempts < 2:
    print("Incorrect Password)")
    attempts += 1
    user_input = input("ENTER YOUR PASSWORD: ")

if user_input == password:
    print ("Access Granted✅")
else:
    print ("Access Denied🚫")
