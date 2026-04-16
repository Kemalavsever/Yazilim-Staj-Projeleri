import numpy as np

# --- giriş (tek örnek seçelim: x1) ---
x1 = np.array([1, 3, 10, 3])

# --- 1. katman nöron ağırlıkları ve biasları ---
# nöron1
w11, w12, w13, w14 = 0.2, 0.5, -0.3, 0.1
z1 = w11*x1[0] + w12*x1[1] + w13*x1[2] + w14*x1[3] 
a1 = max(0, z1)

# nöron2
w21, w22, w23, w24 = 0.4, -0.2, 0.1, 0.3
z2 = w21*x1[0] + w22*x1[1] + w23*x1[2] + w24*x1[3]
a2 = max(0, z2)

# nöron3
w31, w32, w33, w34 = 0.1, 0.2, 0.3, -0.4
z3 = w31*x1[0] + w32*x1[1] + w33*x1[2] + w34*x1[3] 
a3 = max(0, z3)

# nöron4
w41, w42, w43, w44 = -0.5, 0.1, 0.2, 0.2
z4 = w41*x1[0] + w42*x1[1] + w43*x1[2] + w44*x1[3] 
a4 = max(0, z4)

print("L1 çıkışları:", a1, a2, a3, a4)

# --- 2. katman nöron ağırlıkları ve biasları ---
# çıkış nöron1 (y1)
v11, v12, v13, v14 = 0.3, -0.2, 0.5, 0.1
y1_hat = v11*a1 + v12*a2 + v13*a3 + v14*a4 

# çıkış nöron2 (y2)
v21, v22, v23, v24 = -0.4, 0.6, 0.2, -0.3
y2_hat = v21*a1 + v22*a2 + v23*a3 + v24*a4 

print("Tahmin (ŷ):", y1_hat, y2_hat)

# --- Modeli kaydet ---
weights = {
    "L1": np.array([[w11, w12, w13, w14],
                    [w21, w22, w23, w24],
                    [w31, w32, w33, w34],
                    [w41, w42, w43, w44]]),
    "L2": np.array([[v11, v12, v13, v14],
                    [v21, v22, v23, v24]])
}

np.savez("model_weights.npz", **weights)
print("Model kaydedildi: model_weights.npz")

# --- Kaydedilen modeli yükleme örneği ---
loaded = np.load("model_weights.npz")
print("Yüklenen L1:", loaded["L1"])
print("Yüklenen L2:", loaded["L2"])
