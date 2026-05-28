import cv2
import numpy as np

def ke_grayscale(gambar):
    """Mengubah Gambar ke Grayscale"""
    return cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

def ke_biner(gambar):
    """Mengubah Gambar ke Citra Biner (Hitam Putih Murni)"""
    gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)
    _, hasil = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    return hasil

def aritmatika_kecerahan(gambar, nilai):
    """Operasi Penjumlahan/Pengurangan Citra untuk Kecerahan"""
    matriks_operasi = np.ones(gambar.shape, dtype="uint8") * abs(nilai)
    if nilai > 0:
        return cv2.add(gambar, matriks_operasi)
    else:
        return cv2.subtract(gambar, matriks_operasi)

def logika_not(gambar):
    """Operasi Logika Bitwise NOT (Invert Warna)"""
    return cv2.bitwise_not(gambar)

def konvolusi_tepi(gambar):
    """Filter Spasial: Deteksi Tepi Canny"""
    return cv2.Canny(gambar, 100, 200)

def morfologi_proses(gambar, jenis, tipe_se):
    """Operasi Morfologi dengan 2 Pilihan Struktur Elemen (SE)"""
    gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)
    _, biner = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    
    # Pilih Struktur Elemen (Materi Minggu 9 & 10)
    if tipe_se == "SE Kotak (3x3)":
        se = np.ones((3, 3), np.uint8)
    else:
        se = np.array([[0, 1, 0],
                       [1, 1, 1],
                       [0, 1, 0]], dtype=np.uint8)

    if jenis == "dilasi":
        return cv2.dilate(biner, se, iterations=1)
    elif jenis == "erosi":
        return cv2.erode(biner, se, iterations=1)
    return biner