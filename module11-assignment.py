# Module 11 Assignment: Data Visualization with Matplotlib
# SunCoast Retail Visual Analysis

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Welcome message
print("=" * 60)
print("SUNCOAST RETAIL VISUAL ANALYSIS")
print("=" * 60)

# ----- USE THE FOLLOWING CODE TO CREATE SAMPLE DATA (DO NOT MODIFY) -----
# Create a seed for reproducibility
np.random.seed(42)

# Generate dates for 8 quarters (Q1 2022 - Q4 2023)
quarters = pd.date_range(start='2022-01-01', periods=8, freq='Q')
quarter_labels = ['Q1 2022', 'Q2 2022', 'Q3 2022', 'Q4 2022', 
                 'Q1 2023', 'Q2 2023', 'Q3 2023', 'Q4 2023']

# Store locations
locations = ['Tampa', 'Miami', 'Orlando', 'Jacksonville']

# Product categories
categories = ['Electronics', 'Clothing', 'Home Goods', 'Sporting Goods', 'Beauty']

# Generate quarterly sales data for each location and category
quarterly_data = []

for quarter_idx, quarter in enumerate(quarters):
    for location in locations:
        for category in categories:
            # Base sales with seasonal pattern (Q4 higher, Q1 lower)
            base_sales = np.random.normal(loc=100000, scale=20000)
            seasonal_factor = 1.0
            if quarter.quarter == 4:  # Q4 (holiday boost)
                seasonal_factor = 1.3
            elif quarter.quarter == 1:  # Q1 (post-holiday dip)
                seasonal_factor = 0.8
            
            # Location effect
            location_factor = {
                'Tampa': 1.0,
                'Miami': 1.2,
                'Orlando': 0.9,
                'Jacksonville': 0.8
            }[location]
            
            # Category effect
            category_factor = {
                'Electronics': 1.5,
                'Clothing': 1.0,
                'Home Goods': 0.8,
                'Sporting Goods': 0.7,
                'Beauty': 0.9
            }[category]
            
            # Growth trend over time (5% per year, quarterly compounded)
            growth_factor = (1 + 0.05/4) ** quarter_idx
            
            # Calculate sales with some randomness
            sales = base_sales * seasonal_factor * location_factor * category_factor * growth_factor
            sales = sales * np.random.normal(loc=1.0, scale=0.1)  # Add noise
            
            # Advertising spend (correlated with sales but with diminishing returns)
            ad_spend = (sales ** 0.7) * 0.05 * np.random.normal(loc=1.0, scale=0.2)
            
            # Record
            quarterly_data.append({
                'Quarter': quarter,
                'QuarterLabel': quarter_labels[quarter_idx],
                'Location': location,
                'Category': category,
                'Sales': round(sales, 2),
                'AdSpend': round(ad_spend, 2),
                'Year': quarter.year
            })

# Create customer data
customer_data = []
total_customers = 2000

# Age distribution parameters for each location
age_params = {
    'Tampa': (45, 15),      # Older demographic
    'Miami': (35, 12),      # Younger demographic
    'Orlando': (38, 14),    # Mixed demographic
    'Jacksonville': (42, 13)  # Middle-aged demographic
}

for location in locations:
    # Generate ages based on location demographics
    mean_age, std_age = age_params[location]
    customer_count = int(total_customers * {
        'Tampa': 0.3,
        'Miami': 0.35,
        'Orlando': 0.2,
        'Jacksonville': 0.15
    }[location])
    
    ages = np.random.normal(loc=mean_age, scale=std_age, size=customer_count)
    ages = np.clip(ages, 18, 80).astype(int)  # Ensure ages are between 18-80
    
    # Generate purchase amounts
    for age in ages:
        # Younger and older customers spend differently across categories
        if age < 30:
            category_preference = np.random.choice(categories, p=[0.3, 0.3, 0.1, 0.2, 0.1])
        elif age < 50:
            category_preference = np.random.choice(categories, p=[0.25, 0.2, 0.25, 0.15, 0.15])
        else:
            category_preference = np.random.choice(categories, p=[0.15, 0.1, 0.35, 0.1, 0.3])
        
        # Purchase amount based on age and category
        base_amount = np.random.gamma(shape=5, scale=20)
        
        # Product tier (budget, mid-range, premium)
        price_tier = np.random.choice(['Budget', 'Mid-range', 'Premium'], 
                                     p=[0.3, 0.5, 0.2])
        tier_factor = {'Budget': 0.7, 'Mid-range': 1.0, 'Premium': 1.8}[price_tier]
        
        purchase_amount = base_amount * tier_factor
        
        customer_data.append({
            'Location': location,
            'Age': age,
            'Category': category_preference,
            'PurchaseAmount': round(purchase_amount, 2),
            'PriceTier': price_tier
        })

# Create DataFrames
sales_df = pd.DataFrame(quarterly_data)
customer_df = pd.DataFrame(customer_data)

# Add some calculated columns
sales_df['Quarter_Num'] = sales_df['Quarter'].dt.quarter
sales_df['SalesPerDollarSpent'] = sales_df['Sales'] / sales_df['AdSpend']

# Print data info
print("\nSales Data Sample:")
print(sales_df.head())
print("\nCustomer Data Sample:")
print(customer_df.head())
print("\nDataFrames created successfully. Ready for visualization!")

# TODO 1: Time series visualization

# 1.1 Create line chart showing quarterly sales trends
def plot_quarterly_sales_trend():
    quarterly_sales = sales_df.groupby('QuarterLabel')['Sales'].sum()
    
    fig = plt.figure()
    plt.plot(quarterly_sales.index, quarterly_sales.values, marker='o')
    plt.title("Quarterly Sales Trend")
    plt.xlabel("Quarter")
    plt.ylabel("Sales ($)")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.xticks(rotation=45)
    
    return fig

plot_quarterly_sales_trend()


# 1.2 Create multi-line chart comparing sales trends across locations

def plot_location_sales_comparison():
    location_sales = sales_df.groupby(['QuarterLabel', 'Location'])['Sales'].sum().unstack()
    
    fig = plt.figure()
    
    for location in location_sales.columns:
        plt.plot(location_sales.index, location_sales[location], marker='o',label=location)
        
    plt.title("Quarterly Sales by Location")
    plt.xlabel("Quarters")
    plt.ylabel("Sales ($)")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.xticks(rotation=45)
    plt.legend()
        
    return fig

plot_location_sales_comparison()

# TODO 2: Categorical Comparison - Product Performance by location
# 2.1 Create grouped bar chart comparing category performance by location

def plot_category_performance_by_location():
    df = sales_df.groupby(['Category', 'Location'])['Sales'].sum().unstack()
    
    ax = df.plot(kind='bar')
    fig = ax.get_figure()
    plt.title("Category Performance by Location")
    plt.xlabel("Category")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    
    return fig

plot_category_performance_by_location()

# 2.2 Create stacked bar chart showing the composition of sales in each location. 

def plot_sales_composition_by_location():
    df = sales_df.groupby(['Location', 'Category'])['Sales'].sum().unstack()
    
    fig, ax = plt.subplots()
    df.plot(kind='bar', stacked=True, ax=ax)
    plt.title("Sales Composition by Location")
    plt.xlabel("Location")
    plt.ylabel("Sales ($)")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    
    return fig

plot_sales_composition_by_location()

# TODO 3: Relationship Anlysis
# 3.1 Create scatter plot to examine relationship between ad spend and sales
def plot_ad_spend_vs_sales():
    fig = plt.figure()
    
    plt.scatter(sales_df['AdSpend'], sales_df['Sales'])
    
    plt.title("Ad Spend vs Sales")
    plt.xlabel("Ad Spend ($)")
    plt.ylabel("Sales ($)")
    plt.grid(True, linestyle='--', alpha=0.6)
    
    return fig

plot_ad_spend_vs_sales()

# 3.2 Line chart showing sales per dollar spent on advertising over time
def plot_ad_efficiency_over_time():
    df = sales_df.copy()
    
    df['Efficiency'] = df['Sales'] / df['AdSpend']
    efficiency = df.groupby('QuarterLabel')['Efficiency'].mean()
    
    fig = plt.figure()
    
    plt.plot(efficiency.index, efficiency.values, marker='o')
    
    plt.title("Ad Efficiency Over Time")
    plt.xlabel("Quarter")
    plt.ylabel("Sales per $1 Ad Spend")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.6)
    
    return fig

plot_ad_efficiency_over_time()
    
# TODO 4: Distribution Analysis - Customer Demographics
# 4.1 histograms of customer age distribution
def plot_customer_age_distribution():
    fig, ax = plt.subplots()
    plt.hist(customer_df['Age'],
             bins=15,
             color='teal',
             edgecolor='black')
    
    plt.title("Distribution of Customer Age")
    plt.xlabel("Age")
    plt.ylabel("Frequency (Number of Customer Ages")
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    
    return fig
plot_customer_age_distribution()

# 4.2 Box plots comparing purchase amounts by age groups
def plot_purchase_by_age_group():
    fig = plt.figure(figsize=(8,5))
    
    plt.boxplot(customer_df['PurchaseAmount'])
    plt.title("Purchase Amount Distribution")
    plt.ylabel("Purchase Amount ($)")
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    
    return fig
plot_purchase_by_age_group()

# TODO 5: Sales Distribution - Pricing Tiers

# 5.1 Create histogram of purchase amounts
def plot_purchase_amount_distribution():
    fig, ax = plt.subplots()
    
    ax.hist(customer_df['PurchaseAmount'], bins=15)
    ax.set_title("Distribution of Purchase Amounts")
    ax.set_xlabel("Purchase Amount ($)")
    ax.set_ylabel("frequency")
    
    return fig
plot_purchase_amount_distribution


# 5.2 Pie chart showing sales breakdown by price tier
def plot_sales_by_price_tier():
    price_counts = customer_df['PriceTier'].value_counts()
    s_share = pd.Series(price_counts.values, index=price_counts.index)
    fig = plt.figure(figsize=(7, 7))
    
    plt.pie(
        s_share,
        labels=s_share.index,
        autopct='%1.1f%%',
        startangle=90
    )
    
    plt.title("Sales Breakdown by Price Tier")
    
    return fig
plot_sales_by_price_tier()

# TODO 6: Market Share Analysis
 
# 6.1 Pie chart showing sales breakdown by category
def plot_category_market_share():
    category_counts = customer_df['Category'].value_counts()
    s_share = pd.Series(category_counts.values, index=category_counts.index)
    fig = plt.figure(figsize=(7, 7))
    
    plt.pie(
        s_share,
        labels=s_share.index,
        autopct='%1.1f%%',
        startangle=90
    )
    
    plt.title("Sales Breakdown by Category")
    
    return fig
plot_category_market_share()

# 6.2 Pie chart showing sales breakdown by location
def plot_location_sales_distribution():
    location_counts = customer_df['Location'].value_counts()
    s_share = pd.Series(location_counts.values, index=location_counts.index)
    fig = plt.figure(figsize=(7, 7))
    
    plt.pie(
        s_share,
        labels=s_share.index,
        autopct='%1.1f%%',
        startangle=90
    )
    
    plt.title("Sales Breakdown by Location")
    
    return fig
plot_location_sales_distribution()
plt.show()

# TODO 7

def create_business_dashboard():
    """
    Create a comprehensive dashboard with multiple subplots highlighting key business insights.
    REQUIRED: Return the figure object with at least 4 subplots
    """
    # Your code here
    pass


# Main function to execute all visualizations
# REQUIRED: Do not modify this function name
def main():
    print("\n" + "=" * 60)
    print("SUNCOAST RETAIL VISUAL ANALYSIS RESULTS")
    print("=" * 60)
    
    # REQUIRED: Call all visualization functions and store figures
    # Store each figure in a variable for potential saving/display
    
    # Time Series Analysis
    fig1 = plot_quarterly_sales_trend()
    fig2 = plot_location_sales_comparison()
    
    # Categorical Comparison
    fig3 = plot_category_performance_by_location()
    fig4 = plot_sales_composition_by_location()
    
    # Relationship Analysis
    fig5 = plot_ad_spend_vs_sales()
    fig6 = plot_ad_efficiency_over_time()
    
    # Distribution Analysis
    fig7 = plot_customer_age_distribution()
    fig8 = plot_purchase_by_age_group()
    
    # Sales Distribution
    fig9 = plot_purchase_amount_distribution()
    fig10 = plot_sales_by_price_tier()
    
    # Market Share Analysis
    fig11 = plot_category_market_share()
    fig12 = plot_location_sales_distribution()
    
    # Comprehensive Dashboard
    fig13 = create_business_dashboard()
    
    # REQUIRED: Add business insights summary
    print("\nKEY BUSINESS INSIGHTS:")
    # Your insights here based on the visualizations
    
    # Display all figures
    plt.show()

# Run the main function
if __name__ == "__main__":
    main()