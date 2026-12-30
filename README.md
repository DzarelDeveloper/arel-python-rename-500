# Arel • Ganti nama 500 foto dengan Python

Ibu punya 500 foto. Arel cukup menulis satu aturan untuk mengubah `DSC_0002.jpg` menjadi `Foto_Keluarga_0001.jpg` dan melanjutkan penomoran sampai `0500`.

**[Unduh demo lengkap dengan 500 foto contoh](https://github.com/DzarelDeveloper/arel-python-rename-500/raw/refs/heads/main/arel-python-rename-500.zip)**

## Coba tanpa instal paket tambahan

Ekstrak ZIP dari tautan di atas dan buka folder yang berisi `rename_photos.py` di terminal. Gunakan Python 3.10+ pada penyimpanan lokal yang mendukung hard link seperti NTFS atau ext4. Di Windows gunakan `py` jika perlu, di macOS atau Linux gunakan `python3`.

**1. Periksa rencana perubahan**

```bash
python rename_photos.py
```

Pastikan ada 500 foto, 0 konflik dan 0 perubahan.

**2. Jalankan pada salinan kerja**

```bash
python rename_photos.py --apply
```

Cek hasil di `photos_working` dan daftar nama lama serta baru di `rename_manifest.json`. Foto di `photos_original` tetap utuh.

Program khusus 500 foto contoh. Ekstrak ulang ke folder baru untuk mengulang demo. Hindari mengubah folder selama proses berlangsung karena jika terputus sebagian nama bisa sudah berubah.

## Jika memakai git clone atau Code → Download ZIP

Ekstrak juga `arel-python-rename-500.zip` yang ada di dalam repo ke folder baru dan ikuti langkah di atas. Atau buat sendiri data contoh di root repo yang masih bersih dan jalankan tes otomatis.

```bash
python -m pip install Pillow
python generate_dummy_files.py
python test_demo.py
```

Tes menjalankan perubahan, membandingkan hash isi foto, dan memeriksa penolakan eksekusi berulang.

## Lisensi

[MIT](LICENSE)
