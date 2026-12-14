# import pandas as pd
import numpy as np

# df = pd.DataFrame({
#     "category": ["A", "B", "A", "B", "A", "B", "A", "B"],
#     "price": [100, 200, np.nan, 300, 150, np.nan, 250, 400],
#     "quantity": [2, 3, 5, 1, 4, 2, 1, 3],
#     "returned": [0, 0, 1, 0, 0, 0, 1, 0]
# })

# df["price"] = df["price"].fillna(df.groupby('category')['price'].transform('median'))
# df["revenue"] = df['price']*df['quantity']
# new_df = df[(df['returned'] == 0) & (df['quantity'] >= 2)]
# print(new_df.groupby('category')['revenue'].sum())


def gini(y):
    values, counts = np.unique(y, return_counts=True)
    return 1 - ((counts / len(y))**2).sum()


def split_gini(X, y, threshold):
    mask = X <= threshold
    L = y[mask]
    R = y[~mask]
    len_L = len(L)
    len_y = len(y)
    if len_L == 0 or len_L == len(X):
        return np.inf
    else:
        return len_L*gini(L)/ len_y + (len_y - len_L)*gini(R) / len_y
#
#
# X = np.array([
#     [5,  1],
#     [12, 2],
#     [19, 3],
#     [25, 1],
#     [40, 3],
#     [55, 3]
# ])
#
# y = np.array([1, 1, 0, 1, 0, 0])
#
def best_split(X, y):
    X_unique = [np.unique(X[:, j]) for j in range(len(X[0]))]
    min_gini = 1
    for arr in range(len(X_unique)):
        for pr in range(len(X_unique[arr])-1):
            porog = abs(X_unique[arr][pr + 1] - X_unique[arr][pr]) / 2
            current_gini = split_gini(X[:, arr], y, X_unique[arr][pr] + porog)
            if current_gini < min_gini:
                min_gini = current_gini
                best_treshold = X_unique[arr][pr] + porog
                best_feature = arr
    return best_feature, best_treshold, min_gini
#
# print(best_split(X, y))

from sklearn.model_selection import train_test_split
import pandas as pd


url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)
df['family_size'] = df['sibsp'] + df['parch'] + 1
X = df[['pclass', 'sex', 'age', 'fare', 'family_size']].copy()
X['sex'] = X['sex'].map({'male': 1, 'female': 0})
y = df['survived'].copy()
X_train, X_validation_test, y_train, y_validation_test = train_test_split(X, y, test_size=0.4, random_state=42)
X_validation, X_test, y_validation, y_test = train_test_split(X_validation_test, y_validation_test, test_size=0.5, random_state=42)
median_age = X_train['age'].median()
for p in [X_train, X_validation, X_test]:
    p['age'] = p['age'].fillna(median_age)
# print(X_train.shape, X_validation.shape, X_test.shape, y_train.shape, y_validation.shape, y_test.shape)

print(best_split(X_train, y_train))