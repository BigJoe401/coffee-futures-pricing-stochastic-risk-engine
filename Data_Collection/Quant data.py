# import yfinance as yf
import pandas as pd
# import numpy as np

# ticker = "KC=F"  # Coffee Futures
# data = yf.download(ticker, start="2018-01-01", end="2024-01-01")

# data.to_csv('data.csv')

# Table A: Attendees
df_names = pd.DataFrame({
    'Ticket_ID': [101, 102, 103, 105],
    'Name': ['Alice', 'Bob', 'Charlie', 'Eve']
})

# Table B: Meals
df_meals = pd.DataFrame({
    'Ticket_ID': [101, 102, 103, 104],
    'Meal': ['Vegan', 'Steak', 'Fish', 'Pasta']
})

# The Inner Join (Only people with both a name AND a meal)
inner = pd.merge(df_names, df_meals, on='Ticket_ID', how='inner')
# print(inner)

# The Left Join (All attendees, even if they haven't picked a meal yet)
left = pd.merge(df_names, df_meals, on='Ticket_ID', how='left')
# print(left)


import numpy as np

# A 3x3 matrix of prices
# prices = np.array([[10, 20, 30],
                  # [40, 50, 60],
                  # [70, 80, 90]])

# A 1D array of fees for each column (e.g., shipping for 3 regions)
fees = np.array([1, 2, 3])

# Broadcasting: NumPy "stretches" fees to be a 3x3 matrix automatically
# final_price = prices - fees
# print(final_price)

# row_fees = np.array([5, 10, 15]).reshape(3, 1)
# print(row_fees)


prices = np.array([[100, 105],  # Day 1
                   [200, 210],  # Day 2
                   [300, 315]]) # Day 3 (Shape: 3 rows, 2 columns)

day_fees = np.array([5, 10, 15]) # (Shape: 3,)

day_fees_reshaped = day_fees.reshape(3, 1)

# Now it looks like this internally:
# [[ 5],
#  [10],
#  [15]]

final = prices - day_fees_reshaped
print(final)



