import pandas as pd
import matplotlib.pyplot as plt

# wczytanie pliku Excel
df = pd.read_excel("department-salary-summary-analyst-done.xlsx")

# wyświetlenie danych w terminalu
print(df)

# sortowanie działów po średniej pensji
df_sorted = df.sort_values(by="AvgSalary", ascending=False)

# tworzenie wykresu
plt.figure(figsize=(10,6))

plt.bar(df_sorted["Department"], df_sorted["AvgSalary"])

# opis wykresu
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# obrót nazw działów
plt.xticks(rotation=45)

# zapis wykresu
plt.tight_layout()
plt.savefig("wykres.png")

print("Nowy wykres zapisany jako wykres.png")



# drugi wykres – różnica od średniej firmy
plt.figure(figsize=(10,6))

plt.bar(df["Department"], df["DifferenceFromCompanyAverage"])

plt.axhline(0)  # linia pozioma dla średniej firmy

plt.title("Difference from Company Average Salary")
plt.xlabel("Department")
plt.ylabel("Difference from Company Average")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("wykres_difference.png")

print("Drugi wykres zapisany jako wykres_difference.png")
