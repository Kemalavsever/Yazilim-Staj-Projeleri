# Mantik Kapilari ile Yapay Sinir Agi Modeli

AND, OR ve XOR mantik kapilari icin sifirdan yapay sinir agi modelleri olusturuldu. Her kapi icin ayri bir model egitildi ve .h5 formatinda kaydedildi.

## Icerik

| Dosya | Aciklama |
|-------|----------|
| `and_or_xor_gate_kapı_model.py` | AND, OR ve XOR kapilari icin YSA modelleri |
| `import_gate_v2.py` | Kaydedilmis modelleri yukleyip test eden script |
| `and_model.h5` | Egitilmis AND kapi modeli |
| `or_model.h5` | Egitilmis OR kapi modeli |
| `xor_model.h5` | Egitilmis XOR kapi modeli |

## Model Detaylari

| Kapi | Girisler | Cikis | Zorluk |
|------|----------|-------|--------|
| AND | [0,0], [0,1], [1,0], [1,1] | 0, 0, 0, 1 | Kolay (lineer) |
| OR  | [0,0], [0,1], [1,0], [1,1] | 0, 1, 1, 1 | Kolay (lineer) |
| XOR | [0,0], [0,1], [1,0], [1,1] | 0, 1, 1, 0 | Zor (lineer degil) |

## Kullanim

```bash
# Modelleri egit
python and_or_xor_gate_kapı_model.py

# Modelleri test et
python import_gate_v2.py
```

## Gereksinimler

```
tensorflow / keras
numpy
```

## Teknolojiler

- Python 3
- TensorFlow / Keras
- Yapay Sinir Agi (YSA)
