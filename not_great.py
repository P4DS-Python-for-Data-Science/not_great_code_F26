"""Clean ModCloth height data and plot unique LEGO colors per year."""
import json

import matplotlib.pyplot as plt
import pandas as pd

get_ipython().run_line_magic('matplotlib', 'inline')


def height_to_inches(height):
    """Convert a height string such as '5ft 6in' to total inches.

    Missing values are returned unchanged.
    """
    if pd.isna(height):
        return height

    parts = height.split('ft')
    inches = int(parts[0]) * 12
    if len(parts) == 2 and parts[1] != '':
        inches += int(parts[1].split('in')[0])
    return inches


# ModCloth data: one JSON record per line
with open('modcloth_final_data.json') as f:
    modcloth_data = pd.DataFrame([json.loads(line) for line in f])

modcloth_data['height'] = modcloth_data['height'].apply(height_to_inches)

# LEGO data
sets = pd.read_csv('sets.csv')
colors = pd.read_csv('colors.csv')
inventories = pd.read_csv('inventories.csv')
inventory_parts = pd.read_csv('inventory_parts.csv')

parts_with_colors = inventory_parts.merge(
    colors, left_on='color_id', right_on='id', how='inner')
parts_with_inventories = parts_with_colors.merge(
    inventories, left_on='inventory_id', right_on='id', how='inner')
parts_with_sets = parts_with_inventories.merge(
    sets, on='set_num', how='inner')

colors_per_year = pd.pivot_table(
    data=parts_with_sets, values='rgb', index='year', aggfunc='nunique')

plt.plot(colors_per_year)
plt.axvline(x=2004, c='r')
plt.ylabel('unique colors per year')



