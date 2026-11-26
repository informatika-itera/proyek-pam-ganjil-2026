# Penanganan exception

**Diperiksa oleh:** SwallowedException, TooGenericExceptionCaught/Thrown, EmptyCatchBlock, PrintStackTrace (detekt)

## Apa yang diperiksa
Exception yang ditangkap lalu didiamkan, ditangkap terlalu umum (`Exception`, `Throwable`), atau hanya dicetak.

## Mengapa aturan ini ada
Pada data pra-usulan, 78% kelompok menelan exception. Aplikasi terlihat berjalan, tetapi kegagalan (jaringan putus, data rusak) hilang tanpa jejak dan pengguna tidak diberi tahu.

## Pertanyaan untuk direnungkan

- Ketika ini gagal di HP pengguna, siapa yang akan tahu, dan apa yang ia lihat?
- Apa yang dilihat pengguna saat bagian ini gagal?
- Kegagalan apa yang sebenarnya kamu harapkan di sini, dan apakah ada kegagalan lain yang ikut tertangkap tanpa sengaja?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
