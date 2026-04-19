from datetime import datetime
import json
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def update_country(row):
    if str(row['born_in']).strip() == '':
        if "," in str(row['place_of_birth']):
            row['born_in'] = str(row['place_of_birth']).split(",")[-1].strip()
        else:
            row['born_in'] = None
    if str(row.born_in) in ['US', 'United States', 'U.S.']:
        row.born_in = "USA"
    if str(row.born_in) in ['United Kingdom']:
        row.born_in = "UK"
    return row


def age_at_prize(row):
    row['year_born'] = pd.to_datetime(row['date_of_birth']).date().year
    row['age_of_winning'] = row['year'] - row['year_born']
    return row


def recode_country(row):
    smaller_countries = data['born_in'].value_counts()
    smaller_countries = smaller_countries[smaller_countries < 25]
    row['country'] = row['born_in']
    if row['born_in'] in smaller_countries:
        row['country'] = "Other countries"
    return row


def abs_values(pct, values):
    abs = int(pct / 100 * sum(values))
    return f'{pct:.2f}%\n({abs:.0f})'


if __name__ == "__main__":
    # Write your solution here
    with open(r'data/nobel_laureates.json', 'r') as file:
        json_data = json.load(file)
        data = pd.DataFrame(json_data)
        data.dropna(subset=['gender'], inplace=True)
        data = data.apply(update_country, axis=1)
        data = data[data['born_in'].astype(str).str.strip() != '']
        data = data.dropna(subset=['born_in'])
        data.reset_index(drop=True, inplace=True)
        data = data.apply(age_at_prize, axis=1)
        # print([x for x in data.year_born])
        # print([x for x in data.age_of_winning])
        data = data.apply(recode_country, axis=1)

        # --- pie chart
        # pie_data = data['country'].value_counts()
        # plt.figure(figsize=(12, 12))
        # values = (x for x in pie_data)
        # colors = ['blue', 'orange', 'red', 'yellow', 'green', 'pink', 'brown', 'cyan', 'purple']
        # plt.pie(pie_data, colors=colors, labels=pie_data.index, autopct=lambda pct: abs_values(pct, pie_data),
        #         explode=[0, 0, 0, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, ])

        data.dropna(subset=['category'], inplace=True)
        data = data[data['category'] != '']

        # --- bar chart
        # males = data[data['gender'] == 'male']['category'].value_counts().sort_index()
        # females = data[data['gender'] == 'female']['category'].value_counts().sort_index()
        # categories = sorted(set(list(males.index) + list(females.index)))
        # x_axis = np.arange(len(categories))
        #
        # plt.figure(figsize=(10, 10))
        # plt.xticks(x_axis, categories)
        # plt.bar(x_axis - 0.2, males, width=0.4, label="Males", color="blue")
        # plt.bar(x_axis + 0.2, females, width=0.4, label="Females", color="crimson")
        #
        # plt.title("The total count of male and female Nobel Prize winners by categories", fontsize=20)
        # plt.xlabel("Category", fontsize=14)
        # plt.ylabel("Nobel Laureates Count", fontsize=14)
        # plt.legend()

        # --- box plot
        # print(data.info())
        # exit()
        print(data)
        fig, ax = plt.subplots(1, figsize=(10, 10))

        groups, values = zip(*data.groupby('category')['age_of_winning'])
        values = list(values) + [data['age_of_winning']]
        groups = list(groups) + ["All categories"]

        plt.title("Distribution of Ages by Category", fontsize=20)
        plt.xlabel("Category", fontsize=14)
        plt.ylabel("Age of obtaining the Nobel Prize",fontsize=14)
        plt.boxplot(values, showmeans=True, tick_labels=groups)

        plt.show()