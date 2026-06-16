prices={"AAPL":180,"TSLA":250,"GOOGL":140,"MSFT":420}
total=0
while True:
    name=input("Stock name (or done): ").upper()
    if name=="DONE":
        break
    if name not in prices:
        print("Stock not available")
        continue
    qty=int(input("Quantity: "))
    total+=prices[name]*qty
print("Total Investment: $",total)
with open("portfolio.txt","w") as f:
    f.write(f"Total Investment: ${total}")
