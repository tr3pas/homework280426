import pandas as pd
import numpy as np

"""

ЗАВДАННЯ 1

"""

data = {
    'Name': ['Alex', 'Bella', 'Chris'],
    'Age': [30, 25, 35],
    'City': ['Kyiv', 'Lviv', 'Odesa']
}
df = pd.DataFrame(data)


df['Salary'] = [50000, 60000, 55000]

print(df)


df.drop('Age', axis=1, inplace=True)

print(df)

new_data = {
    'Name': ['Diana'],
    'City': ['Dnipro'],
    'Salary': [58000]}

new_df = pd.DataFrame(new_data)

df = pd.concat([df,new_df], ignore_index=True)

print(df)


df.drop(0, axis=0, inplace=True)

print(df)

df['Department'] = 'Sales'

print(df)

df.drop('Salary', axis=1, inplace=True)

print(df)


"""

ЗАВДАННЯ 2

"""

data = {
    'Product': ['Book', 'Pen', 'Notebook'],
    'Price': [15, 2, 5],
    'Stock': [100, 500, 200]
}
df = pd.DataFrame(data)

df['Discount'] = '10%'
print(df)

df.drop('Stock', axis=1, inplace=True)
print(df)

new_data = {'Product': ['Pencil'],
            'Price': [1],
            'Discount': ['5%']}

new_df = pd.DataFrame(new_data)

df = pd.concat([df,new_df],ignore_index=True)
print(df)

df.drop(1, axis=0, inplace=True)
print(df)

df['Supplier'] = 'Stationery Co.'
print(df)

df.drop(2, axis=0, inplace=True)
print(df)