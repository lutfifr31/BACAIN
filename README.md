# 📘 BacaIn — Asisten AI Tanya Jawab & Ringkasan Materi PDF

**BacaIn** adalah aplikasi web berbasis Python yang membantu mahasiswa merangkum dokumen perkuliahan PDF yang panjang menjadi poin-poin penting sekaligus menyediakan fitur tanya jawab interaktif berbasis isi dokumen dengan rujukan nomor halaman.

## ✨ Fitur Utama
- **Ringkasan Otomatis Terstruktur:** Mengekstrak intisari materi per topik lengkap dengan referensi nomor halaman sumber.
- **Tanya Jawab Anti-Halusinasi:** Jawaban AI dikunci ketat agar hanya merujuk pada potongan teks relevan dari dokumen yang diunggah.
- **Pencarian Konteks Berbasis Kata Kunci:** Menggunakan pemrosesan string dan *keyword intersection scoring* untuk menemukan bagian halaman paling relevan sebelum dikirim ke model AI.
- **Export Catatan:** Hasil ringkasan dapat langsung diunduh dalam format Markdown.
- **Mode Hitam & Putih:** Antarmuka monokrom adaptif untuk kenyamanan membaca materi.

## 🗂️ Struktur Proyek
```text
BACAIN/
├── .env               # Menyimpan GEMINI_API_KEY
├── .gitignore         # Daftar file dan folder yang diabaikan Git
├── app.py             # Antarmuka web interaktif berbasis Streamlit
├── ai_engine.py       # Modul integrasi Gemini API untuk ringkasan & Q&A
├── pdf_processor.py   # Modul ekstraksi halaman, chunking teks, & pencarian konteks
├── requirements.txt   # Daftar pustaka Python yang dibutuhkan
└── README.md          # Dokumentasi proyek
```

## ⚙️ Alur Kerja Sistem
1. **Ekstraksi & Metadata (`pdf_processor.py`):** Membaca tiap halaman PDF menggunakan `pypdf` sambil menyimpan nomor halaman sebagai metadata.
2. **Text Chunking:** Memecah teks panjang menjadi potongan berukuran 1.000 karakter agar mudah diproses dan dicari relevansinya.
3. **Keyword Scoring:** Menghitung irisan kata kunci antara pertanyaan pengguna dan setiap potongan teks untuk mengambil 4 konteks teratas.
4. **Grounded Generation (`ai_engine.py`):** Mengirim konteks terpilih ke model `gemini-3.5-flash-lite` melalui SDK `google-genai` dengan instruksi ketat agar menyertakan halaman sumber.

## 🚀 Cara Menjalankan di Lokal
1. Clone repositori ini dan masuk ke folder proyek:
   ```bash
   git clone [https://github.com/lutfifr31/bacain-pdf.git](https://github.com/lutfifr31/bacain-pdf.git)
   cd bacain-pdf
   ```
2. Buat dan aktifkan *virtual environment*:
   ```bash
   python -m venv venv
   # Windows PowerShell atau CMD:
   venv\Scripts\activate
   # Windows Git Bash:
   source venv/Scripts/activate
   ```
3. Install semua pustaka yang diperlukan:
   ```bash
   pip install -r requirements.txt
   ```
4. Buat file `.env` di folder utama dan isi dengan API Key Gemini:
   ```env
   GEMINI_API_KEY=masukkan_api_key_kamu_di_sini
   ```
5. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```