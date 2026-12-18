---
title: "Reel Skill Setup Guide"
document_type: "AI-agent setup runbook"
source_document: "Setup Guide.pdf"
source_pages: 20
language: "en source / Indonesian operational notes"
version: "1.0"
---

# Reel Skill Setup Guide

Panduan setup berbasis `Setup Guide.pdf` (20 halaman), ditata ulang menjadi Markdown agar mudah dibaca dan dijalankan oleh AI agent.

> **Tujuan:** memandu pengguna menyiapkan Reel Skill di Claude, mulai dari memilih versi, menyiapkan file, konfigurasi Claude, sampai membuat reel/carousel pertama, memublikasikan konten, memperbarui data kerja, dan menangani masalah umum.
>
> **Batas sumber:** panduan asal dibuat untuk Claude AI dan antarmuka Claude/Obsidian. Panduan ini bukan spesifikasi instalasi universal untuk OpenCode, Hermes, atau agent runtime lain. Jika platform yang digunakan bukan Claude, agent harus menjelaskan bagian yang tidak berlaku dan tidak mengarang padanan fitur.

## 1. Instruksi utama untuk AI agent

Saat menerima permintaan `setup my kit`, `set up my page`, atau permintaan setup Reel Skill:

1. Baca dokumen ini sampai selesai sebelum memulai.
2. Identifikasi platform, sistem operasi, dan versi workflow yang dipilih pengguna: **Chat Version** atau **Full Version**.
3. Jangan mencampur langkah dari kedua versi. Ikuti hanya jalur yang dipilih, kecuali pengguna meminta migrasi.
4. Periksa file dan folder yang benar-benar tersedia. Jangan menganggap arsip sudah diekstrak atau file sudah terunggah.
5. Jelaskan tindakan yang memerlukan interaksi pengguna. Jangan meminta kata sandi, kode email, API key, atau credential rahasia di chat.
6. Untuk instalasi aplikasi atau tool, periksa apakah tool sudah tersedia terlebih dahulu. Instal hanya yang belum ada.
7. Jangan menyatakan setup selesai sebelum memeriksa checklist pada bagian **14. Kriteria setup selesai**.
8. Jika nama tombol atau tata letak UI berbeda, cari padanan terdekat dan jelaskan perbedaannya. Jangan mengasumsikan menu masih persis sama seperti screenshot PDF.
9. Informasi harga, paket, limit penggunaan, nama menu, dan persyaratan aplikasi dapat berubah. Verifikasi melalui halaman resmi Claude saat diperlukan.
10. Pertahankan atribusi sumber kepada `@barakahraaz` saat merujuk pack asli. Untuk instalasi Studio Animasi milik pengguna, default brand konten adalah `@hazana.corp` kecuali pengguna memberikan brand lain. Atribusi sumber tidak boleh diganti dengan handle brand pengguna.

## 2. Ringkasan sistem

Reel Skill adalah seperangkat instruksi dan tooling untuk membuat motion-graphics reels tanpa kamera atau proses editing manual. Pengguna memberikan topik atau brief dalam bahasa biasa; skill mengarahkan AI untuk memeriksa fakta, menyusun cerita, memilih gaya, membuat storyboard, merender video, dan memeriksa hasil.

Output utama:

- Video MP4 vertikal dengan audio, untuk Instagram Reels, TikTok, dan YouTube Shorts.
- Cover image untuk reel pada Full Version.
- Carousel sebagai kumpulan file PNG dan caption.
- Caption dan hashtag.
- File memori/pengetahuan brand dan produksi yang diperbarui setelah pekerjaan selesai.

### 2.1 Prasyarat

| Kebutuhan | Keterangan |
|---|---|
| Internet | Claude bekerja online; koneksi internet normal memadai. |
| Akun Claude | Akun diperlukan untuk kedua versi. |
| Komputer | Direkomendasikan untuk setup. Chat Version juga dapat digunakan melalui browser/telepon, tetapi lebih mudah di komputer. Full Version memerlukan komputer Mac atau Windows. |
| Waktu setup | Perkiraan sumber: sekitar 20 menit untuk Chat Version dan 30 menit untuk Full Version; durasi aktual bergantung kondisi perangkat dan instalasi. |
| Kemampuan coding/editing | Tidak diperlukan untuk alur pengguna pada panduan asal. |
| Kamera/mikrofon | Tidak diperlukan untuk format faceless motion graphics. |

### 2.2 Perbandingan versi

| Aspek | Chat Version | Full Version |
|---|---|---|
| Platform | Claude di browser; dapat juga digunakan melalui aplikasi ponsel setelah setup | Claude Desktop App, tab Code |
| Paket Claude | Panduan sumber menyebut Free dapat digunakan | Panduan sumber menyebut Pro atau lebih tinggi diperlukan; verifikasi paket terbaru |
| Setup lokal | Tidak perlu instal tool produksi pada komputer | Memerlukan folder kerja lokal dan tool pendukung |
| Kemampuan | Ide, reel, caption, dan carousel melalui chat | Workflow lengkap, folder pengetahuan lokal, dashboard Obsidian, dan helper commands |
| Memori | Empat file utama disimpan sebagai Project Knowledge | File, board, ide, reel, dan data tersimpan dalam folder `My Reels` |
| File utama | `reel-skill-chat.zip` dan `chat-project-instructions.md` | Folder `My Reels` dari paket Full Version |
| Pengguna yang cocok | Mulai cepat dan setup sederhana | Produksi rutin dan pengelolaan aset/riwayat secara lokal |

**Rekomendasi sumber:** jika belum yakin, mulai dari Chat Version. Full Version dapat disiapkan kemudian. Ketika pindah versi, masukkan kembali konteks brand/page agar versi baru memiliki informasi yang diperlukan.

## 3. Paket download dan struktur file

### 3.1 Sumber download

Panduan PDF menyebut halaman download berikut:

- <https://barakahraaz.pages.dev>
- Halaman tersebut menyediakan tombol download untuk masing-masing versi.

Buka halaman pada komputer. Jika tautan dibuka dari ponsel, kirim tautan ke diri sendiri melalui email atau WhatsApp, lalu buka di komputer.

### 3.2 File yang disebutkan dalam panduan

| Nama file | Fungsi | Tindakan |
|---|---|---|
| `reel-skill-chat.zip` | Skill yang diunggah ke Claude untuk Chat Version | Upload ZIP apa adanya; jangan diekstrak sebelum upload. |
| `skill-chat-version.zip` | Paket setup Chat Version | Ekstrak untuk mendapatkan file instruksi dan panduan; jangan upload ZIP paket ini ke Claude. |
| `chat-project-instructions.md` | Instruksi untuk Claude Project | Salin seluruh isinya ke Project Instructions. |
| `skill-full-version.zip` | Paket Full Version | Ekstrak; gunakan folder `My Reels`. Jangan upload seluruh paket ke Claude. |
| `Setup Guide.pdf` | Panduan pengguna asli | Referensi prosedur. |
| `skill-samples.zip` | Contoh reel dan carousel | Opsional. Ekstrak untuk melihat contoh. |

### 3.3 Ekstraksi ZIP

**macOS**

1. Buka Finder.
2. Buka folder `Downloads`.
3. Klik dua kali file ZIP.
4. macOS biasanya membuat folder dengan nama yang sama.

**Windows**

1. Buka File Explorer.
2. Buka folder `Downloads`.
3. Klik kanan file ZIP.
4. Pilih **Extract All...** lalu **Extract**.

### 3.4 Perhatian khusus untuk Chat Version

`reel-skill-chat.zip` harus tetap berupa ZIP saat diunggah ke Claude.

- Jangan upload folder hasil ekstraksi sebagai pengganti ZIP.
- Jika ZIP terlanjur diekstrak, kompres kembali folder `reel-skill-chat` menjadi ZIP.
- macOS: klik kanan folder lalu pilih **Compress "reel-skill-chat"**.
- Windows: klik kanan folder lalu pilih **Send to > Compressed (zipped) folder**.

### 3.5 Isi paket menurut panduan

**Chat Version - folder `skill-chat-version`**

- `reel-skill-chat.zip` - upload file ini ke Claude.
- `chat-project-instructions.md` - salin ke Project Instructions.
- `Setup Guide.pdf` - dokumentasi.

**Full Version - folder `skill-full-version`**

- `My Reels/` - pindahkan ke `Documents`; jangan upload folder penuh ini sebagai skill.
- `Setup Guide.pdf` - dokumentasi.

**Samples - folder `skill-samples`**

- Berisi dua folder contoh.
- Full Version: setelah setup, pindahkan contoh ke `My Reels/00 - notes/content/`.
- Chat Version: buka contoh hanya untuk referensi visual.

**Audio:** menurut panduan asal, Full Version mengunduh sound effect ketika pertama kali digunakan agar ukuran download awal lebih kecil. Fitur ini memerlukan internet.

## 4. Membuat atau memeriksa akun Claude

Lewati bagian pendaftaran jika pengguna sudah memiliki akun. Tetap periksa apakah paketnya memenuhi kebutuhan versi yang dipilih.

1. Buka <https://claude.ai> melalui browser komputer.
2. Pilih **Continue with Google** atau **Continue with email**.
3. Jika menggunakan email, buka email verifikasi dan masukkan kode atau klik tautan yang diberikan.
4. Lengkapi formulir akun, termasuk nama dan persetujuan ketentuan.
5. Ikuti verifikasi tambahan jika diminta.

### 4.1 Paket dan batas penggunaan

Panduan sumber menjelaskan:

- **Free:** dapat digunakan untuk Chat Version. Sumber menyarankan reel pendek, sekitar 10-30 detik, agar sesuai dengan limit penggunaan.
- **Pro:** disebut sebagai prasyarat Full Version karena menggunakan tab Code; juga lebih sesuai untuk produksi lebih panjang/lebih sering.
- **Max:** disebut sebagai paket penggunaan lebih tinggi untuk produksi dalam volume besar.

Paket dan limit adalah informasi yang dapat berubah. Selalu cek <https://claude.com/pricing> sebelum menyarankan upgrade atau menganggap fitur tertentu tersedia.

Untuk upgrade menurut alur UI dalam PDF: buka menu nama/inisial di kiri bawah Claude, pilih **Upgrade plan**, lalu ikuti proses pembayaran.

## 5. Setup Chat Version

Perkiraan waktu dalam PDF: sekitar 15 menit untuk konfigurasi awal, di komputer melalui browser di <https://claude.ai>.

### 5.1 Aktifkan file creation dan code execution

1. Buka Claude.
2. Klik nama atau inisial akun di kiri bawah.
3. Pilih **Settings**.
4. Buka **Capabilities**.
5. Temukan **Code execution and file creation**.
6. Aktifkan toggle.

Fitur tersebut dibutuhkan agar Claude dapat menghasilkan file video atau file output.

### 5.2 Upload skill ZIP

1. Buka **Customize > Skills**.
2. Klik tombol upload skill (dapat bernama **Upload skill** atau sejenisnya).
3. Pilih `reel-skill-chat.zip` dari folder `Downloads`.
4. Upload ZIP itu sendiri, bukan folder hasil ekstraksi.
5. Tunggu skill muncul di daftar dengan nama `reel-skill-chat`.
6. Pastikan toggle skill dalam keadaan aktif.

Jika menggunakan Mac/Safari dan hanya memiliki folder hasil ekstraksi, ikuti instruksi kompres ulang pada bagian **3.4**.

### 5.3 Buat Project `My Reels`

1. Klik **Projects** di sisi kiri Claude.
2. Klik **New project** atau **+ Create project**.
3. Beri nama `My Reels`.
4. Klik **Create**.

Project menjadi ruang untuk mengelompokkan percakapan dan file yang diperlukan agar konteks halaman/brand dapat dipakai kembali.

### 5.4 Masukkan Project Instructions

1. Buka `chat-project-instructions.md` dari paket setup.
2. Salin seluruh isinya.
   - macOS: buka dengan TextEdit, tekan `Cmd + A`, lalu `Cmd + C`.
   - Windows: buka dengan Notepad, tekan `Ctrl + A`, lalu `Ctrl + C`.
3. Buka Project `My Reels`.
4. Cari bagian **Instructions**, ikon pensil, atau **Set project instructions**.
5. Tempel isi file.
   - macOS: `Cmd + V`.
   - Windows: `Ctrl + V`.
6. Klik **Save**.

Project Instructions menentukan cara Claude bekerja. Skill ZIP memberikan kemampuan/instruksi pembuatan reel; Project menyimpan konteks dan aturan khusus halaman pengguna.

### 5.5 Jalankan setup halaman/brand

1. Buat percakapan baru di dalam Project `My Reels`.
2. Kirim pesan persis:

   ```text
   Set up my page
   ```

3. Tunggu Claude memeriksa tools dan menyiapkan proses.
4. Jawab pertanyaan satu per satu. PDF menyebut topik pertanyaan berikut:
   - Jenis halaman: Islamic, faceless, business, personal, atau jenis lain.
   - Nama halaman dan handle.
   - Gaya bahasa/voice.
   - Warna brand.
   - Hashtag.
5. Pilih opsi bernomor atau jawab dengan kalimat sendiri.
6. Setelah setup, Claude memberikan file `brand.md`.
7. Download `brand.md`.
8. Di Project `My Reels`, buka **Files** atau **Project knowledge**.
9. Pilih **+ / Add content > Upload from device**.
10. Upload `brand.md`.
11. Jika file dengan nama sama sudah ada, hapus versi lama terlebih dahulu lalu upload versi terbaru.

Untuk instance Studio Animasi milik pengguna, gunakan `@hazana.corp` sebagai default handle jika pengguna belum menentukan handle lain. Jangan mengganti atribusi sumber Reel Skill kepada `@barakahraaz`.

### 5.6 File memori Chat Version

Setelah produksi reel, Claude dapat mengembalikan versi terbaru dari maksimal empat file berikut. Download dan ganti file lama di Project Files agar percakapan selanjutnya memakai konteks terbaru.

| File | Isi |
|---|---|
| `brand.md` | Nama/handle halaman, voice, warna, hashtag. |
| `taste.md` | Hal yang disukai atau tidak disukai pengguna dan audiens. |
| `ideas.md` | Daftar ide reel. |
| `ledger.md` | Riwayat posting dan metriknya, termasuk data sekitar dua hari setelah posting. |
| `templates.md` | Ditambahkan setelah pengguna menyimpan template carousel pertama. |

**Aturan operasional:** jangan hanya mengunduh file baru; unggah/ganti file tersebut di Project Knowledge. Tanpa pembaruan ini, percakapan baru dapat kehilangan konteks terbaru.

Setelah setup di komputer selesai, pengguna juga dapat membuka aplikasi Claude di ponsel, masuk ke **Projects**, lalu melanjutkan chat di Project `My Reels`.

## 6. Setup Full Version

Perkiraan waktu dalam PDF: sekitar 30 menit. Full Version berjalan pada Claude Desktop App, bukan hanya browser.

### 6.1 Persyaratan awal

- Akun/paket Claude yang menyediakan tab Code; PDF menyebut Pro atau lebih tinggi. Verifikasi ketentuan paket terbaru.
- Komputer macOS atau Windows.
- Folder `My Reels` hasil ekstraksi `skill-full-version.zip`.
- Di Windows, Git for Windows diperlukan untuk fitur Code menurut panduan sumber.

### 6.2 Instal Claude Desktop App

**macOS**

1. Buka <https://claude.ai/download>.
2. Download versi Mac.
3. Buka file `.dmg` dari Downloads.
4. Drag ikon Claude ke folder **Applications**.
5. Buka Finder > Applications.
6. Jalankan Claude. Jika macOS meminta konfirmasi, pilih **Open**.
7. Sign in menggunakan akun Claude.

**Windows**

1. Buka <https://git-scm.com/downloads/win>.
2. Download Git for Windows.
3. Jalankan installer, lanjutkan melalui langkah default, klik **Install**, lalu **Finish**.
4. Buka <https://claude.ai/download>.
5. Download installer Claude untuk Windows.
6. Jalankan installer. Jika Windows meminta izin aplikasi, pilih **Yes**.
7. Jalankan Claude dari Start menu dan sign in.

Jika tab Code masih menyatakan Git tidak ditemukan setelah instalasi Windows, tutup Claude sepenuhnya lalu buka kembali.

### 6.3 Buka tab Code

1. Di bagian atas Claude Desktop App, cari tab seperti **Chat** dan **Code**.
2. Pilih **Code**.
3. Tab ini tampak seperti chat, tetapi dapat bekerja dengan file dalam folder lokal yang dipilih.

Menurut panduan, Claude bekerja dalam folder yang dipilih dan meminta persetujuan sebelum menjalankan perubahan/tindakan tertentu. Tetap periksa izin yang diminta sebelum menyetujuinya.

### 6.4 Pindahkan folder `My Reels`

1. Buka folder hasil ekstraksi `skill-full-version`.
2. Temukan folder `My Reels`.
3. Pindahkan folder tersebut ke `Documents`.
4. Jangan menyimpannya hanya di `Downloads`, karena folder ini menyimpan ide, catatan, video, dan data produksi.

Jalur contoh:

```text
Documents/
└── My Reels/
```

### 6.5 Pilih folder kerja dan jalankan setup

1. Buka Claude Desktop App.
2. Pilih tab **Code**.
3. Di dekat kotak chat, klik tombol folder atau **Select folder**.
4. Pilih `Documents > My Reels`.
5. Klik **Open**.
6. Ketik pesan persis berikut di tab Code:

   ```text
   set up my kit
   ```

7. Tekan Enter. Claude membaca langkah setup di dalam folder dan memulai konfigurasi.

### 6.6 Selesaikan setup interaktif

1. Baca pesan pertama Claude. Pesan tersebut merangkum hal yang perlu dilakukan pengguna sendiri.
2. Ketika Claude meminta izin melalui dialog **Allow?**, periksa tindakan yang diminta lalu klik **Allow** jika sesuai.
3. Di Windows, jika muncul dialog izin aplikasi sistem, pilih **Yes** hanya untuk tindakan instalasi yang telah dijelaskan.
4. Jawab pertanyaan konfigurasi brand/page. PDF menyebut ada jalur cepat atau tur penuh; Claude bertanya satu per satu.
5. Claude dapat menyajikan tiga ide atau pengguna dapat memberi topik.
6. Amati reel pertama yang dibuat sebagai verifikasi bahwa workflow bekerja.
7. Tutup aplikasi Claude sepenuhnya lalu buka kembali agar helper commands terdaftar.

Pesan biasa tetap dapat digunakan meskipun helper commands tersedia.

### 6.7 Keamanan password dan credential

- Jangan pernah mengetik password OS ke Claude chat.
- Jika macOS meminta password untuk proses instalasi, masukkan hanya pada dialog/terminal sistem yang memang meminta password.
- Saat Terminal tidak menampilkan karakter password yang sedang diketik, itu normal menurut panduan.
- Jangan membagikan kode verifikasi email, password, API key, atau secret kepada agent.
- Baca konteks setiap permintaan izin sebelum memilih Allow/Yes.

## 7. Tool yang dipasang pada Full Version

Panduan menyebut setup akan memeriksa tool yang sudah ada dan memasang hanya yang belum tersedia.

| Tool | Kegunaan dalam workflow |
|---|---|
| Google Chrome | Browser untuk menggambar/merender frame reel. |
| FFmpeg | Menggabungkan frame dan audio menjadi video. |
| Node.js | Menjalankan bagian tooling/reel maker berbasis Node. |
| Python | Menjalankan reel maker, pemeriksaan audio, dan quality checks. |
| Playwright | Mengendalikan Chrome dari reel maker. |
| Obsidian | Menampilkan dashboard, board, dan catatan dalam folder `My Reels`. |

### 7.1 Alur saat instalasi meminta tindakan

| Yang muncul | Tindakan pengguna |
|---|---|
| Dialog Claude `Allow?` | Periksa operasi lalu klik Allow jika sesuai. |
| macOS: install command line developer tools | Klik Install, setujui persyaratan, tunggu selesai, lalu beri tahu Claude `done`. |
| macOS: installer Homebrew | Ikuti Continue sampai prompt password sistem. Masukkan password hanya di prompt tersebut. Setelah selesai, beri tahu Claude `done`. |
| macOS: Terminal meminta password | Ketik password ke Terminal sistem dan tekan Enter. Karakter mungkin tidak ditampilkan. |
| Windows: dialog izin berwarna biru | Klik Yes jika sesuai dengan langkah instalasi yang sedang dijalankan. |
| Instalasi gagal | Ikuti tindakan spesifik yang disebut Claude, gunakan situs resmi tool bila diminta, lalu ulangi `set up my kit`. Proses dapat melanjutkan dari langkah sebelumnya. |

Jangan menjalankan command atau mengizinkan instalasi yang tidak berkaitan dengan setup tanpa memeriksa alasannya.

## 8. Hubungkan folder My Reels ke Obsidian

Obsidian menggunakan istilah **vault** untuk folder yang dibuka sebagai workspace.

1. Buka Obsidian. Jika belum terpasang, alur setup dapat meminta Claude memasangnya terlebih dahulu.
2. Pada layar awal, pilih **Open folder as vault**.
3. Pilih `Documents > My Reels`.
4. Klik **Open**.
5. Ketika Obsidian meminta konfirmasi kepercayaan, pilih **Trust author and enable plugins** hanya jika pengguna memang mempercayai paket/folder tersebut.
6. Dari panel kiri, buka `01 - dashboards > Home`.

Dashboard Home menurut PDF menampilkan:

- rencana posting;
- konten yang perlu dibuat berikutnya;
- reel yang sedang dikerjakan;
- posting yang sudah dipublikasikan;
- angka/metrik posting.

Dashboard terisi seiring pengguna menambah ide dan membuat reel. Jika kosong, mulai dengan menambahkan ide atau membuat konten terlebih dahulu.

## 9. Workflow membuat reel pertama

Langkah produksi konten pada panduan berlaku untuk kedua versi.

### 9.1 Mulai dari topik

- **Chat Version:** mulai chat baru di dalam Project `My Reels`.
- **Full Version:** tulis instruksi di tab Code dengan folder `My Reels` terbuka.

Berikan brief sederhana dalam bahasa biasa. Contoh dari panduan:

```text
Make a 15 second reel about patience. Calm and hand-drawn.
Make a reel for my bakery's new cinnamon rolls.
Make a reel about the 4 names of the evil eye.
```

Jika belum punya ide:

```text
Give me ideas
```

### 9.2 Verifikasi fakta dan susun cerita

1. Claude memeriksa fakta melalui sumber asli yang relevan.
2. Untuk konten Islam, PDF memberi contoh rujukan seperti <https://sunnah.com> untuk hadith dan <https://quran.com> untuk ayat.
3. Untuk studi/riset, periksa halaman studi atau publikasi aslinya.
4. Claude menyajikan cerita/narasi untuk ditinjau pengguna.
5. Setujui atau minta perubahan sebelum produksi.

Agent tidak boleh menganggap fakta valid hanya karena muncul di draft AI. Gunakan sumber primer/otoritatif dan beri tahu pengguna bila klaim tidak dapat diverifikasi.

### 9.3 Pilih gaya visual

1. Lihat katalog gaya pada <https://barakahraaz.pages.dev/styles>.
2. Pilih satu atau dua nama style, atau minta Claude memberi usulan dengan instruksi:

   ```text
   pitch me
   ```

3. Claude membuat satu frame contoh untuk diperiksa.
4. Beri revisi pada frame sebelum masuk ke produksi penuh.

### 9.4 Periksa storyboard

Claude menyusun storyboard per momen/scene, termasuk:

- apa yang dilihat penonton;
- urutan dan durasi momen;
- gerakan/animasi;
- sound atau audio yang digunakan.

Setujui storyboard atau minta revisi. Jangan lanjutkan render jika urutan cerita, fakta, atau arah visual belum disepakati.

### 9.5 Render dan review

1. Setelah storyboard disetujui, Claude membangun reel.
2. Sistem menganimasikan frame, menambahkan audio, lalu menjalankan pemeriksaan hasil.
3. Biarkan proses tetap berjalan sampai selesai.
4. Tonton hasil video.
5. Sampaikan revisi dalam bahasa biasa, misalnya:

   ```text
   Slower.
   Bigger text.
   Calmer colours.
   Use my brand colour.
   ```

Perkiraan waktu dalam PDF hanya indikatif; durasi bergantung panjang reel, perangkat, dan proses render.

### 9.6 Lokasi output reel

| Versi | Lokasi output |
|---|---|
| Chat Version | Claude memberikan MP4 sebagai file di chat. Klik file lalu download; biasanya masuk ke Downloads. Simpan pula file memori terbaru yang dikembalikan Claude. |
| Full Version | Buka `My Reels/03 - export/`. Setiap reel memiliki folder sendiri berdasarkan tanggal dan topik; di dalamnya ada `reel.mp4` dan cover image. |

Untuk reel yang membutuhkan recitation, lampirkan file MP3 recitation yang memang ingin digunakan dan jelaskan bagian/timing penempatannya.

## 10. Posting reel

Output berupa MP4 vertikal dengan audio yang siap digunakan di Instagram Reels, TikTok, dan YouTube Shorts.

### 10.1 Pindahkan video ke ponsel

| Perangkat | Cara |
|---|---|
| Mac + iPhone | Klik kanan `reel.mp4` > Share > AirDrop, pilih iPhone, lalu terima di iPhone. Video masuk ke Photos. |
| Komputer + ponsel apa pun | Upload ke <https://drive.google.com>, buka Google Drive di ponsel, pilih video, buka menu tiga titik, lalu Download/Save to device. |
| Windows + Android | Gunakan Phone Link, Nearby Share, atau Google Drive. |
| Video dibuat di ponsel | Cari video di Downloads/Files lalu simpan ke Photos/Gallery. |

Hindari mengirim video melalui aplikasi chat jika aplikasi tersebut mengompresi video. PDF menyarankan AirDrop atau Google Drive untuk menjaga kualitas.

### 10.2 Publikasikan di Instagram

1. Minta caption dari Claude dengan instruksi:

   ```text
   Write a caption
   ```

2. Copy caption.
3. Buka Instagram > tombol `+` > Reel.
4. Pilih video dari galeri, lalu Next.
5. Jangan menambahkan musik lagi karena video sudah memiliki audio.
6. Tekan Next.
7. Tempel caption.
8. Pilih cover jika diinginkan.
9. Tekan Share.

Untuk TikTok dan YouTube Shorts: buat post baru, upload MP4, tempel caption, lalu publikasikan.

### 10.3 Evaluasi performa setelah dua hari

1. Tunggu sekitar dua hari setelah posting.
2. Buka reel di Instagram.
3. Pilih **View insights**.
4. Ambil screenshot metrik.
5. Kirim screenshot ke Claude dengan instruksi:

   ```text
   How did my post do?
   ```

6. Claude membaca metrik seperti views, shares, dan saves, lalu menyimpan pembelajaran untuk konten berikutnya.
7. Pada Chat Version, download dan perbarui `ledger.md` serta file memori lain yang dikembalikan.

## 11. Membuat carousel

Carousel adalah post berisi beberapa gambar/slide yang dapat digeser. Claude menghasilkan file PNG untuk slide dan sebuah caption. Workflow ini dapat digunakan di kedua versi.

### 11.1 Empat cara memulai

| Instruksi pengguna | Perilaku yang diharapkan |
|---|---|
| `Make a carousel about patience.` | Claude memeriksa sumber, menulis slide, lalu membuat gambar slide. |
| `Turn this into slides.` | Pengguna memberikan teks; Claude membaginya menjadi slide dan tidak mengubah kata-kata tanpa meminta izin. |
| `Turn this reel into a carousel.` | Mengadaptasi cerita, sumber, dan tampilan reel. Di chat baru, lampirkan MP4 atau `script.md`. |
| `Use my quotes template.` | Menggunakan template carousel yang pernah disimpan berdasarkan nama. |

### 11.2 Alur pembuatan

1. Claude memperlihatkan teks setiap slide.
2. Pengguna menyetujui atau meminta perubahan.
3. Pilih gaya visual:
   - **Plain:** teks pada warna datar.
   - **Themed:** memakai warna dan font brand.
   - **Graphic:** ilustrasi/gambar menggunakan salah satu dari 59 reel styles yang disebut PDF.
4. Untuk Graphic, tentukan apakah cover bergambar dengan slide berikutnya lebih ringan, ilustrasi di setiap slide, atau pendekatan campuran.
5. Pilih ukuran:
   - `3:4` - default dalam PDF.
   - `4:5`.
   - Square.
6. Periksa seluruh slide. Minta revisi seperti `bigger text` atau `warmer colours`.
7. Jika tampilan ingin dipakai kembali, minta:

   ```text
   Save this as my quotes template
   ```

### 11.3 Lokasi output carousel

| Versi | Lokasi output |
|---|---|
| Chat Version | Claude memberikan file PNG dan caption di chat. Download setiap file. |
| Full Version | `My Reels/03 - export/`, dalam folder berdasarkan tanggal dan topik. File diberi urutan seperti `01.png`, `02.png`, dan seterusnya, serta `caption.txt`. |

Untuk Full Version, panduan menyebut sample carousel berada di `00 - notes/content/sample-souls-like-soldiers-carousel` setelah paket Samples dipasang. Untuk posting, mulai Instagram post baru dan pilih slide sesuai urutan.

## 12. Perintah sehari-hari

Gunakan instruksi bahasa biasa; prompt panjang tidak diperlukan.

| Instruksi | Hasil |
|---|---|
| `What should I do today?` | Memberi saran hal yang perlu dibuat, diposting, atau diperiksa hari ini. |
| `Give me ideas` | Menghasilkan ide reel sesuai jenis halaman dan menyimpannya ke idea box. |
| `Make a reel about ...` | Memulai workflow pembuatan reel. |
| `Make a carousel about ...` | Membuat slide dan caption. |
| `Make idea 3` | Membuat reel dari ide nomor 3 di idea box. |
| `Save this` | Menyimpan link, artikel, atau catatan untuk konten berikutnya. |
| `Write a caption` | Membuat caption dan hashtag. |
| `How did my post do?` | Mengevaluasi screenshot metrik sekitar dua hari setelah posting. |
| `Start` | Memulai kembali pertanyaan setup halaman untuk mengubah brand/page. |

### 12.1 Jadwal kerja mingguan

- **Sekali seminggu:** jalankan `Give me ideas`, lalu simpan ide yang dipilih.
- **Sebagian besar hari:** jalankan `What should I do today?`, lalu buat konten yang disarankan.
- **Setelah posting:** tunggu dua hari, ambil screenshot insight, lalu jalankan `How did my post do?`.

### 12.2 Helper commands Full Version

Helper commands menggunakan prefix `/creator:`. Contoh yang disebut PDF:

```text
/creator:today
/creator:ideas
```

Untuk melihat daftar helper command, ketik `/creator:`. Pesan bahasa biasa tetap bisa digunakan dan memiliki fungsi yang setara menurut panduan.

Dashboard Obsidian berada di `01 - dashboards/Home` dan menampilkan posting plan, ide terbaik, reel yang sedang berjalan, serta konten yang sudah dipublikasikan beserta metriknya.

Backup folder `My Reels` secara berkala karena semua data Full Version disimpan di komputer pengguna.

## 13. Memperbarui skill

Panduan sumber menyebut update tersedia melalui halaman download yang sama dan tidak dikenakan biaya oleh pembuat pack.

### 13.1 Update Full Version

1. Download ZIP `skill-full-version.zip` versi terbaru.
2. Simpan di Downloads.
3. Buka Claude Desktop App, tab Code, dengan folder `My Reels` yang sudah digunakan.
4. Ketik:

   ```text
   update my kit
   ```

5. Ikuti proses update.
6. Menurut panduan, proses ini mengganti engine tanpa menghapus ide, brand, taste, posting, dan video.
7. Tutup dan buka kembali Claude setelah update selesai.

### 13.2 Update Chat Version

1. Buka Claude > Customize > Skills.
2. Hapus/nonaktifkan versi lama `reel-skill-chat` sesuai opsi UI.
3. Upload `reel-skill-chat.zip` versi terbaru.
4. Pastikan skill baru aktif.
5. Pertahankan Project `My Reels` dan file memori yang sudah ada (`brand.md`, `taste.md`, `ideas.md`, `ledger.md`).

## 14. Troubleshooting

| Gejala | Tindakan |
|---|---|
| Chat mengatakan tidak dapat membuat file | Aktifkan Settings > Capabilities > Code execution and file creation. |
| Upload skill gagal | Upload `reel-skill-chat.zip` itu sendiri, bukan folder. Pada Mac/Safari, kompres ulang folder jika perlu. |
| Chat lupa informasi halaman | Upload versi terbaru `brand.md`, `taste.md`, `ideas.md`, dan `ledger.md` ke Project Files. Pastikan chat berada di dalam Project `My Reels`. |
| Video berhenti saat dibuat di chat | Minta `the backup page`. Panduan menyebut jalur cadangan akan membuat reel di browser pengguna. Buka halaman itu di Chrome pada komputer atau Android versi baru. |
| Mencapai message limit | Tunggu limit reset, buat reel lebih pendek, atau pertimbangkan upgrade setelah mengecek paket/harga terbaru. |
| Tab Code tidak terlihat | Periksa apakah paket akun menyediakan Code (PDF menyebut Pro atau lebih tinggi), lalu update aplikasi. Pada Mac: menu Claude > Check for Updates. |
| Windows menampilkan `Git is required` | Instal Git for Windows, tutup Claude sepenuhnya, lalu buka lagi. |
| Instalasi Full Version gagal | Lakukan tindakan yang disebut Claude, lalu jalankan kembali `set up my kit`. |
| Dashboard Obsidian kosong | Dashboard akan terisi setelah ada ide dan reel. Mulai dengan `Give me ideas`. |
| Tidak menemukan video | Chat Version: cari di Downloads. Full Version: cari di `My Reels/03 - export/`. |

**Urutan diagnosis umum:**

1. Minta pengguna menjelaskan pesan/error yang terlihat secara tepat.
2. Periksa tabel troubleshooting di atas.
3. Pastikan versi (Chat/Full), OS, dan lokasi folder kerja benar.
4. Tutup Claude sepenuhnya lalu buka kembali bila masalah berhubungan dengan aplikasi, tab Code, Git, atau helper commands.
5. Ulangi hanya langkah yang gagal; jangan menghapus Project atau `My Reels` sebagai langkah awal.

## 15. Eskalasi bantuan

Jika masalah tidak selesai, hubungi akun/page yang memberikan tautan pack melalui Instagram.

Sertakan empat hal:

1. Versi yang digunakan: Chat atau Full.
2. Sistem operasi/perangkat: Mac, Windows, atau ponsel.
3. Tindakan terakhir: apa yang diketik atau diklik.
4. Hasil: pesan error atau kondisi yang terlihat. Sertakan screenshot bila membantu.

### 15.1 Cara screenshot

- macOS: `Cmd + Shift + 4`, lalu drag area screenshot.
- Windows: `Windows key + Shift + S`, lalu pilih area.
- Ponsel: kombinasi tombol samping dan volume up (dapat berbeda sesuai perangkat).

### 15.2 Informasi yang tidak boleh dibagikan

Jangan mengirim:

- password akun;
- kode verifikasi yang dikirim Claude melalui email;
- API key/token/secret, termasuk key dengan prefix seperti `sk-`.

Pihak yang membantu troubleshooting tidak membutuhkan rahasia tersebut.

Sebelum eskalasi, coba:

1. Jelaskan error kepada Claude dengan kata-kata sendiri.
2. Periksa tabel troubleshooting.
3. Tutup Claude sepenuhnya, buka kembali, lalu coba sekali lagi.

## 16. Glossary

| Istilah | Arti dalam konteks panduan |
|---|---|
| Claude AI | Asisten AI dari Anthropic. Reel Skill berjalan di dalamnya. |
| Claude app | Aplikasi Claude yang diinstal pada komputer; digunakan Full Version. |
| Code tab | Area pada Claude Desktop App yang dapat bekerja dengan folder/file yang dipilih. |
| Claude Pro | Paket Claude berbayar yang disebut PDF sebagai prasyarat Full Version. Persyaratan aktual harus diverifikasi. |
| Skill | Kumpulan instruksi untuk membantu AI mengerjakan satu jenis pekerjaan. |
| Skill pack | Paket yang berisi skill dan/atau file konfigurasi pendukung. |
| Project | Ruang di Claude untuk mengelompokkan chat dan file. |
| ZIP | Arsip yang menggabungkan banyak file menjadi satu file. |
| `.md` | File teks Markdown yang dapat dibuka dengan text editor. |
| Folder / vault | Folder `My Reels`; Obsidian menyebut folder yang dibuka sebagai vault. |
| Obsidian | Aplikasi catatan yang menampilkan board dan catatan Full Version. |
| Dashboard / board | Tampilan ringkas ide, reel, posting, dan metrik. |
| Command | Shortcut yang diawali slash, misalnya `/creator:today`. |
| Render | Proses mengubah rencana/scene menjadi video final. |
| Storyboard | Rencana setiap momen dalam reel, termasuk gerakan dan suara. |
| Sound bed | Audio latar yang dirancang berada di bawah konten reel. |
| MP4 | Format video yang digunakan untuk publikasi. |
| Motion graphics | Desain bergerak yang menggunakan teks, bentuk, ilustrasi, dan scene yang disinkronkan dengan audio. |

## 17. Kriteria setup selesai

### Chat Version

- [ ] `reel-skill-chat.zip` sudah diupload sebagai ZIP, bukan folder.
- [ ] Skill `reel-skill-chat` terlihat dan aktif.
- [ ] Code execution and file creation sudah aktif.
- [ ] Project `My Reels` sudah dibuat.
- [ ] Isi `chat-project-instructions.md` sudah dimasukkan ke Project Instructions.
- [ ] Prompt `Set up my page` sudah dijalankan.
- [ ] `brand.md` sudah diunduh dan ditambahkan ke Project Files.
- [ ] Pengguna mengetahui kewajiban memperbarui file memori setelah produksi.
- [ ] Uji coba pembuatan reel atau carousel berhasil menghasilkan file yang dapat diunduh.

### Full Version

- [ ] Paket Claude dan tab Code sudah tersedia.
- [ ] Claude Desktop App sudah terpasang.
- [ ] Git for Windows sudah terpasang jika menggunakan Windows.
- [ ] Folder `My Reels` sudah dipindahkan ke `Documents`.
- [ ] Claude Code sudah dibuka dengan folder `My Reels` yang benar.
- [ ] Prompt `set up my kit` sudah dijalankan.
- [ ] Tool yang diperlukan sudah terpasang atau terdeteksi: Chrome, FFmpeg, Node.js, Python, Playwright, Obsidian.
- [ ] Setup brand/page sudah selesai.
- [ ] Aplikasi Claude sudah direstart agar helper commands dimuat.
- [ ] Folder `My Reels` sudah dibuka sebagai vault Obsidian.
- [ ] Dashboard `01 - dashboards/Home` dapat dibuka.
- [ ] Uji coba reel menghasilkan `reel.mp4` di `03 - export`.

## 18. Catatan sumber dan batas penggunaan

- Sumber: **Reel Skill Setup Guide**, 20 halaman, file yang diberikan pengguna sebagai `Setup Guide.pdf`.
- Panduan asal menyatakan pack gratis dari `@barakahraaz` di Instagram, bukan untuk dijual, bukan aplikasi tersendiri, dan tidak dibuat oleh atau terafiliasi dengan Anthropic.
- Tampilan Claude dan Obsidian dapat berubah; nama tombol pada dokumen ini mengikuti panduan asal.
- Harga, paket, kuota, persyaratan Code tab, dan versi aplikasi merupakan informasi yang dapat berubah. Verifikasi melalui dokumentasi/halaman resmi sebelum menjalankan setup baru.
- Dokumen ini mengubah struktur dan bahasa sumber menjadi runbook Markdown. Ia tidak menyertakan binary ZIP, skill pack, sample video, installer, atau source code yang disebut dalam PDF.
