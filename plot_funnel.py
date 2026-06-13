import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the generated dataset
try:
    df = pd.read_csv('ecommerce_funnel_data.csv')
except FileNotFoundError:
    print("Error: 'ecommerce_funnel_data.csv' not found. Please run generate_data.py first.")
    exit()

# 2. Define the correct sequential order of the funnel
funnel_order = ['homepage_view', 'product_view', 'add_to_cart', 'checkout_initiate', 'purchase_complete']

# 3. Calculate unique sessions for each stage
funnel_data = (
    df.groupby('event_name')['session_id']
    .nunique()
    .reindex(funnel_order)
    .reset_index()
)
funnel_data.columns = ['Funnel Stage', 'Unique Sessions']

# 4. Calculate total conversion percentage relative to the homepage
homepage_sessions = funnel_data.iloc[0]['Unique Sessions']
funnel_data['Conversion %'] = round((funnel_data['Unique Sessions'] / homepage_sessions) * 100, 1)

print("\n--- Calculated Funnel Metrics ---")
print(funnel_data.to_string(index=False))

# 5. Create a clean visual bar chart
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

# Create a horizontal bar plot to mimic a classic funnel
ax = sns.barplot(
    x='Unique Sessions', 
    y='Funnel Stage', 
    data=funnel_data, 
    palette='Blues_r',
    hue='Funnel Stage',
    legend=False
)

# Add data labels inside/next to the bars
for i, p in enumerate(ax.patches):
    width = p.get_width()
    percentage = funnel_data.iloc[i]['Conversion %']
    ax.text(
        width + 20, 
        p.get_y() + p.get_height() / 2, 
        f"{int(width)} sessions ({percentage}%)", 
        va='center', 
        fontweight='bold', 
        color='#333333'
    )

plt.title('E-commerce Conversion Funnel & Session Drop-off', fontsize=14, fontweight='bold', pad=20)
plt.xlabel('Number of Unique Sessions', fontsize=11, labelpad=10)
plt.ylabel('User Journey Stage', fontsize=11)
plt.xlim(0, max(funnel_data['Unique Sessions']) * 1.2)  # Make room for text labels
plt.tight_layout()

# Save the plot as an image file
# Save the plot as an image file explicitly ensuring layout bounds
plt.tight_layout()
plt.savefig('ecommerce_funnel_chart.png', dpi=300)
plt.close() # <-- Add this line to force clear the background buffer
print("\n🎉 Success! Funnel chart saved to your project folder as 'ecommerce_funnel_chart.png'.")
