FILE_NAME = "data/inventory.csv"

def load_inventory(file_name):
    """Reads CSV file and returns list of dictionaries."""
    inventory = []

    try:
        with open(file_name, "r") as inventory_file:
            # reads header row first so it is not counted as an item
            header = inventory_file.readline()

            for line in inventory_file:
                parts = line.strip().split(",")
                # skips rows that are broken

                if len(parts) == 11:
                    item = {
                        "id": int(parts[0]),
                        "brand": parts[1],
                        "item": parts[2],
                        "size": parts[3],
                        "condition": parts[4],
                        "platform": parts[5],
                        "cost": float(parts[6]),
                        "list_price": float(parts[7]),
                        "sale_price": float(parts[8]),
                        "status": parts[9],
                        "date_sold": parts[10]
                    }
                    inventory.append(item)
    except FileNotFoundError:
        print("no saved inventory, creating a new one.")
    except ValueError:
        print("at least one line in the file could not be read, some items may be missing.")

    return inventory

def save_inventory(inventory, file_name):
    with open(file_name, "w") as inventory_file:
        inventory_file.write("id,brand,item,size,condition,platform,cost,list_price,sale_price,status,date_sold\n")

        for item in inventory:
            inventory_file.write(f"{item['id']},{item['brand']},{item['item']},{item['size']},{item['condition']},{item['platform']},{item['cost']},{item['list_price']},{item['sale_price']},{item['status']},{item['date_sold']}\n")

    print("inventory saved")

def next_id(inventory):
    """Moves to the next ID number that is unused, +1 from what its currently on"""
    highest = 0

    for item in inventory:
        if item["id"] > highest:
            highest = item["id"]

    # Ensures the ID goes up 1 to prevent duplicates with old IDs
    return highest + 1

def find_item(inventory, item_id):
    """returns the item that matches the id, or None if no items match it"""
    for item in inventory:
        if item["id"] == item_id:
            return item

    # None is for that no items matched
    return None

def ask_for_number(question):
    """Asks for a decimal number and will repeat till a valid entry is submitted"""
    # loops until a correct input is entered
    while True:
        try:
            number = float(input(question))
            return number
        except ValueError:
            print("enter a number")

def ask_for_id(question):
    while True:
        try:
            number = int(input(question))
            return number
        except ValueError:
            print("enter a whole number")

def ask_for_text(question):
    """Asks for text and repeats until the answer has no comma and is not blank."""
    while True:
        answer = input(question)

        # a comma would split one field into two and make the saved row unreadable
        if "," in answer:
            print("commas are not allowed")
        elif answer == "":
            print("this cannot be blank")
        else:
            return answer

def add_item(inventory):
    """User is asked to enter the item's details and is added to the inventory when completed"""
    brand = ask_for_text("brand: ")
    item_name = ask_for_text("item type: ")
    size = ask_for_text("size: ")
    condition = ask_for_text("condition: ")
    platform = ask_for_text("platform: ")
    cost = ask_for_number("acquisition price: ")
    list_price = ask_for_number("listing price: ")

    item = {
        "id": next_id(inventory),
        "brand": brand,
        "item": item_name,
        "size": size,
        "condition": condition,
        "platform": platform,
        "cost": cost,
        "list_price": list_price,
        # sale price is a placeholder number until the item is sold
        "sale_price": 0.0,
        "status": "Listed",
        "date_sold": "none"
    }

    inventory.append(item)
    print(f"added item {item['id']}: {brand} {item_name}.")

def print_item(item):
    print(f"{item['id']}. {item['brand']} {item['item']} | Size {item['size']} | {item['condition']} | {item['platform']} | Paid ${item['cost']} | Listed ${item['list_price']} | {item['status']}")

def view_inventory(inventory):
    if len(inventory) == 0:
        print("inventory is empty")
        return

    print(f"you are tracking {len(inventory)} items")

    for item in inventory:
        print_item(item)

def search_inventory(inventory):
    print("1. search by keyword")
    print("2. filter by status")
    print("3. filter by platform")
    choice = input("choose 1, 2, or 3: ")

    matches = []

    if choice == "1":
        keyword = input("keyword: ").lower()

        for item in inventory:
            if keyword in item["brand"].lower() or keyword in item["item"].lower():
                matches.append(item)
    elif choice == "2":
        status = input("status: ").lower()

        for item in inventory: 
            if item["status"].lower() == status:
                matches.append(item)
    elif choice == "3":
        platform = input("platform: ").lower()

        for item in inventory:
            if item["platform"].lower() == platform:
                matches.append(item)
    else:
        print("not a valid choice")
        return

    if len(matches) == 0:
        print("no items matched")
    else:
        print(f"found {len(matches)} items")

        for item in matches:
            print_item(item)

def mark_sold(inventory): 
    item_id = ask_for_id("enter item id that sold:")
    item = find_item(inventory, item_id)

    if item == None:
        print("no item found with that id")
        return

    if item["status"] == "sold":
        print("item already marked sold")
        return

    sale_price = ask_for_number("final sale price: ")
    date_sold = ask_for_text("date sold: ")

    item["sale_price"] = sale_price
    item["date_sold"] = date_sold
    item["status"] = "sold"

    profit = sale_price - item["cost"]
    print(f"item {item_id} marked as sold for ${sale_price} for a profit of ${round(profit, 2)}")

def update_status(inventory):
    item_id = ask_for_id("enter the item id: ")
    item = find_item(inventory, item_id)

    if item == None:
        print("no item found with that id")
        return

    print(f"current status: {item['status']}")
    print("1. listed")
    print("2. offer pending")
    print("3. sold")
    print("4. shipped")
    print("5. completed")
    choice = input("choose new status: ")

    # sold, shipped, and completed all mean the item sold, so it needs a sale price first
    if choice == "3" or choice == "4" or choice == "5":
        if item["sale_price"] == 0.0:
            print("this item has no sale price yet")
            print("use option 4 on the main menu to mark it sold")
            return

    if choice == "1":
        item["status"] = "listed"
    elif choice == "2":
        item["status"] = "offer pending"
    elif choice == "3":
        item["status"] = "sold"
    elif choice == "4":
        item["status"] = "shipped"
    elif choice == "5":
        item["status"] = "completed"
    else:
        print("not a valid choice")
        return

    print(f"item {item_id} is now {item['status']}")

def remove_item(inventory):
    item_id = ask_for_id("enter item id to remove: ")
    item = find_item(inventory, item_id)

    if item == None:
        print("no item with that id")
        return

    print_item(item)
    answer = input("remove item? (y/n): ").lower()

    if answer == "y":
        inventory.remove(item)
        print("item removed")
    else: 
        print("nothing removed")

def show_summary(inventory):
    """Will print totals across the inventory including expenses, earnings, and overall profit as well as item amount listed, sold, and inventoried overall"""
    if len(inventory) == 0:
        print("empty inventory")
        return

    sold_count = 0
    unsold_count = 0
    total_cost = 0
    total_earned = 0

    for item in inventory:
        total_cost = total_cost + item["cost"]
        # items that are shipped and completed were sold and is accounted for in the earnings summary
        if item["status"] == "sold" or item["status"] == "shipped" or item["status"] == "completed":
            sold_count = sold_count + 1
            total_earned = total_earned + item["sale_price"]
        else:
            unsold_count = unsold_count + 1

    profit = total_earned - total_cost

    print("EARNINGS SUMMARY")
    print(f"items tracked: {len(inventory)}")
    print(f"items sold: {sold_count}")
    print(f"items still listed: {unsold_count}")
    print(f"total spent: ${round(total_cost, 2)}")
    print(f"total earned: ${round(total_earned, 2)}")
    print(f"total profit: ${round(profit, 2)}")
    # helps prevent error from dividing by 0 if there was no sales
    if sold_count > 0:
        average = total_earned / sold_count
        print(f"average sale price: ${round(average, 2)}")
    else:
        print("average sale price: no sales yet")

def show_menu():
    print("")
    print("CLOTHING RESALE TRACKER")
    print("1. add a new item")
    print("2. view inventory")
    print("3. search and filter")
    print("4. mark an item as sold")
    print("5. update an item status")
    print("6. remove an item")
    print("7. view earnings summary")
    print("8. save and exit")

def main():
    inventory = load_inventory(FILE_NAME)
    running = True

    while running:
        show_menu()
        choice = input("enter your choice: ")

        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            search_inventory(inventory)
        elif choice == "4":
            mark_sold(inventory)
        elif choice == "5":
            update_status(inventory)
        elif choice == "6":
            remove_item(inventory)
        elif choice == "7":
            show_summary(inventory)
        elif choice == "8":
            save_inventory(inventory, FILE_NAME)
            print("closing")
            running = False
        else:
            print("enter a number from 1 to 8")

main()