# Kamus Kolokasi Istilah Tanaman Pangan 📚

Aplikasi Progressive Web App (PWA) untuk kamus kolokasi bahasa Inggris pertanian.

## Fitur ✨

- ✅ **222+ kolokasi** bahasa Inggris untuk pertanian
- ✅ **10 kategori**: Hama & Penyakit, Tanah, Pemupukan, dll.
- ✅ **Pencarian** real-time
- ✅ **Contoh kalimat** dalam bahasa Inggris dan Indonesia
- ✅ **Bisa dipasang di HP** seperti aplikasi native
- ✅ **Offline support** (bisa digunakan tanpa internet)

## Cara Deploy 🚀

### Opsi 1: GitHub Pages (Gratis)

1. Buat repository baru di GitHub bernama `kamus-kolokasi-pertanian`
2. Upload semua file dari folder ini
3. Buka Settings → Pages
4. Pilih source: `main` branch
5. Akan tersedia di: `https://username.github.io/kamus-kolokasi-pertanian/`

### Opsi 2: Netlify (Gratis)

1. Buka https://app.netlify.com/drop
2. Drag & drop folder `kamus-kolokasi` ke Netlify
3. Dapatkan URL permanen

### Opsi 3: Vercel (Gratis)

1. Buka https://vercel.com
2. Import repository GitHub
3. Deploy otomatis

## Cara Pasang di HP 📱

### Android:
1. Buka aplikasi di Chrome
2. Klik menu (3 titik) di pojok kanan atas
3. Pilih "Pasang aplikasi" atau "Add to Home Screen"
4. Aplikasi akan muncul di layar utama

### iPhone:
1. Buka aplikasi di Safari
2. Klik tombol Share (kotak dengan panah ke atas)
3. Pilih "Add to Home Screen"
4. Aplikasi akan muncul di layar utama

## Struktur File 📁

```
kamus-kolokasi/
├── index.html          # Halaman utama aplikasi
├── manifest.json       # PWA manifest
├── sw.js              # Service Worker untuk offline
├── icon-192.png       # Ikon aplikasi (192x192)
├── icon-512.png       # Ikon aplikasi (512x512)
└── README.md          # File ini
```

## Sumber Data 📊

Data kolokasi diambil dari Google Sheet:
https://docs.google.com/spreadsheets/d/1_48I42U6sSG7hbjvYAiDgb4nYyAX9rYmY3EOBXa_sXI/edit

## Teknologi 🛠️

- HTML5
- CSS3 (Gradient, Flexbox, Grid)
- JavaScript (ES6+)
- Progressive Web App (PWA)
- Google Sheets API (CSV endpoint)

## Lisensi 📄

MIT License

---

Dibuat oleh Tika untuk Miss Resa 🌸
