''' Exercise #6. Python for Engineers.'''

import pandas as pd
from matplotlib.axes import SubplotBase
import matplotlib.pyplot as plt


#########################################
# Question 1 - do not delete this comment
#########################################

def read_both_files(cities_file, orders_file):
    cities_table = pd.read_csv(cities_file)
    orders_table = pd.read_csv(orders_file)
    cities_table['Expenses'] = cities_table['Expenses'].fillna(cities_table['Expenses'].median())
    orders_table['Price'] = orders_table['Price'].fillna(orders_table['Price'].median())
    return cities_table, orders_table


#########################################
# Question 2 - do not delete this comment
#########################################
def fuse_both_tables(df_cities, df_orders):
    return pd.merge(df_cities, df_orders, on='City', how='inner')


#########################################
# Question 3 - do not delete this comment
#########################################
def scatter_prices_vs_expenses_plot(df_fused):
    fig, ax = plt.subplots()

    ax.scatter(df_fused['Price'], df_fused['Expenses'])

    ax.set_title('Price vs Expenses')
    ax.set_xlabel('Price')
    ax.set_ylabel('Expenses')
    
    return ax

#########################################
# Question 4 - do not delete this comment
#########################################
def bar_plot_total_price_per_city(df_fused):
    sum_per_city = df_fused.groupby('City')['Price'].sum()

    fig, ax = plt.subplots()

    ax.bar(x=sum_per_city.index, height=sum_per_city.values)

    ax.set_title('Total Price per City')
    ax.set_xlabel('City')
    ax.set_ylabel('Total Price')

    return ax

#########################################
# Question 5 - do not delete this comment
#########################################
def add_revenue_per_order(df_fused):
    df_fused['Revenue'] = df_fused['Price'] - df_fused['Expenses']   

#########################################
# Question 6 - do not delete this comment
#########################################
def highest_order_per_city(df_fused):
    best_indices = df_fused.groupby('City')['Price'].idxmax()
    return df_fused.loc[best_indices.values, 'Client']

def highest_order_per_city_index(df_fused):
    df_with_client_index = df_fused.set_index('Client')
    return df_with_client_index.groupby('City')['Price'].idxmax()

#########################################
# Question 7 - do not delete this comment
#########################################
def calculate_adjusted_prices(df_fused):

    def get_new_price(row):
        if row['Shortcut'] == True and row['Duration'] > 1:
            return row['Price'] * 0.75
        elif row['Shortcut'] == False and row['Duration'] > 2:
            return row['Price'] * 0.80
        else:
            return row['Price']
    updated_prices = df_fused.apply(get_new_price, axis=1)
    return updated_prices.sum()


#########################################
# Question 8 - do not delete this comment
#########################################
def hourly_revenue_per_city(df_cities, df_orders):
    total_prices = df_orders.groupby('City')['Price'].sum()
    df_cities_indexed = df_cities.set_index('City')
    df = (total_prices - df_cities_indexed['Expenses'])/df_cities_indexed['Duration']
    return df

def drop_nonprofitable_cities(df_cities, df_orders):
    hourly_rev = hourly_revenue_per_city(df_cities, df_orders)
    profitable_cities = hourly_rev[hourly_rev > 0].index
    df_fused = fuse_both_tables(df_cities, df_orders)
    return df_fused[df_fused['City'].isin(profitable_cities)]


#########################################
# Question 9 - do not delete this comment
#########################################
def drop_least_lucrative_city(df_cities, df_orders):
    hourly_rev = hourly_revenue_per_city(df_cities, df_orders)
    worst_city = hourly_rev.idxmin()
    worst_value = hourly_rev.min()
    print(f"{worst_city}, {worst_value}")
    df_fused = fuse_both_tables(df_cities, df_orders)

    return df_fused[df_fused['City'] != worst_city]


if __name__ == '__main__':
    print("===   1   ===")
    df_cities, df_orders = read_both_files("cities.csv", "orders.csv")
    print("cities:")
    print(df_cities)
    print("orders:")
    print(df_orders)

    print("===   2   ===")
    df_fused = fuse_both_tables(df_cities, df_orders)
    print(df_fused)

    print("===   3   ===")
    ax = scatter_prices_vs_expenses_plot(df_fused)
    print("Is correct return type?", isinstance(ax, SubplotBase))
    plt.show()

    print("===   4   ===")
    ax = bar_plot_total_price_per_city(df_fused)
    print("Is correct return type?", isinstance(ax, SubplotBase))
    plt.show()

    print("===   5   ===")
    df_fused_cpy = df_fused.copy()
    add_revenue_per_order(df_fused_cpy)
    print(df_fused_cpy)

    print("===   6a   ===")
    clients = highest_order_per_city(df_fused)
    print(clients)

    print("===   6b   ===")
    clients = highest_order_per_city_index(df_fused)
    print(clients)

    print("===   7   ===")
    df_7 = calculate_adjusted_prices(df_fused)
    print(df_7)

    print("===   8a   ===")
    daily_revenue = hourly_revenue_per_city(df_cities, df_orders)
    print(daily_revenue)

    print("===   8b   ===")
    df_profitable = drop_nonprofitable_cities(df_cities, df_orders)
    print(df_profitable)

    print("===   9   ===")
    df_9 = drop_least_lucrative_city(df_cities, df_orders)
    print(df_9)
