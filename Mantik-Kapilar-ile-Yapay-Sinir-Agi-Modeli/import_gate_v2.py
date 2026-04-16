from tensorflow.keras.models import load_model
import numpy as np
from itertools import product

# 16 kombinasyon üret (0/1)
X = np.array(list(product([0,1], repeat=4)))

# modelleri yükle
model_and = load_model("and_model.h5")
model_or  = load_model("or_model.h5")
model_xor = load_model("xor_model.h5")

# tahminleri al, 0/1'e yuvarla
y_and = (model_and.predict(X) > 0.5).astype(int).ravel()
y_or  = (model_or.predict(X)  > 0.5).astype(int).ravel()
y_xor = (model_xor.predict(X) > 0.5).astype(int).ravel()

# başlık
print(" x1  x2  x3  x4 | AND OR XOR")
print("-----------------------------")

# satır satır tabloyu bas
for i in range(len(X)):
    x1, x2, x3, x4 = X[i]
    print(f" {x1:2}  {x2:2}  {x3:2}  {x4:2} |  {y_and[i]}   {y_or[i]}   {y_xor[i]}")


# örnek girişler (istersen burayı değiştir)
test_inputs = np.array([
    [1, 1, 1, 1],
    [0, 1, 0, 1],
    [1, 0, 0, 0]
])

pred_and = (model_and.predict(test_inputs) > 0.5).astype(int).ravel()
pred_or  = (model_or.predict(test_inputs)  > 0.5).astype(int).ravel()
pred_xor = (model_xor.predict(test_inputs) > 0.5).astype(int).ravel()

for i, x in enumerate(test_inputs):
    print(f"Girdi: {x} -> AND={pred_and[i]}, OR={pred_or[i]}, XOR={pred_xor[i]}")
