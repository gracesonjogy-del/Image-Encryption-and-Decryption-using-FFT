import numpy as np
import cv2
import matplotlib.pyplot as plt
from google.colab import files
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
uploaded = files.upload()
filename = next(iter(uploaded))
img = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
if img is None:
    raise ValueError("Could not load image.")
def apply_fft(image):
    return np.fft.fftshift(np.fft.fft2(image))
def apply_ifft(fshift):
    return np.abs(np.fft.ifft2(np.fft.ifftshift(fshift)))
def encrypt_image(img):
    fshift = apply_fft(img)
    random_phase = np.exp(1j * 2 * np.pi * np.random.rand(*img.shape))
    encrypted = fshift * random_phase
    return encrypted, random_phase
def decrypt_image(encrypted, phase_key):
    fshift_recovered = encrypted / phase_key
    decrypted_img = apply_ifft(fshift_recovered)
    return decrypted_img
encrypted, phase_key = encrypt_image(img)
decrypted_img = decrypt_image(encrypted, phase_key)
decrypted_img_uint8 = np.clip(decrypted_img, 0, 255).astype(np.uint8)
psnr_value = psnr(img, decrypted_img_uint8)
ssim_value = ssim(img, decrypted_img_uint8)
print(f"✅ PSNR: {psnr_value:.2f} dB")
print(f"✅ SSIM: {ssim_value:.4f}")
plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1)
plt.title("Original Image")
plt.imshow(img, cmap='gray')
plt.axis("off")

plt.subplot(1, 3, 2)
plt.title("Encrypted (Magnitude)")
plt.imshow(np.log(1 + np.abs(encrypted)), cmap='gray')
plt.axis("off")

plt.subplot(1, 3, 3)
plt.title("Decrypted Image")
plt.imshow(decrypted_img_uint8, cmap='gray')
plt.axis("off")

plt.tight_layout()
plt.show()
