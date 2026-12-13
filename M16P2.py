# M16P2
# Stock Gain/Loss Calculator with File Output

import tkinter as tk

# Calculate and display stock investment results
# based on information entered by the user.
def calculate():

    # Retrieve user input from the GUI entry boxes
    ticker_symbol = entry_ticker.get()
    shares = float(entry_shares.get())
    purchase_price_per_share = float(entry_purchase_price.get())
    current_stock_price = float(entry_current_price.get())

    # Calculate investment amount, unrealized gain/loss,
    # and gain/loss percentage
    amount_invested = shares * purchase_price_per_share
    gain_loss = shares * (current_stock_price - purchase_price_per_share)
    gain_loss_percent = (gain_loss / amount_invested) * 100

    # Display formatted results in the GUI
    ticker_result.config(text=ticker_symbol)
    invested_result.config(text=f"${amount_invested:.2f}")
    gain_loss_result.config(text=f"${gain_loss:.2f}")
    percent_result.config(text=f"{gain_loss_percent:.2f}%")

    # Save calculation results to a text file.
    # If the file does not exist it will be created.
    # If the file already exists the results will be appended.
    f = open("stock_results.txt", "a")

    f.write("Stock Symbol: " + ticker_symbol + "\n")
    f.write("Amount Invested: $" + format(amount_invested, ".2f") + "\n")
    f.write("Unrealized Gain/Loss: $" + format(gain_loss, ".2f") + "\n")
    f.write("Unrealized Gain/Loss %: " + format(gain_loss_percent, ".2f") + "%\n")

    # Add a blank line between stock calculations
    f.write("\n")

    # Close the file after all results have been written
    f.close()

# Create the main application window
window = tk.Tk()
window.title("Stock Gain/Loss Calculator")

# Create labels describing required user inputs
tk.Label(window, text="Ticker Symbol").grid(row=0, column=0)
tk.Label(window, text="Number of Shares").grid(row=1, column=0)
tk.Label(window, text="Purchase Price Per Share").grid(row=2, column=0)
tk.Label(window, text="Current Stock Price").grid(row=3, column=0)

# Create entry boxes for user input
entry_ticker = tk.Entry(window)
entry_shares = tk.Entry(window)
entry_purchase_price = tk.Entry(window)
entry_current_price = tk.Entry(window)

# Position entry boxes in the window
entry_ticker.grid(row=0, column=1)
entry_shares.grid(row=1, column=1)
entry_purchase_price.grid(row=2, column=1)
entry_current_price.grid(row=3, column=1)

# Create a button that runs the calculation function
tk.Button(window, text="Calculate", command=calculate).grid(row=4, column=0, columnspan=2)

# Create labels describing program output
tk.Label(window, text="Stock Symbol:").grid(row=5, column=0)
tk.Label(window, text="Amount Invested:").grid(row=6, column=0)
tk.Label(window, text="Unrealized Gain/Loss:").grid(row=7, column=0)
tk.Label(window, text="Unrealized Gain/Loss %:").grid(row=8, column=0)

# Create result labels that will display calculated values
ticker_result = tk.Label(window, text="")
invested_result = tk.Label(window, text="")
gain_loss_result = tk.Label(window, text="")
percent_result = tk.Label(window, text="")

# Position result labels in the window
ticker_result.grid(row=5, column=1)
invested_result.grid(row=6, column=1)
gain_loss_result.grid(row=7, column=1)
percent_result.grid(row=8, column=1)

# Start the GUI event loop
window.mainloop()