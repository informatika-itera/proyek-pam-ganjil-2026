# Repository tanpa antarmuka

**Diperiksa oleh:** Konsist: repository-lewat-antarmuka

## Apa yang diperiksa
Kelas `*RepositoryImpl` berada di `..data..` dan mengimplementasikan antarmuka `*Repository` (dari `domain`).

## Mengapa aturan ini ada
Antarmuka memungkinkan ViewModel diuji dengan repository tiruan dan sumber data diganti tanpa mengubah layar (dependency inversion).

## Pertanyaan untuk direnungkan

- Bagaimana kamu akan menguji ViewModel tanpa memanggil server sungguhan?
- Bagaimana kamu akan menguji ViewModel tanpa memanggil server sungguhan?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
