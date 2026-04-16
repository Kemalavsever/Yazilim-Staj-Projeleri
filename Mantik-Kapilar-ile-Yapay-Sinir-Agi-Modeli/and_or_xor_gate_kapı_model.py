import numpy as np, tensorflow as tf
from itertools import product

# --- girişleri üret (0/1 kombinasyonları) ---
X = np.array(list(product([0,1],[0,1],[0,1],[0,1])))

# AND çıkışları
Y_and = np.all(X==1, axis=1).astype(int)

# OR çıkışları
Y_or = np.any(X==1, axis=1).astype(int)

# XOR çıkışları (mod 2 toplam)
Y_xor = np.sum(X, axis=1) % 2

# --- basit model kurucu ---
def make_model():
    m = tf.keras.Sequential([
        tf.keras.Input(shape=(4,)),
        tf.keras.layers.Dense(8, activation='relu'),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])
    m.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return m

# AND modeli
model_and = make_model()
model_and.fit(X, Y_and, epochs=500, verbose=0)
print("AND test:", (model_and.predict(X)>0.5).astype(int).ravel())

# OR modeli
model_or = make_model()
model_or.fit(X, Y_or, epochs=500, verbose=0)
print("OR test:", (model_or.predict(X)>0.5).astype(int).ravel())

# XOR modeli (daha zor, gizli katman şart)
model_xor = make_model()
model_xor.fit(X, Y_xor, epochs=1000, verbose=0)
print("XOR test:", (model_xor.predict(X)>0.5).astype(int).ravel())
#modellerin kaydedilmesi
model_and.save("and_model.h5")
model_or.save("or_model.h5")
model_xor.save("xor_model.h5")
