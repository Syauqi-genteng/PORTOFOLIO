# Portofolio Web — Najmi Azalia Ubaedilah

Situs portofolio satu halaman, statis, tanpa server dan tanpa database. Semua yang dibutuhkan ada di folder ini.

## Isi folder

| File | Fungsi |
| --- | --- |
| `index.html` | Situs siap-deploy (hasil build). Buka langsung di browser. |
| `site.html` | Sumber halaman untuk pratinjau Artifact. Edit konten di sini. |
| `build.py` | Menghasilkan `index.html` dari `site.html`. |
| `assets/najmi.jpg` | Foto profil web, 1000×1500, dioptimalkan dari `najmi.jpeg` beresolusi tinggi. |
| `assets/CV_Najmi_Azalia_Ubaedilah.pdf` | CV dua halaman yang ditautkan dari tombol situs. |
| `assets/sertifikat/` | Pratinjau lima sertifikat terpilih (JPG, sudah dikompres). |
| `assets/cv_source.html` | Sumber CV untuk dicetak ulang menjadi PDF. |

## Melihat situs secara lokal

Klik dua kali `index.html`, atau jalankan:

```bat
start "" "index.html"
```

## Menerbitkan (gratis)

**Netlify Drop — paling cepat**

1. Buka <https://app.netlify.com/drop>.
2. Tarik seluruh folder `Portofolio Web` ke halaman itu.
3. Ganti nama situs menjadi, misalnya, `najmi-azalia`.
4. URL hasil, misalnya `https://najmi-azalia.netlify.app`, dapat langsung dipakai.

**GitHub Pages**

1. Buat repositori baru, unggah `index.html` dan folder `assets/`.
2. Buka **Settings → Pages**, pilih branch `main` dan folder root.
3. Tunggu 1–2 menit; URL akan muncul di halaman itu.

Setelah situs terbit:

- Tambahkan URL portofolio pada header CV dan bagian *Contact* LinkedIn.
- Ganti berkas `assets/CV_Najmi_Azalia_Ubaedilah.pdf` setiap CV diperbarui.
- Perbarui tulisan “Dokumen diperbarui …” di `site.html` bila perlu.

## Mengedit konten

Semua teks berada di `site.html`. Setelah mengedit, jalankan:

```bat
python build.py
```

Perintah itu menulis ulang `index.html` dari sumber. Jika Python tidak tersedia, salin perubahan yang sama ke `index.html` pada bagian yang bersangkutan.

## Membuat ulang PDF CV

CV dicetak dari `assets/cv_source.html`. Dari folder ini:

Cara paling aman: buka `assets/cv_source.html` di Chrome, tekan **Ctrl+P**, pilih **Save as PDF**, ukuran **A4**, margin **Default**, lalu simpan sebagai `assets/CV_Najmi_Azalia_Ubaedilah.pdf`.

Lewat terminal, jalankan dari folder ini (PowerShell):

```powershell
$src = (Resolve-Path "assets/cv_source.html").Path -replace '\\','/'
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="$PWD\assets\CV_Najmi_Azalia_Ubaedilah.pdf" "file:///$src"
```

Hasil cetak langsung masuk ke `assets/`, tempat yang ditunjuk tombol unduhan.

## Catatan privasi

- Halaman menampilkan email dan nomor telepon. Hapus baris `.phone` di `site.html` bila nomor tidak ingin dipublikasikan.
- Situs menampilkan **lima pratinjau sertifikat** yang paling relevan, bukan seluruh berkas. Tidak ada NIM, NIK, alamat, atau nomor telepon di pratinjau. NIP pejabat penerbit pada sertifikat BSN sudah ditutup.
- Sertifikat TOEFA dan piagam Juara 1 sengaja hanya berupa teks: TOEFA memuat NIM dan foto, piagam Juara 1 memuat nama anggota tim lain.
- Jika ingin menarik pratinjau, hapus blok `.doc-preview` di `site.html` dan folder `assets/sertifikat/`.
- Jangan unggah berkas KTP, NPWP, atau transkrip ke folder ini.

## Yang tidak perlu diubah

`index.html` dan `site.html` memakai CSS yang sama. `site.html` tidak memiliki `<!doctype>` karena dipakai untuk pratinjau Artifact; `index.html` adalah versi lengkap untuk hosting. Jangan menukar keduanya.
