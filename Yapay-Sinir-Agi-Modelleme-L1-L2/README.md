# Yapay Sinir Agi Modelleme - L1 ve L2 Katmanli

L1 ve L2 katmanlarini iceren cok katmanli yapay sinir agi modelinin sifirdan (NumPy ile) implementasyonu. Herhangi bir derin ogrenme kutuphanesi kullanilmadan el ile kodlanmistir.

## Icerik

| Dosya | Aciklama |
|-------|----------|
| `nöral_modelleme.py` | YSA mimarisinin NumPy ile sifirdan implementasyonu |
| `hardcode_model.py` | Sabit agirliklarla test amacli model |
| `model_weights.npz` | Egitilmis model agirliklari |

## Ozellikler

- **Ileri besleme (Forward pass):** Katman katman aktivasyon hesabi
- **Geri yayilim (Backpropagation):** Manuel turev hesabi ve agirlik guncelleme
- **L1 & L2 Regularizasyon:** Asiri uydurmayi (overfitting) onleme teknikleri
- **Agirlik kaydetme/yukleme:** NumPy .npz formatinda model persistansı

## Kullanim

```bash
# Modeli egit
python nöral_modelleme.py

# Sabit agirliklarla test et
python hardcode_model.py
```

## Gereksinimler

```
numpy
```

## Teknolojiler

- Python 3
- NumPy (kutuphanesiz YSA implementasyonu)
- L1 / L2 Regularizasyon
