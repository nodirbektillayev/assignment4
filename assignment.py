stock = {"filter": 3, "bulb": 3, "wiper": 2, "mirror": 2}


def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 4:
        raise ValueError("amount must be from 1 to 4")
    return amount


def sell(stock, part, amount):
    left = stock[part]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[part] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'part: amount'")
    left_side, right_side = line.split(":")
    part = left_side.strip().lower()
    amount = read_amount(right_side)
    sell(stock, part, amount)
    sale_record = (part, amount)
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
        part, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown part {error}")
    else:
        sold[part] = sold.get(part, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    best_part = None
    best_amount = 0
    for part, amount in sold.items():
        print(f"  {part}: {amount}")
        if amount > best_amount:
            best_part = part
            best_amount = amount
    print(f"Best seller: {best_part} ({best_amount} pieces)")
else:
    print("Sold: none")

empty_parts = []
for part, pieces in stock.items():
    if pieces == 0:
        empty_parts.append(part)

if empty_parts:
    print(f"Out of stock: {', '.join(empty_parts)}")
else:
    print("Out of stock: none")