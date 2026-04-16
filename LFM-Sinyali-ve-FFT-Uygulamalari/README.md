# LFM Sinyali ve FFT Uygulamalari

LFM (Linear Frequency Modulated - Chirp) sinyal uretimi, yankı (echo) simulasyonu ve FFT analizi iceren Python projesi.

## Icerik

| Dosya | Aciklama |
|-------|----------|
| `lfm_sinyali_chirp_echo_fft_projesi.py` | LFM sinyal olusturma, echo simulasyonu ve FFT analizi |

## Neler Yapildi

- **LFM/Chirp Sinyal Uretimi:** Frekansın zamanla lineer arttiği darbe sinyali olusturuldu
- **Echo Simulasyonu:** Hedeften yansıyan gecikme ve zayiflama iceren echo sinyali modellendi
- **FFT Analizi:** Hizli Fourier Donusumu ile frekans domeninde analiz yapildi
- **Gorsellestime:** Zaman ve frekans domeninde sinyal grafikleri cizildi

## Kullanim

```bash
python lfm_sinyali_chirp_echo_fft_projesi.py
```

## Gereksinimler

```
numpy
matplotlib
scipy
```

## Teknolojiler

- Python 3
- NumPy
- Matplotlib
- Radar sinyal isleme (LFM, Chirp, FFT)
