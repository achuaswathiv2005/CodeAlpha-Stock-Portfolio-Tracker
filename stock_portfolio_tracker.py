stock_prices = {"Apple": 180,"Tesla": 250,"Google": 150,"Amazon": 200,"Microsoft": 350}
print("Available Companies:")
for company in stock_prices:
    print(company)
while True:
    company = input("Enter the company name: ")
    if company.lower() == "exit":
        print("Thank you!")
        break
    if company in stock_prices:
        quantity = int(input("Enter the quantity of shares: "))
        total = stock_prices[company] * quantity
        print(company, "investment:", total)
    else:
        print("Company not available!")