# Kompleksitas

**Diperiksa oleh:** CyclomaticComplexMethod, ComplexCondition, NestedBlockDepth (detekt)

## Apa yang diperiksa
Menghitung jumlah jalur percabangan dalam satu fungsi, kondisi yang dirangkai, dan kedalaman blok bersarang.

## Mengapa aturan ini ada
Setiap jalur adalah satu skenario yang harus dipahami, diuji, dan dijaga saat kode berubah. Fowler menyebut pola ini *long method* dan *complicated conditional*.

## Pertanyaan untuk direnungkan

- Jika anggota tim lain harus menambah satu kasus baru di fungsi ini besok, berapa jalur yang harus ia pahami dulu?
- Skenario mana di fungsi ini yang belum punya tes?
- Kalau kamu menjelaskan fungsi ini di tes lisan, berapa kalimat yang dibutuhkan?
- Apakah kerumitan ini berasal dari masalahnya, atau dari cara kita menulisnya?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
