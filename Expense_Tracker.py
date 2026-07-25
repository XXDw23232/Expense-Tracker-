import json
import time
from datetime import datetime



try:
    file = open("expense.json", "r")
    exp = json.load(file)
    file.close()
except FileNotFoundError:
    exp = []


def save_data():
    file = open("expense.json", "w")
    json.dump(exp, file)
    file.close()




def menu():
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. Show Expense")
    print("3. Delete Expense")
    print("4. Total Expense")
    print("5. Edit Expense")
    print("6. Search")
    print("7. Exit")

while True:
 menu()


 user = int(input("Choose : "))

 if user == 1:
    task = str(input("What's Expense?\n"))
    price = float(input("What's price?\n"))
    category = input("What's category? ")
    today = datetime.now().strftime("%Y-%m-%d")
    expense = {
       "name": task,
       "price" : price,
       "category" : category,
       "today" : today
    }
    exp.append(expense)

    save_data()
    print("Expense added successfully!")



 elif user == 2:
    number = 1
    
    for item in exp:
        print(f"{number}. {item['name']} | {item['price']} | {item['category']} | {item['today']}")
        number += 1
        
    

 elif user == 3:
    task = input("What's delete? ")

    found = False

    for item in exp:
        if item["name"] == task:
            exp.remove(item)

            save_data()
            print("Expense deleted successfully!")

            found = True
            break

    if not found:
      print("Expense not found!")
    
    
 elif user == 4:
    total = 0

    for item in exp:
        total += item["price"]

    print("Total is:", total)

 elif user == 5:
    old_name = input("What's old expense name? ")
    new_name = input("Enter new expense name: ")
    new_price = float(input("Enter new price: "))
    new_category = input("Enter new category: ")
    for item in exp:
        if item ["name"] == old_name:
            item["name"] = new_name
            item["price"] = new_price
            item["category"] = new_category
            save_data()
            print("Expense updated successfully!")


 elif user == 6:

    search = input("What's Search ? ")
    found = False
    for item in exp:   
     if item["name"] == search:
          print("Name     :", item["name"])
          print("Price    :", item["price"])
          print("Category :", item["category"])
          print("Date     :", item["today"])
          found = True
          break
    if found == False:
       print("Expense not found ! ")
 elif user == 7:
    print("========================================")
    print("        Expense Tracker v1.0")
    print("      Developed by Youssef Sheeba")
    print("     Thanks for using my program!")
    print("========================================")

    time.sleep(3)

    break