import os
import json
from datetime import datetime

types_num = {1: ["Passengers", "+"], 2: ["Cargo", "+"], 3: ["Pilots", "-"], 4: ["Attendants", "-"], 5: ["Employees", "-"], 6: ["Plane", "-"], 7: ["Fuel", "-"], 8: ["Maintenence", "-"]}
current_file_path = os.path.abspath(__file__)

def load_data():
    finances = {"Passengers": 0,"Cargo": 0,"Pilots": 0, "Attendants": 0, "Employees": 0, "Plane": 0, "Fuel": 0, "Maintenence": 0}
    transactions = {}

    if not os.path.isdir(f"{os.path.dirname(current_file_path)}/data"):
        os.mkdir(f"{os.path.dirname(current_file_path)}/data")

    if os.path.exists("data/finances.json"):
        with open("data/finances.json", "r") as file:
            finances = json.loads(file.read())
    else:
        with open("data/finances.json", "w") as file:
            file.write(json.dumps(finances, indent=4))
        with open("data/finances.json", "r") as file:
            finances = json.loads(file.read())

    if os.path.exists("data/transactions.json"):
        with open("data/transactions.json", "r") as file:
            transactions = json.loads(file.read())
    else:
        with open("data/transactions.json", "w") as file:
            file.write(json.dumps(transactions, indent=4))
        with open("data/transactions.json", "r") as file:
            transactions = json.loads(file.read())

    return finances, transactions

def save_data(finances, transactions):
    with open("data/finances.json", "w") as file:
        file.write(json.dumps(finances, indent=4))
    with open("data/transactions.json", "w") as file:
        file.write(json.dumps(transactions, indent=4))

def add_transaction(transactions, item, amount):
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    transactions[len(transactions)+1] = {"Time": formatted_time, "Item": item, "Amount": amount}
    save_data(finances, transactions)

def nice_print(finances):
    for i, (item, amount) in enumerate(finances.items(), start=1):
        print(f"{i:>2}: {item:<12}: {amount:>15.2f}")

def total_finances(finances):
    total = 0
    for item, amount in finances.items():
        total += amount

    return total

def transaction_history(transactions):
    os.system("cls")
    print("""
Airline Business Transaction History
""")

    for id, data in transactions.items():
        print(f"{id}: {data["Time"]} | {data["Item"]}: {data["Amount"]}")
    print()
    input()

def summary():
    total = 0.00

    os.system("cls")

    print("""
Airline Business Summary
""")

    nice_print(finances)
    total = total_finances(finances)

    print(f"""
Total: {total}
""")
    input()

def backup():
    if not os.path.isdir(f"{os.path.dirname(current_file_path)}/backups"):
        os.mkdir(f"{os.path.dirname(current_file_path)}/backups")
    directory = f"{os.path.dirname(current_file_path)}/backups/{datetime.now().strftime("%Y-%m-%d-%H-%M-%S")}"
    os.mkdir(directory)
    with open(f"{directory}/finances.json", "w") as file:
        file.write(json.dumps(finances, indent=4))
    with open(f"{directory}/transactions.json", "w") as file:
        file.write(json.dumps(transactions, indent=4))

#############################################################################################################

def run():
    os.system("cls")

    print("""
Airline Business Dashboard
""")

    nice_print(finances)

    item_chose = input("""
Choose item(!c for commands): """)
    
    if item_chose.strip() == "!s":
        summary()
        save_data(finances, transactions)
    elif item_chose.strip() == "!c":
        os.system("cls")

        print("""
Airline Dashboard Commands

!c  - Commands
!s  - Summary
!th - Transaction History
!b  - Backup
!q  - Quit
""")
        input()
        run()
    elif item_chose.strip() == "!q":
        save_data(finances, transactions)
        quit()
    elif item_chose.strip() == "!th":
        transaction_history(transactions)
    elif item_chose.strip() == "!th":
        transaction_history(transactions)
    elif item_chose.strip() == "!n":
        backup()
    elif item_chose.strip() == "":
        run()
    else:
        os.system("cls")

        item_chosen = types_num[int(item_chose)][0]
        print(f"Item chosen: {item_chosen}")

        amount = int(input("""
Enter amount: """))

        if types_num[int(item_chose)][1] == "+":
            finances[item_chosen] += amount
            save_data(finances, transactions)
            add_transaction(transactions, item_chosen, amount)
        elif types_num[int(item_chose)][1] == "-":
            finances[item_chosen] -= amount
            amount = -amount
            save_data(finances, transactions)
            add_transaction(transactions, item_chosen, amount)

if __name__ == "__main__":
    while True:
        finances, transactions = load_data()
        run()