import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load data
Order_Details = pd.read_csv('Order_details-masked.csv')

# Extract hour from Transaction Date
Order_Details['Time'] = pd.to_datetime(Order_Details['Transaction Date'])
Order_Details['Hour'] = Order_Details['Time'].dt.hour

# Top 24 busiest hours (ranked)
timemost1 = Order_Details['Hour'].value_counts().index.tolist()[:24]
timemost2 = Order_Details['Hour'].value_counts().values.tolist()[:24]

tmost = np.column_stack((timemost1, timemost2))
print(" Hour Of Day\tCumulative Number of Purchases\n")
print('\n'.join('\t\t'.join(map(str, row)) for row in tmost))

# Prepare data for chart (sorted by hour 0-22)
timemost = Order_Details['Hour'].value_counts()
timemost1 = list(range(0, 23))
timemost2 = pd.DataFrame(timemost.sort_index())

# Plot
plt.figure(figsize=(20, 10))
plt.title('Sales Happening Per Hour (Spread Throughout The Week)',
          fontdict={'fontname': 'monospace', 'fontsize': 30}, y=1.05)
plt.ylabel("Number Of Purchases Made", fontsize=18, labelpad=20)
plt.xlabel("Hour", fontsize=18, labelpad=20)
plt.plot(timemost1, timemost2, color='m')
plt.grid()
plt.show()
