# Radar Verilerini Siniflandirma

Derin ogrenme (CNN) kullanarak radar sinyallerini siniflandiran bir proje. Modified ReLU aktivasyon fonksiyonu entegre edilerek model performansi iyilestirilmistir.

## Icerik

| Dosya | Aciklama |
|-------|----------|
| `5katmanlı_cnn_sınıflandırma.ipynb` | 5 katmanli temel CNN modeli |
| `5katmanlı_cnn_e_modified_relu_fonksiyonun_entegre_edilmesi.ipynb` | Modified ReLU entegre edilmis gelistirilmis CNN |
| `model_import.ipynb` | Egitilmis modeli yukleyip test etme |
| `modified_relu.py` | Ozel Modified ReLU aktivasyon fonksiyonu |
| `radar_classifier.h5` | Egitilmis model agirliklari |

## Model Mimarisi

- **Giris:** Radar sinyal verisi
- **Katman sayisi:** 5 konvolusyon katmani
- **Aktivasyon:** Modified ReLU (standart ReLU'ya gore iyilestirilmis)
- **Cikis:** Siniflandirma (softmax)

## Kullanim

```bash
# Jupyter Notebook ile ac
jupyter notebook 5katmanlı_cnn_sınıflandırma.ipynb
```

## Gereksinimler

```
tensorflow / keras
numpy
matplotlib
jupyter
```

## Teknolojiler

- Python 3
- TensorFlow / Keras
- Jupyter Notebook
- CNN (Convolutional Neural Network)
