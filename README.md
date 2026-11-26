# Image Encryption and Decryption using FFT

This project implements a secure image encryption and decryption system using **Fast Fourier Transform (FFT)**. By shifting the image from the spatial domain to the frequency domain, we can manipulate the phase components to protect visual data.

---

##  Team Members
* **Graceson Chankacherry Jogy** (23CC1020)
* **Nachiket Shridhar Gowda** (23CC1024)
* **Vyoma Gautam Gedia** (23CC1009)

**Supervisor:** Dr. Sumithra T V  
**Institution:** Ramrao Adik Institute of Technology (RAIT)

---

##  Methodology
The process involves four main stages:

1. **Forward Transform:** The input image is converted to the frequency domain using FFT.
2. **Phase Masking:** A random phase key is generated and multiplied with the frequency shift.
3. **Encryption:** The inverse FFT is applied to the modified spectrum to produce a noise-like encrypted image.
4. **Decryption:** The exact phase key is used to recover the original spectrum, followed by an Inverse FFT to restore the image.



---

##  Performance Metrics
The system was tested across multiple datasets, yielding high-quality results:

* **PSNR (Peak Signal-to-Noise Ratio):** Values ranging from **50.50 dB to 55.77 dB**.
* **SSIM (Structural Similarity Index):** Values between **0.9956 and 0.9994**, indicating near-perfect reconstruction.

---

##  Tech Stack
* **Language:** Python
* **Environment:** Google Colab
* **Libraries:** NumPy, OpenCV, Matplotlib, Scikit-Image

---

##  How to Run
1. Upload your image to the environment.
2. The script will perform the FFT shift and apply the random phase mask.
3. Use the generated `phase_key` to decrypt the image back to its original form.
