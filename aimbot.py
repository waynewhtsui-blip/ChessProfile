import time

choice = input("Activate aimbot? ")

if choice == "yes":
    print("Processing")
    time.sleep(2.5)
    print("aimbot activated")
    
elif choice == "no":
    print("aimbot not activated")
else:
    print("Access denied")
