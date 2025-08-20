# Stock Portfolio Tracker

# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,   # Apple Inc.
    "GOOGL": 145,  # Alphabet Inc.
    "MSFT": 425,   # Microsoft Corporation
    "TSLA": 250,   # Tesla, Inc.
    "AMZN": 185    # Amazon.com, Inc.
}

# Dictionary to store user portfolio
my_portfolio = {}

print('Welcome to your simple stock portfolio tracker!')
print('Here are the stocks we can track:', list(stock_prices.keys()))

# User input loop
while True:
    stock_name = input('Enter a stock ticker (e.g., AAPL) or type "done" to finish: ').upper()

    if stock_name == 'DONE':
        break

    if stock_name not in stock_prices:
        print('❌ Sorry, that stock is not in our list. Please try again.')
        continue

    try:
        quantity = int(input(f'Enter the quantity of {stock_name} you own: '))
        if quantity <= 0:
            print('⚠️ Quantity must be a positive number.')
            continue
        my_portfolio[stock_name] = my_portfolio.get(stock_name, 0) + quantity
    except ValueError:
        print('❌ Invalid input. Please enter a whole number.')

# Calculate total investment
total_investment = 0
print('\n--- Your Portfolio Summary ---')
for stock, quantity in my_portfolio.items():
    price = stock_prices[stock]
    investment_value = price * quantity
    total_investment += investment_value
    print(f'Stock: {stock}, Quantity: {quantity}, Current Value: ${investment_value}')

print('\n------------------------------')
print(f'Your total investment value is: ${total_investment}')
print('------------------------------\n')

# Optional: Save results to file
save_option = input('Do you want to save this summary to a file? (yes/no): ').lower()
if save_option == 'yes':
    filename = 'portfolio_summary.txt'
    with open(filename, 'w') as file:
        file.write('--- Stock Portfolio Summary ---\n')
        file.write(f'Total Investment: ${total_investment}\n\n')
        file.write('Individual Stock Values:\n')
        for stock, quantity in my_portfolio.items():
            price = stock_prices[stock]
            investment_value = price * quantity
            file.write(f'Stock: {stock}, Quantity: {quantity}, Current Value: ${investment_value}\n')
    print(f'✅ Summary has been saved to {filename}!')
else:
    print('👋 Okay, the summary will not be saved. Goodbye!')
