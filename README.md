# Bali Guide Book

Aplikasi web sederhana berbasis Flask untuk mendokumentasikan tempat-tempat menarik. Aplikasi ini memungkinkan pengguna untuk melihat daftar tempat, memfilter berdasarkan kategori, melihat detail, dan menambahkan tempat baru beserta catatan redaksi dan peta Google Maps.

## Fitur

- **Daftar Tempat**: Menampilkan semua tempat yang tersimpan.
- **Filter Kategori**: Menyaring tempat berdasarkan kategori.
- **Detail Tempat**: Melihat detail informasi tempat.
- **Tambah Tempat**: Form untuk menambahkan nama, kategori, catatan redaksi, dan embed peta.
- **Map Integration**: Menyimpan embed iframe dari Google Maps.

## Teknologi

- **Backend**: Python (Flask)
- **Database**: SQLite (via Flask-SQLAlchemy)
- **Architecture**: Menggunakan pola Repository untuk akses data.

## Struktur Project

```
guide-book/
├── app.py             # Entry point aplikasi & routing
├── models.py          # Definisi database model (SQLAlchemy)
├── repositories.py    # Logika akses data (Repository Pattern)
├── instance/          # Folder database SQLite (bali_guide.db)
├── static/            # File statis (CSS, JS, upload)
└── templates/         # Template HTML (index, detail, tambah)
```

## Cara Instalasi dan Menjalankan

### Prasyarat
- Python 3.x terinstall di komputer Anda.

### Langkah-langkah

1. **Pastikan berada di folder project**

2. **Buat Virtual Environment** (Opsional tapi disarankan)
   ```bash
   python -m venv .venv
   ```
   
   Aktifkan virtual environment:
   - **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - **Mac/Linux**:
     ```bash
     source .venv/bin/activate
     ```

3. **Install Dependencies**
   ```bash
   pip install Flask Flask-SQLAlchemy
   ```
   *(Opsional: Jika Anda ingin menyimpan daftar dependensi, jalankan `pip freeze > requirements.txt`)*

4. **Jalankan Aplikasi**
   Database SQLite akan dibuat otomatis di folder `instance/` saat pertama kali aplikasi dijalankan.
   ```bash
   python app.py
   ```

5. **Akses di Browser**
   Buka `http://127.0.0.1:5000` di browser Anda.

## Penggunaan

- **Menambah Data**: 
  - Masuk ke menu Tambah (route `/tambah`).
  - Isi Nama dan Kategori.
  - **Catatan Redaksi**: Masukkan deskripsi atau ulasan tempat.
  - **Map HTML**: Pergi ke Google Maps -> Pilih Lokasi -> Klik Share -> Embed a map -> Salin HTML iframe tersebut dan paste ke kolom ini.

## Catatan Saya

Project ini menggunakan `sqlite:///bali_guide.db` sebagai database lokal. 
Setiap perubahan pada struktur tabel di `models.py` mungkin memerlukan penghapusan file DB lama atau penggunaan migrasi database (misal: Flask-Migrate) jika data ingin dipertahankan.
