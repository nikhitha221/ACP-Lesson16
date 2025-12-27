import os
def shutdown(choice):
    if choice == "Yes":
        print ("shutting down")
        os.system("shutdown /s /t 5")
    elif choice == "No":
        return "abort shut down"
    else:
        return "Sorry"
    
choice = input("Do you want to shut down the computer? Yes / No ")
print("The result is:" , shutdown(choice))