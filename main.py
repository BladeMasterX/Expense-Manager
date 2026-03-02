from time import sleep as wait
from colorama import Fore, Back, Style, init
from os import system as execute

init()

print(Fore.LIGHTMAGENTA_EX + "-"*30 + "Expense Manager By shaheer" + "-"*30 + Style.RESET_ALL)


print(Fore.GREEN + "Initilizaing Colorama..." + Style.RESET_ALL)

wait(2.12)

print(Fore.GREEN + 'Creating File...' + Style.RESET_ALL)
wait(1)

from colorama import Fore, Style, init
init()

while True:
    user_choice = input("Choose Operation. [Add, Read, Plus, Clear, Quit]: ")

    if user_choice.lower() == "add":
        no_of_expenses = int(input("How many expenses you want to add: "))

        with open("data.txt", "a") as data:  # <-- open file ONCE and write INSIDE loop
            for i in range(no_of_expenses):
                expense_of_user = input(Fore.CYAN + 'ENTER EXPENSE: ' + Style.RESET_ALL)
                amount_of_expense = input(Fore.CYAN + 'ENTER AMOUNT OF EXPENSE: ' + Style.RESET_ALL)
                category_of_expense = input(Fore.CYAN + "Enter Category (Food, Clothing, Gadgets): " + Style.RESET_ALL)
                data.write(f"{expense_of_user}:{amount_of_expense}:{category_of_expense}\n")

        print(Fore.GREEN + "Expenses added successfully!" + Style.RESET_ALL)

    # READ EXPENSES
    elif user_choice.lower() == "read":
        try:
            with open("data.txt", "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print(Fore.RED + "No data file found yet!" + Style.RESET_ALL)
            continue

        if not lines:
            print(Fore.YELLOW + "No expenses recorded yet." + Style.RESET_ALL)
            continue

        print(Fore.LIGHTBLUE_EX + "+-----------------+----------+-------------+" + Style.RESET_ALL)
        print(Fore.LIGHTGREEN_EX + "| Item            | Amount   | Category    |" + Style.RESET_ALL)
        print(Fore.LIGHTBLUE_EX + "+-----------------+----------+-------------+" + Style.RESET_ALL)
        for entry in lines:
            parts = entry.strip().split(":")
            if len(parts) == 3:
                item, amount, category = parts
                print(Fore.CYAN + f"| {item:<15} | {amount:<8} | {category:<11} |" + Style.RESET_ALL)

            
        print(Fore.LIGHTBLUE_EX + "+-----------------+----------+-------------+" + Style.RESET_ALL)
        

    elif user_choice == "plus":
        data = open("data.txt").read().splitlines()
        total = sum(float(x.split(":")[1]) for x in data if ":" in x)
        print("Total Expenses:", total)

        

    elif user_choice.lower() == "clear":
        confirm = input(Fore.RED + "Are you sure that you want to delete all of your expenses (yes/no): " + Style.RESET_ALL).lower()
        if confirm == "yes":
            open("data.txt", "w").close()
            print("Successfully cleared the file.")
        else:
            pass    

    elif user_choice.lower() == "quit":
        break

    

    else:
        print(Fore.RED + "ERROR: Invalid Operation" + Style.RESET_ALL)

