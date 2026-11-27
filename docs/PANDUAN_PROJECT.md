# 📚 Panduan Project - Pengembangan Aplikasi Mobile

## Informasi Mata Kuliah

| Item | Detail |
|------|--------|
| **Mata Kuliah** | Pengembangan Aplikasi Mobile |
| **Kode** | IF25-22017 |
| **Program Studi** | Teknik Informatika |
| **Institusi** | Institut Teknologi Sumatera (ITERA) |
| **Template** | NoteAI - KMP Project Template |

---

## 🎯 Tujuan Project

Project ini bertujuan untuk:

1. **Memahami arsitektur aplikasi mobile modern** - Clean Architecture + MVVM
2. **Menguasai Kotlin Multiplatform** - Satu codebase untuk Android & iOS
3. **Mengimplementasikan best practices** - DI, Repository Pattern, Use Cases
4. **Mengintegrasikan AI** - Penggunaan API Gemini untuk fitur cerdas
5. **Bekerja dengan Git** - Version control dan kolaborasi tim

---

## 👥 Ketentuan Kelompok

| Ketentuan | Detail |
|-----------|--------|
| **Jumlah Anggota** | 1 - 3 mahasiswa per kelompok |
| **Pembentukan** | Mahasiswa bebas memilih anggota kelompok |
| **Peran** | Setiap anggota harus berkontribusi (terlihat di Git commits) |
| **Penilaian** | Individu: paket story-mu, tes lisan per fase, dan Demo Day (lihat bagian Penilaian) |

### Pembagian Tugas: Satu Mahasiswa, Satu Paket

Setiap sprint terdiri dari paket A, B, dan C, masing-masing 4 poin. Kelompok 1 orang mengerjakan paket A (inti
aplikasi), 2 orang paket A dan B, 3 orang paket A, B, dan C. Setiap anggota memegang satu paket, dan story Final
dikerjakan setiap anggota untuk bagiannya sendiri, sehingga bobot setiap mahasiswa sama (15 poin) berapa pun ukuran
kelompoknya. Issue paketmu sudah di-assign ke namamu.

---

## 📋 Persyaratan

### Software yang Dibutuhkan

| Software | Versi Minimum | Download |
|----------|---------------|----------|
| Android Studio | Ladybug 2024.2.1 | [Download](https://developer.android.com/studio) |
| JDK | 17 | Termasuk di Android Studio |
| Git | 2.30+ | [Download](https://git-scm.com/) |
| Xcode (Mac only) | 15+ | App Store |

### Akun yang Dibutuhkan

1. **GitHub Account** - Untuk menyimpan kode project
2. **Google AI Studio** - Untuk mendapatkan API key Gemini (gratis)
   - Daftar di: https://aistudio.google.com/

---

## 🚀 Langkah Memulai Project

### Step 1: Bentuk Kelompok di Portal

1. Tuntaskan 10 materi (P1–P10) di portal Kuliah Pak Habib.
2. Tautkan akun GitHub di menu **Akun GitHub**.
3. Bentuk kelompok (1–3 orang) dan pilih studi kasus di halaman **Proyek**.

### Step 2: Terima Undangan Repo Kelompok

Setelah memilih studi kasus, tekan **Buat repo kelompok** di portal. Repo kelompok dibuat otomatis di org `informatika-itera`
(misalnya `proyek-pam-ganjil-2026-rb-07`) dan setiap anggota diundang sebagai kolaborator. Terima undangannya dari
email GitHub atau dari tautan di halaman Proyek. Tidak perlu fork.

```bash
git clone https://github.com/informatika-itera/<nama-repo>.git
cd <nama-repo>
```

### Step 3: Kerjakan Story di Branch Sendiri

**PENTING**: `main` dilindungi. Semua perubahan masuk lewat pull request.

```bash
git switch -c s0-2-crud-transaksi      # satu branch untuk satu story
# ... kerjakan, commit kecil-kecil ...
git push -u origin s0-2-crud-transaksi
```

Buka pull request ke `main` dan tulis `Closes #<nomor issue story>` di deskripsinya.

### Step 4: Setup API Key

```bash
# Copy file template
cp local.properties.example local.properties

# Edit file local.properties
# Tambahkan API key Gemini Anda
```

Isi `local.properties`:
```properties
sdk.dir=/path/to/android/sdk
GEMINI_API_KEY=your_api_key_here
```

### Step 5: Sync & Build

1. Buka project di Android Studio
2. Tunggu Gradle sync selesai
3. Build project: `Build > Make Project`
4. Run di emulator atau device

---

## 📅 Milestone

Milestone dan tanggalnya ditetapkan di portal (halaman **Proyek**) dan muncul sebagai milestone GitHub di repo
kelompok. Saat milestone dibuka, setiap story-nya menjadi issue dengan satu penanggung jawab. Saat milestone
berakhir, kondisi `main` dipotret (tag `snap/<milestone>/<kode>`) untuk ditinjau dosen dan bahan tes lisan.

---

## 📊 Penilaian

Proyek bernilai **60% dari nilai akhir** mata kuliah:

| Komponen | Bobot | Cara menilai |
|----------|-------|--------------|
| Tes lisan 1–3 (sesi refleksi setiap fase) | 3 × 10% | Rubrik tes lisan 4 level: menjelaskan kode, kualitas kode, alasan desain, kedalaman refleksi |
| Demo Day (video YouTube) | 25% | Rubrik tes lisan final: + fungsionalitas dan fitur AI |
| Laporan hasil proyek | 5% | Persentase poin story paketmu yang selesai |

Quality gate dan jurnal refleksi di PR **tidak dinilai**. Rincian lengkap ada di halaman Panduan › Penilaian di portal.

---

## 💡 Tips Sukses

### Do's ✅
- Commit secara teratur (minimal 1x per hari saat aktif coding)
- Tulis commit message yang deskriptif
- Test aplikasi di berbagai ukuran layar
- Backup code secara berkala (push ke GitHub)
- Tanya jika ada yang tidak dipahami
- Mulai dari yang sederhana, tambahkan fitur bertahap

### Don'ts ❌
- Jangan copy-paste tanpa memahami
- Jangan tunggu deadline untuk mulai
- Jangan abaikan error/warning
- Jangan commit file sensitif (API keys, passwords)
- Jangan plagiat dari teman

---

## 🆘 Bantuan & Resources

### Dokumentasi Resmi
- [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html)
- [Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/)
- [Koin DI](https://insert-koin.io/docs/quickstart/kotlin)
- [SQLDelight](https://cashapp.github.io/sqldelight/)

### Troubleshooting
- Lihat file `docs/TROUBLESHOOTING.md`
- Buka Issue di repository template
- Tanya di grup kelas

### Kontak Dosen
- Konsultasi: Sesuai jadwal yang ditentukan
- Email: [sesuai kebijakan dosen]

---

## 📎 File Dokumentasi Lainnya

| File | Deskripsi |
|------|-----------|
| [GIT_WORKFLOW.md](./GIT_WORKFLOW.md) | Panduan Git branching dan workflow |
| [ATURAN_MODIFIKASI.md](./ATURAN_MODIFIKASI.md) | Aturan modifikasi template |
| [STRUKTUR_KODE.md](./STRUKTUR_KODE.md) | Penjelasan struktur kode |
| [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) | Solusi masalah umum |

---

*Dokumen ini adalah bagian dari template project Pengembangan Aplikasi Mobile - ITERA*
