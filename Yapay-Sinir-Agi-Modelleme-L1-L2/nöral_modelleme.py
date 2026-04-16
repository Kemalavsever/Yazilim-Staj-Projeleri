import numpy as np, tensorflow as tf

# --- veriler ---
X = np.array([[1,3,10,3],
              [2,4,7,5],
              [3,7,2,2],
              [4,8,4,1]], float)
Y = np.array([[10,24],
              [22,672],
              [23,560],
              [11,30]], float)

# --- model ---
model = tf.keras.Sequential([    #katmanları sırayla tanımlar
    tf.keras.Input(shape=(4,)),             # 4 giriş
    tf.keras.layers.Dense(4, activation='relu'),  # L1: 4 nöron olduğu için
    tf.keras.layers.Dense(2)                # L2: 2 nöron (çıktı) için
])

# --- eğitim ---
model.compile(optimizer='adam', loss='mse')
model.fit(X, Y, epochs=2000, verbose=0)

# --- test ---
print("Tahminler:\n", np.round(model.predict(X, verbose=0), 2))

for i, layer in enumerate(model.layers):
    weights, biases = layer.get_weights()
    print(f"\nKatman {i+1} - Dense Layer")
    print("Ağırlıklar (W):")
    print(np.round(weights, 3))
    print("Bias (b):")
    print(np.round(biases, 3))