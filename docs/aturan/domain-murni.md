# Domain bergantung pada detail teknis

**Diperiksa oleh:** Konsist: domain-murni

## Apa yang diperiksa
Lapisan `domain` tidak mengimpor `data`, `presentation`, Ktor, SQLDelight, atau Compose.

## Mengapa aturan ini ada
Domain berisi aturan bisnis aplikasi. Jika ia bergantung pada detail teknis, aturan bisnis tidak bisa diuji atau dipakai ulang tanpa detail itu (Clean Architecture, Martin).

## Pertanyaan untuk direnungkan

- Bisakah aturan bisnis aplikasimu diuji tanpa jaringan, basis data, atau UI?
- Bisakah aturan bisnis aplikasimu diuji tanpa jaringan, basis data, atau UI?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
