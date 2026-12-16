# Лабораторна робота №5. 
# Варіант: 2
# Виконав: Мерзлікін Микита Олегович, КН-226с

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from urllib.request import urlretrieve


print('Версія Pandas:', pd.__version__)
print('Варіант:', (7 + 4) % 5 + 1)

path = Path(__file__).resolve().parent / 'NationalNames.csv'
mirror = 'https://raw.githubusercontent.com/jcbain/celeb_baby_names/master/data/NationalNames.csv'

if not path.exists():
    try:
        urlretrieve(mirror, path)
    except Exception:
        path.unlink(missing_ok=True)
        raise FileNotFoundError('Завантажте NationalNames.csv з Kaggle і покладіть поруч із main.py.') from None

if not path.exists():
    raise FileNotFoundError('Файл NationalNames.csv не знайдено.')

df = pd.read_csv(path)
required = {'Id', 'Name', 'Year', 'Gender', 'Count'}
if not required.issubset(df.columns):
    raise ValueError('Неправильна структура CSV: очікуються Id, Name, Year, Gender, Count.')
if df.empty or df[['Name', 'Year', 'Gender', 'Count']].isna().any().any():
    raise ValueError('Набір порожній або містить пропущені обов’язкові значення.')
assert set(df['Gender'].unique()) == {'F', 'M'}
print('Кількість записів:', len(df))
print('Період:', df['Year'].min(), '—', df['Year'].max())

print(df.columns.tolist())

df.info()
print(df.describe())

print('Кількість унікальних імен:', df['Name'].nunique())

most_popular = df.loc[df['Count'].idxmax()]
print(most_popular.to_frame().T)

min_count = df['Count'].min()
print('Мінімальне Count:', min_count)
print('Кількість записів:', (df['Count'] == min_count).sum())

unique_by_year = df.groupby('Year')['Name'].nunique()
year_max_names = unique_by_year.idxmax()
print('Рік:', year_max_names)
print('Кількість імен:', unique_by_year.loc[year_max_names])

year_data = df[df['Year'] == year_max_names]
print(year_data.loc[[year_data['Count'].idxmax()]])

jacob = df[(df['Name'] == 'Jacob') & (df['Gender'] == 'F')]
if jacob.empty:
    print('Немає записів для жіночого імені Jacob.')
else:
    print(jacob.loc[[jacob['Count'].idxmax()]])

gender_per_year = df.groupby(['Year', 'Name'])['Gender'].nunique()
neutral_per_year = gender_per_year.eq(2).groupby(level='Year').sum()
print('Рік:', neutral_per_year.idxmax())
print('Кількість імен:', neutral_per_year.max())

births_by_year = df.groupby('Year')['Count'].sum()
print('Рік:', births_by_year.idxmax())
print('Кількість дітей:', births_by_year.max())

births_by_gender = df.groupby(['Year', 'Gender'])['Count'].sum().unstack(fill_value=0)
births_by_gender = births_by_gender[['F', 'M']]
print(births_by_gender)

girls_more = births_by_gender['F'] > births_by_gender['M']
print('Кількість років:', girls_more.sum())

fig, ax = plt.subplots(figsize=(11, 5), dpi=110)
ax.plot(births_by_gender.index, births_by_gender['F'], label='Дівчатка', linestyle='-', color='tab:orange')
ax.plot(births_by_gender.index, births_by_gender['M'], label='Хлопчики', linestyle='--', color='tab:blue')
ax.set_title('Кількість народжень за роками')
ax.set_xlabel('Рік')
ax.set_ylabel('Кількість дітей')
ax.ticklabel_format(style='plain', axis='y')
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(path.parent / 'births_by_year.png', dpi=150, bbox_inches='tight')
plt.show()

gender_per_name = df.groupby('Name')['Gender'].nunique()
neutral_names = gender_per_name[gender_per_name == 2].index
print('Кількість гендерно-нейтральних імен:', len(neutral_names))

years_count = df['Year'].nunique()
print('Кількість років:', years_count)

neutral_data = df[df['Name'].isin(neutral_names)]
name_years = neutral_data.groupby('Name')['Year'].nunique()
every_year_names = name_years[name_years == years_count].index
popular_neutral = (neutral_data[neutral_data['Name'].isin(every_year_names)]
                   .groupby('Name')['Count'].sum().sort_values(ascending=False))
print('Кількість таких імен:', len(popular_neutral))
print(popular_neutral.to_frame('TotalCount'))

rare_records = df[df['Count'] == min_count]
rare_totals = rare_records.groupby('Name')['Count'].sum().sort_values(ascending=False)
max_rare_total = rare_totals.max()
print(rare_totals[rare_totals == max_rare_total].to_frame('TotalCount'))

top_indices = df.groupby('Year')['Count'].idxmax()
top_by_year = df.loc[top_indices, ['Year', 'Name', 'Gender', 'Count']].sort_values('Year').reset_index(drop=True)
print(top_by_year)
