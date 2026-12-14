# import pandas as pd
#
# df = pd.DataFrame({
#     "age": [18, 25, 32, 40],
#     "salary": [40000, 65000, 80000, 95000],
#     "city": ["Moscow", "Kazan", "Moscow", "Omsk"]
# })
#
# print(df[(df["age"] > 20) & (df["city"] == "Moscow")]["salary"].mean())
# print(df.groupby("city")["salary"].mean())


# import numpy as np
# import pandas as pd
#
# df = pd.DataFrame({
#     "age": [18, np.nan, 32, 40, np.nan],
#     "salary": [40000, 65000, np.nan, 95000, 50000]
# })
# print(df["age"].isna().sum())
# print(df["salary"].isna().sum())
# df["age"] = df["age"].fillna(df["age"].median())
# df["salary"] = df["salary"].fillna(df["salary"].mean())
# print(df)


import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)

# print("Пассажиров: ", df.shape[0], "Столбцов: ", df.shape[1])
# print(*[f'{key}: {df[key].isna().sum()} ' if df[key].isna().sum() != 0 else '' for key in df.columns])
# print(df["survived"].sum()/df.shape[0])

# print(df.groupby(['sex', 'pclass'])['survived'].mean() * 100)
df['family_size'] = df['sibsp'] + df['parch'] + 1
df['is_alone'] = (df['family_size'] == 1).astype(int)
# print(df.groupby('is_alone')['survived'].mean()*100)


# print(df.groupby(['pclass', 'sex'])['age'].transform('median'))
# print(df['age'])
# df['age'] = df['age'].fillna(df.groupby(['pclass', 'sex'])['age'].transform('median'))
# print(df['age'].isna().sum())



from sklearn.model_selection import train_test_split


X = df[['pclass', 'sex', 'age', 'fare', 'family_size']].copy()
X['sex'] = X['sex'].map({'male': 0, 'female': 1})
y = df['survived']
test_size = 0.2
random_state = 42
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
X_train['age'] = X_train['age'].fillna(X_train['age'].median())
X_test['age'] = X_test['age'].fillna(X_train['age'].median())
# print(X_train.shape, y_train.shape, X_test.shape, y_test.shape)
# print(X_train['age'].isna().sum())
# print(X_test['age'].isna().sum())

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

majority_class = y_train.mode().iloc[0]
print((y_test == majority_class).mean())