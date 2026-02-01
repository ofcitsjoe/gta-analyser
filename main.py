import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cars.csv")
print(df.head())

# 1. Data Cleaning
# Remove '$' and ',' from the Price column and convert to integer
# Force the column to be string first
df['Price'] = df['Price'].astype(str)

# Regex magic: Replace anything that is NOT a digit (\D) with nothing
df['Price'] = df['Price'].str.replace(r'\D', '', regex=True)

# Now convert to numeric (errors='coerce' turns unfixable garbage into NaN instead of crashing)
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# Optional: Drop rows where price is missing/broken
df = df.dropna(subset=['Price'])

# Filter out very cheap items (like the Faggio) to keep the comparison fair
df_clean = df[df['Price']>10000].copy()

# 2. Feature Engineering
# Calculate "Speed per Million Dollars"
df_clean['Speed Per Million'] = df_clean['Top Speed'] / (df_clean['Price'] / 1000000)

# Sort by this new metric to see the "Best Value" cars
best_value = df_clean.sort_values(by='Speed Per Million', ascending=False)

print("\nBest Value Cars (Speed per $):")
print(best_value[['Vehicle', 'Price', 'Top Speed', 'Speed Per Million']])

# 3. Visualization
plt.figure(figsize=(10, 6))

# Create a scatter plot
sns.scatterplot(data=df_clean, x='Price', y='Top Speed', hue='Class', s=100)

# Add labels to the points so we know which car is which
for i in range(df_clean.shape[0]):
    plt.text(
        df_clean['Price'].iloc[i],
        df_clean['Top Speed'].iloc[i] + 0.5,
        df_clean['Vehicle'].iloc[i]
    )

plt.title('GTA V: Price vs Top Speed')
plt.xlabel('Price ($)')
plt.ylabel('Top Speed (mph)')
plt.grid(True)

#plt.show()

plt.savefig("gta_analysis.png")
print("Graph saved as gta_analysis.png!")