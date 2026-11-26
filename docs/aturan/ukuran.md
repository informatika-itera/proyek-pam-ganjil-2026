# Ukuran fungsi/kelas

**Diperiksa oleh:** LongMethod, LargeClass, LongParameterList, TooManyFunctions (detekt)

## Apa yang diperiksa
Panjang fungsi, besar kelas, jumlah parameter, dan jumlah fungsi dalam satu berkas/kelas.

## Mengapa aturan ini ada
Unit yang besar biasanya memikul banyak tanggung jawab sekaligus (prinsip *single responsibility*, Martin). Perubahan kecil di satu tanggung jawab berisiko merusak yang lain.

## Pertanyaan untuk direnungkan

- Berapa banyak alasan berbeda yang bisa membuat bagian kode ini harus diubah?
- Sebutkan tanggung jawab bagian kode ini dalam satu kalimat. Apakah butuh kata "dan"?
- Jika kode ini dibuat dengan bantuan AI, apakah kamu memeriksa apakah strukturnya cocok dengan arsitektur proyek?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
