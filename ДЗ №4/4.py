import pandas as pd
import numpy as np

df = pd.read_csv("ДЗ №4/train.csv")
shape_before_processing = df.shape #размер до обработки для 26
#print(df)
#задание 7
print("задание 7")
n = int(input("Выводим первые строки: "))
print(df.head(n))
print(" ")

#задание 8
print("задание 8")
print(df.tail(5))
print(" ")

#задание 9
print("задание 9")
print(df.shape)
print(" ")

#задание 10
print("задание 10")
print(df.columns)
print(" ")

#задание 11
print("задание 11")
print(df.dtypes)
print(" ")

#задание 12(вывожу только числовые)
print("задание 12")
print(df.select_dtypes(include="number").columns)
print(" ")

#задание 13
print("задание 13")
print(df.describe())
print(" ")

#задание 14
print("задание 14")
print(df["Pclass"].value_counts())
print(" ")

#задание 15
print("задание 15")
print(df["Embarked"].nunique())
print(" ")

#задание 16
print("задание 16")
print(df.isnull().sum())
print(" ")

#задание 17
print("задание 17")
print(df.isnull().sum() / len(df) * 100)
print(" ")

#задание 18(столбец с большим кол-вом пропусков)
print("задание 18")
missing = df.isnull().sum()
print(missing.idxmax())
print(" ")

#задание 19(статистика возрастов до заполнения пропусков)
print("задание 19")
print("Среднее:", df["Age"].mean())
print("Медиана:", df["Age"].median())
print("Минимум:", df["Age"].min())
print("Максимум:", df["Age"].max())
print("Стандартное отклонение:", df["Age"].std())
print("Количество известных возрастов:", df["Age"].count())
print(" ")

#задание 20(заполняем пропуски медианой в age)
print("задание 20")
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)
print(" ")

#задание 21(новая статистика)
print("задание 21")
print("Среднее:", df["Age"].mean())
print("Медиана:", df["Age"].median())
print("Минимум:", df["Age"].min())
print("Максимум:", df["Age"].max())
print("Стандартное отклонение:", df["Age"].std())
print("Количество известных возрастов:", df["Age"].count())
print(" ")

#задание 22(до/после)
print("задание 22")
comparison = pd.DataFrame({
    "До обработки": [
        30.27,
        27,
        0.17,
        76,
        14.18,
        332
    ],
    "После обработки": [
        df["Age"].mean(),
        df["Age"].median(),
        df["Age"].min(),
        df["Age"].max(),
        df["Age"].std(),
        df["Age"].count()
    ]
}, index=[
    "Среднее",
    "Медиана",
    "Минимальный возраст",
    "Максимальный возраст",
    "Стандартное отклонение",
    "Количество известных значений"
])

print(comparison)
print(" ")

#задание 23(удаляем строки без embarked)
print("задание 23")
df = df.dropna(subset=["Embarked"])
print(" ")

#задание 24(проверяем долю пропусков в cabin и удаляем если больше 50%)
print("задание 24")
cabin_missing_percent = df["Cabin"].isnull().sum() / len(df) * 100

print("Процент пропусков в Cabin:", cabin_missing_percent)

if cabin_missing_percent > 50:
    df = df.drop(columns=["Cabin"])
    print("удалили Cabin")
print(" ")

#задание 25(пропуски после обработки)
print("задание 25")
print(df.isnull().sum())
print(" ")

#задание 26
print("задание 26")
shape_after_processing = df.shape

print("Размер до обработки:", shape_before_processing)
print("Размер после обработки:", shape_after_processing)
print(" ")

#задание 31(процент выживших)
print("задание 31")
survived = df["Survived"].to_numpy()

survival_percent = np.mean(survived) * 100

print(survival_percent)
print(" ")

#задание 32
print("задание 32")
male_survived = df[df["Sex"] == "male"]["Survived"].to_numpy()

female_survived = df[df["Sex"] == "female"]["Survived"].to_numpy()

male_percent = np.mean(male_survived) * 100
female_percent = np.mean(female_survived) * 100

print("Процент выживших мужчин:", male_percent)
print("Процент выживших женщин:", female_percent)
print(" ")

#задание 33
print("задание 33")
male_age = df[df["Sex"] == "male"]["Age"].to_numpy()

female_age = df[df["Sex"] == "female"]["Age"].to_numpy()

male_mean_age = np.mean(male_age)
female_mean_age = np.mean(female_age)

print("Средний возраст мужчин:", male_mean_age)
print("Средний возраст женщин:", female_mean_age)
print(" ")

#задание 34
print("задание 34")
male_survivors_age = df[
    (df["Sex"] == "male") & (df["Survived"] == 1)
]["Age"].to_numpy()

male_dead_age = df[
    (df["Sex"] == "male") & (df["Survived"] == 0)
]["Age"].to_numpy()

female_survivors_age = df[
    (df["Sex"] == "female") & (df["Survived"] == 1)
]["Age"].to_numpy()

female_dead_age = df[
    (df["Sex"] == "female") & (df["Survived"] == 0)
]["Age"].to_numpy()
print(" ")

#задание 35(про билеты)
print("задание 35")
fare = df["Fare"].to_numpy()

print("Минимальная стоимость билета:", np.nanmin(fare))
print("Максимальная стоимость билета:", np.nanmax(fare))
print("Средняя стоимость билета:", np.nanmean(fare))
print(" ")

#задание 36
age = df["Age"].to_numpy()

age_std = np.std(age)

print("Стандартное отклонение возраста:", age_std)
print(" ")

#задание 1*
print("задание 1*")
men_older_30_first = df[
    (df["Sex"] == "male") &
    (df["Age"] > 30) &
    (df["Pclass"] == 1)
]

print("Количество пассажиров:", len(men_older_30_first))
print(men_older_30_first.head(10))
print(" ")


#задание 2*
print("задание 2*")
condition = (
    (df["Age"] < 18) |
    ((df["Sex"] == "female") & (df["Survived"] == 1))
)

selected_passengers = df[condition]

print("Количество пассажиров:", len(selected_passengers))
print(selected_passengers.head(10))
print(" ")

#задание 3*
print("задание 3*")
third_class = df[df["Pclass"] == 3]
average_fare_third = third_class["Fare"].mean()


above_average = third_class[
    third_class["Fare"] > average_fare_third
]

print("Количество пассажиров:", len(above_average))
print(above_average.head(10))
print(" ")


#задание 4*
print("задание 4*")
passengers_20_40_s = df[
    (df["Age"] >= 20) &
    (df["Age"] <= 40) &
    (df["Embarked"] == "S")
]

print("Количество пассажиров:", len(passengers_20_40_s))
print(passengers_20_40_s.head(10))
print(" ")

#задание 37
print("задание 37")
grouped = df.groupby(["Pclass", "Sex"])
statistics = grouped.agg(
    Passenger_Count=("PassengerId", "count"),
    Average_Age=("Age", "mean"),
    Survival_Percent=("Survived", "mean"),
    Average_Fare=("Fare", "mean")
)

statistics["Survival_Percent"] = statistics["Survival_Percent"] * 100

print(statistics)
print(" ")

#задание 38
print("задание 38")
embarked_statistics = df.groupby("Embarked").agg(
    Passenger_Count=("PassengerId", "count"),
    Survival_Percent=("Survived", "mean")
)

embarked_statistics["Survival_Percent"] = (
    embarked_statistics["Survival_Percent"] * 100
)

print(embarked_statistics)
print(" ")

#задание 39
print("задание 39")
class_survival = df.groupby("Pclass")["Survived"].mean() * 100

print(class_survival)
best_class = class_survival.idxmax()
best_percent = class_survival.max()

print("Класс с наибольшим процентом выживших:", best_class)
print("Процент выживших:", best_percent)
print(" ")

#задание 40
print("задание 40")
df.to_csv("ДЗ №4/titanic_processed.csv", index=False)

print("сохранили новый обработынный csv'шник")
print(" ")
#задание 41
print("задание 41")
statistics.to_csv("ДЗ №4/titanic_statistics.csv")

print("новая стата")
print(" ")
#задание 42
print("задание 42")
df_check = pd.read_csv("titanic_processed.csv")

#должен читаться
print("проверяю что читается")
print(df_check.head())

print(df_check.shape)

