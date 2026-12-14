# Диагностика.

# def mse(y_true, y_pred):
#     mse_result = 0
#     n = len(y_true)
#     for i in range(n):
#         mse_result += (y_true[i] - y_pred[i]) ** 2
#     return mse_result/n
#
# def normalize(data):
#     data_min = min(data)
#     data_max = max(data)
#     data_normalized = [(xi - data_min)/(data_max - data_min) if data_max != data_min else 0 for xi in data]
#
#     return data_normalized
#
# def predict(X, w):
#     predictions = []
#     for i in range(len(X)):
#         temp = 0
#         for j in range(len(X[i])):
#             temp += X[i][j] * w[j]
#         predictions.append(temp)
#     return predictions
#
# print(predict([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3]))


#Начало NumPy.
import numpy as np

# X = np.array([
#     [1, 2, 3, 4],
#     [5, 6, 7, 8],
#     [9, 10, 11, 12]
# ])
#
# print(X.sum())
#
#
# def normalize(X):
#     if X.max() != X.min():
#         return (X - X.min()) / (X.max() - X.min())
#     else:
#         return np.zeros_like(X)
# print(normalize(np.array([5, 5, 5])))

# def predict(X, w, b):
#     return X @ w + b
#
#
# X = np.array([[1, 2, 3], [4, 5, 6]])
# w = np.array([2, -1, 3])
# b = 5
#
# print(predict(X, w, b))

# X = np.array([
#     [45, 2, 8],
#     [65, 3, 12],
#     [30, 1, 5],
#     [80, 3, 15],
#     [55, 2, 10]
# ])
#
# print(X[(X[:, 0] >= 50) & (X[:, 2] <= 12)])

# def normalize_features(X):
#     X_min = X.min(axis=0)
#     X_max = X.max(axis=0)
#     diff = X_max - X_min
#     diff[diff == 0] = 1
#     return (X - X_min) / diff
#
#
# print(normalize_features(np.array([[10, 2], [20, 2], [30, 2], [50, 2]])))
