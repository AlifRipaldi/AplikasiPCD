import cv2
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Mengambil fungsi dari file proses_citra.py
import proses_citra

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue") 

class AppPCD(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Aplikasi Pengolahan Citra Digital - Kelompok PCD")
        self.geometry("1200integrityx750")
        self.img_original = None      
        self.img_processed = None     
        self.buat_layout()

    def buat_layout(self):
        self.grid_columnconfigure(0, weight=1) 
        self.grid_columnconfigure(1, weight=3) 
        self.grid_rowconfigure(0, weight=1)

        # Panel Kontrol (Kiri)
        panel_kontrol = ctk.CTkScrollableFrame(self, width=300, label_text="MENU OPERASI PCD")
        panel_kontrol.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Fitur Wajib
        ctk.CTkLabel(panel_kontrol, text="1. Input Gambar", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10,5))
        ctk.CTkButton(panel_kontrol, text="Buka Gambar", command=self.input_gambar).pack(fill="x", pady=2)
        
        ctk.CTkLabel(panel_kontrol, text="2. Fitur Wajib (Proses)", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(15,5))
        ctk.CTkButton(panel_kontrol, text="Ubah Grayscale", command=self.aksi_grayscale).pack(fill="x", pady=2)
        ctk.CTkButton(panel_kontrol, text="Ubah Citra Biner", command=self.aksi_biner).pack(fill="x", pady=2)
        
        ctk.CTkLabel(panel_kontrol, text="3. Aritmatika & Logika", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(15,5))
        ctk.CTkButton(panel_kontrol, text="Terangkan (+50)", command=lambda: self.aksi_aritmatika(50)).pack(fill="x", pady=2)
        ctk.CTkButton(panel_kontrol, text="Gelapkan (-50)", command=lambda: self.aksi_aritmatika(-50)).pack(fill="x", pady=2)
        ctk.CTkButton(panel_kontrol, text="Operasi Logika NOT", command=self.aksi_logika_not).pack(fill="x", pady=2)

        # Fitur Opsional
        ctk.CTkLabel(panel_kontrol, text="4. Fitur Opsional", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(15,5))
        ctk.CTkButton(panel_kontrol, text="Tampilkan Histogram (+10 Poin)", fg_color="green", hover_color="darkgreen", command=self.aksi_histogram).pack(fill="x", pady=2)
        ctk.CTkButton(panel_kontrol, text="Konvolusi: Edge Tepi (+20 Poin)", fg_color="green", hover_color="darkgreen", command=self.aksi_konvolusi).pack(fill="x", pady=2)
        
        ctk.CTkLabel(panel_kontrol, text="Morfologi (+30 Poin):", font=ctk.CTkFont(size=12)).pack(anchor="w", pady=(5,0))
        self.pilihan_se = ctk.CTkComboBox(panel_kontrol, values=["SE Kotak (3x3)", "SE Silang (3x3)"])
        self.pilihan_se.pack(fill="x", pady=2)
        
        frame_morfologi = ctk.CTkFrame(panel_kontrol, fg_color="transparent")
        frame_morfologi.pack(fill="x", pady=2)
        ctk.CTkButton(frame_morfologi, text="Dilasi", width=120, fg_color="green", hover_color="darkgreen", command=lambda: self.aksi_morfologi("dilasi")).pack(side="left", padx=(0,5))
        ctk.CTkButton(frame_morfologi, text="Erosi", width=120, fg_color="green", hover_color="darkgreen", command=lambda: self.aksi_morfologi("erosi")).pack(side="right")

        # Panel Visual (Kanan)
        panel_visual = ctk.CTkFrame(self)
        panel_visual.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        panel_visual.grid_rowconfigure(0, weight=1)
        panel_visual.grid_rowconfigure(1, weight=1) 
        panel_visual.grid_columnconfigure(0, weight=1)
        panel_visual.grid_columnconfigure(1, weight=1)

        self.frame_ori = ctk.CTkFrame(panel_visual)
        self.frame_ori.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        self.lbl_ori = ctk.CTkLabel(self.frame_ori, text="Gambar Asli")
        self.lbl_ori.pack(expand=True, fill="both")

        self.frame_hasil = ctk.CTkFrame(panel_visual)
        self.frame_hasil.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")
        self.lbl_hasil = ctk.CTkLabel(self.frame_hasil, text="Gambar Hasil Proses")
        self.lbl_hasil.pack(expand=True, fill="both")
        
        self.frame_histo = ctk.CTkFrame(panel_visual)
        self.frame_histo.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")
        self.lbl_histo = ctk.CTkLabel(self.frame_histo, text="Area Histogram")
        self.lbl_histo.pack(expand=True)

    def input_gambar(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")])
        if path:
            self.img_original = cv2.imread(path)
            self.img_processed = self.img_original.copy()
            self.tampilkan_citra(self.img_original, self.lbl_ori)
            self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def tampilkan_citra(self, matriks_cv, label_target):
        if matriks_cv is None: return
        if len(matriks_cv.shape) == 3:
            img_rgb = cv2.cvtColor(matriks_cv, cv2.COLOR_BGR2RGB)
        else:
            img_rgb = cv2.cvtColor(matriks_cv, cv2.COLOR_GRAY2RGB)
        img_pil = Image.fromarray(img_rgb)
        img_pil.thumbnail((400, 300))
        img_tk = ImageTk.PhotoImage(image=img_pil)
        label_target.configure(image=img_tk, text="")
        label_target.image = img_tk

    # Menghubungkan tombol UI ke fungsi di proses_citra.py
    def aksi_grayscale(self):
        if self.img_original is None: return
        self.img_processed = proses_citra.ke_grayscale(self.img_original)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_biner(self):
        if self.img_original is None: return
        self.img_processed = proses_citra.ke_biner(self.img_original)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_aritmatika(self, nilai):
        if self.img_original is None: return
        self.img_processed = proses_citra.aritmatika_kecerahan(self.img_original, nilai)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_logika_not(self):
        if self.img_original is None: return
        self.img_processed = proses_citra.logika_not(self.img_original)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_konvolusi(self):
        if self.img_original is None: return
        self.img_processed = proses_citra.konvolusi_tepi(self.img_original)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_morfologi(self, jenis):
        if self.img_original is None: return
        se = self.pilihan_se.get()
        self.img_processed = proses_citra.morfologi_proses(self.img_original, jenis, se)
        self.tampilkan_citra(self.img_processed, self.lbl_hasil)

    def aksi_histogram(self):
        if self.img_processed is None: return
        for widget in self.frame_histo.winfo_children(): widget.destroy()
        fig, ax = plt.subplots(figsize=(6, 2), dpi=100)
        
        if len(self.img_processed.shape) == 2:
            hist = cv2.calcHist([self.img_processed], [0], None, [256], [0, 256])
            ax.plot(hist, color='black')
        else:
            for i, col in enumerate(('b', 'g', 'r')):
                hist = cv2.calcHist([self.img_processed], [i], None, [256], [0, 256])
                ax.plot(hist, color=col)
                
        ax.set_xlim([0, 256])
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.frame_histo)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill="both")
        plt.close(fig)

if __name__ == "__main__":
    app = AppPCD()
    app.mainloop()