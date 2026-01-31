stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320
}

total = 0
data = {}

print("Stock Portfolio Tracker")

while True:
    name = input("Enter stock name (or done): ").upper()
    if name == "DONE":
        break

    if name not in stocks:
        print("Stock not found")
        continue

    qty = int(input("Enter quantity: "))
    data[name] = qty
    total += stocks[name] * qty

print("\nYour Portfolio:")
for i in data:
    print(i, ":", data[i], "shares")

print("Total Investment:", total)

file = open("portfolio.txt", "w")
file.write("Portfolio Details\n")
for i in data:
    file.write(i + " " + str(data[i]) + "\n")
file.write("Total: " + str(total))
file.close()
