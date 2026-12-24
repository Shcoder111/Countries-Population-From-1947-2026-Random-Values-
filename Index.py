import pandas as pd
import matplotlib.pyplot as plt

Data  = {
    'Country' : ['India', 'USA', 'Nepal', 'Brazil', 'Portugal', 'Japan'],
    'Population_1947' : [372, 573, 829, 112, 987, 999],
    'Population_2026' : [9990, 5730, 8290, 1120, 9870, 3720]
}
Df = pd.DataFrame(Data)

print("Original Data - ")
print(Df)

Df['population_Growth'] = (Df['Population_2026'] - Df['Population_1947'])

print("\nPOPULATION-GROWTH")
print(Df)

Average = Df['population_Growth'].mean()

print("\nAVERAGE POPULATION GROWTH:", Average)

highest = Df['population_Growth'].max()

print("HIGHEST POPULATION GROWTH - ", highest)

print("HIGHEST POPULATION GROWTH:", highest)

Df = Df.sort_values(
    'population_Growth',
    ascending = False
)

print("\nSorted Data - ")
print(Df)

plt.figure(figsize=(12,6))

plt.bar(
    Df['Country'],
    Df['population_Growth'],
    width=0.6
)
plt.xlabel('COUNTRIES')
plt.ylabel('POPULATION GROWTH(IN MILLIONS)')

plt.title('POPULATION GROWTH FROM 1947 TO 2026')

plt.xticks(rotation=-45)

plt.show()