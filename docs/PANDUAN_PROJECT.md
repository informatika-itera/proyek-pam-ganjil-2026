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
| **Penilaian** | Nilai kelompok sama, kecuali ada bukti kontribusi tidak merata |

### Pembagian Tugas yang Disarankan

**Untuk Kelompok 2 Orang:**
| Anggota | Tanggung Jawab |
|---------|----------------|
| Anggota 1 | Domain + Data layer, Database, API |
| Anggota 2 | Presentation layer, UI/UX, Testing |

**Untuk Kelompok 3 Orang:**
| Anggota | Tanggung Jawab |
|---------|----------------|
| Anggota 1 | Domain layer, Use Cases, Business Logic |
| Anggota 2 | Data layer, Database, API Integration |
| Anggota 3 | Presentation layer, UI/UX, Navigation |

### ⚠️ Penting!
- **SETIAP anggota WAJIB** memiliki commit di repository
- Commit harus **meaningful** (bukan hanya edit spasi/komentar)
- Jika ada anggota yang tidak berkontribusi, laporkan ke dosen
- Git history akan diperiksa untuk verifikasi kontribusi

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

Setelah dosen menyetujui studi kasus, repo kelompok dibuat otomatis di org `informatika-itera`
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

## 📊 Rubrik Penilaian

### Sprint 1-5 (masing-masing 5%)

| Kriteria | Bobot | Deskripsi |
|----------|-------|-----------|
| Completeness | 40% | Semua deliverables terpenuhi |
| Code Quality | 30% | Clean code, proper naming, comments |
| Git Usage | 20% | Commit messages, branching |
| Timeliness | 10% | Dikumpulkan tepat waktu |

### UAS Demo Day (35%)

| Kriteria | Bobot | Deskripsi |
|----------|-------|-----------|
| App Functionality | 30% | Fitur berjalan dengan baik |
| Code Quality | 20% | Arsitektur, best practices |
| Demo & Presentation | 25% | Kemampuan presentasi |
| Technical Depth | 15% | Pemahaman teknis |
| Q&A | 10% | Menjawab pertanyaan |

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
