stock = {"vanilla": 8, "chocolate": 6, "mango": 5, "strawberry": 7}

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    number = int(text)
    if number < 1 or number > 10:
        raise ValueError("amount must be from 1 to 10")
    return number

def sell(stock, flavour, amount):
    left = stock[flavour]         
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[flavour] = left - amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flavour: amount'")
    flavour_part, amount_part = line.split(":")
    flavour = flavour_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, flavour, amount)
    sale_record = (flavour, amount)
    return sale_record

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        flavour, amount = sale_record
        sold[flavour] = sold.get(flavour, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown flavour {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for name, cups in sold.items():
        print(f"  {name}: {cups}")

    best_name = None
    best_cups = 0
    for name, cups in sold.items():
        if cups > best_cups:      
            best_name = name
            best_cups = cups
    print(f"Best seller: {best_name} ({best_cups} cups)")

empty = [name for name, cups in stock.items() if cups == 0]
if empty:
    print(f"Out of stock: {', '.join(empty)}")
else:
    print("Out of stock: none")