import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

X = np.array([
    [150, 7],
    [170, 6],
    [180, 5],
    [130, 9],
    [140, 8],
    [120, 9]
])

y = np.array([
    "Táo",
    "Táo",
    "Táo",
    "Cam",
    "Cam",
    "Cam"
])
P = np.array([[155, 7]])

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X, y)

prediction = knn.predict(P)
print("Kết quả (chưa chuẩn hóa):", prediction[0])
distances, indices = knn.kneighbors(P)

print("\n3 láng giềng gần nhất:")
for i in range(len(indices[0])):
    idx = indices[0][i]
    print(f"Điểm {X[idx]} - {y[idx]} - Khoảng cách = {distances[0][i]:.2f}")

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
P_scaled = scaler.transform(P)

knn_scaled = KNeighborsClassifier(n_neighbors=3)
knn_scaled.fit(X_scaled, y)

prediction_scaled = knn_scaled.predict(P_scaled)

print("\nKết quả (sau chuẩn hóa):", prediction_scaled[0])

distances, indices = knn_scaled.kneighbors(P_scaled)

print("\n3 láng giềng gần nhất sau chuẩn hóa:")
for i in range(len(indices[0])):
    idx = indices[0][i]
    print(f"Điểm {X[idx]} - {y[idx]} - Khoảng cách = {distances[0][i]:.2f}")
print("\nSo sánh các giá trị k")

for k in [1, 3, 5]:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_scaled, y)
    pred = model.predict(P_scaled)

    print(f"k = {k} --> {pred[0]}")