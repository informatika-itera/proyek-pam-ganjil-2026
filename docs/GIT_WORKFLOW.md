# 🌿 Git Workflow

Setiap kelompok punya **repo sendiri** di org `informatika-itera`, dibuat otomatis oleh portal Kuliah Pak Habib
setelah studi kasus disetujui. Semua anggota adalah kolaborator repo itu. Tidak ada fork.

```
informatika-itera/proyek-pam-ganjil-2026          ← template (hanya dosen)
        │  dibuat otomatis per kelompok
        ▼
informatika-itera/proyek-pam-ganjil-2026-rb-07    ← repo kelompok RB-07
   main (dilindungi)
    ├── s0-1-struktur-lapisan    ← branch story, PR → main, "Closes #1"
    ├── s0-2-crud-transaksi      ← branch story, PR → main, "Closes #2"
    └── ...
```

## Aturan `main`

- Tidak bisa push langsung, force-push, atau dihapus. Semua perubahan masuk lewat pull request.
- PR digabung bila status **`kuliah/syarat`** hijau. Daftar syarat yang belum terpenuhi tampil di status PR dan di
  halaman Proyek portal.
- Berkas `.github/`, `quality/`, `gradle/`, `build.gradle.kts`, `settings.gradle.kts`, dan `.editorconfig` mengatur
  CI. PR yang mengubahnya perlu keputusan dosen.

## Alur satu story

```bash
git switch main && git pull                      # mulai dari main terbaru
git switch -c s1-1-data-api                      # satu branch untuk satu story
# kerjakan; commit kecil dengan pesan yang menjelaskan alasan perubahan
git add -p && git commit -m "Ambil data cuaca dengan Ktor dan petakan DTO ke model domain"
git push -u origin s1-1-data-api
```

Lalu buka pull request ke `main`:

1. Judul singkat; deskripsi menjelaskan apa yang berubah dan mengapa.
2. Tulis `Closes #<nomor issue story>` agar issue tertutup saat PR digabung.
3. Minta review anggota lain (kelompok 2–3 orang). Balas komentar review dengan commit baru di branch yang sama.

## Menyusul perubahan di `main`

```bash
git switch main && git pull
git switch s1-1-data-api
git rebase main          # atau: git merge main
git push --force-with-lease   # hanya di branch story-mu sendiri, tidak pernah di main
```

## Akun & kontribusi

Kontribusi dihitung dari akun GitHub yang ditautkan di portal. Pastikan email commit terdaftar di akun GitHub-mu:

```bash
git config user.email          # harus salah satu email di github.com/settings/emails
```

Commit dari email yang tidak terdaftar tidak tercatat sebagai kontribusimu.
