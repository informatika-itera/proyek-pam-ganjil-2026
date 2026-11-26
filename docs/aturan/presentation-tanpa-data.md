# Layar/ViewModel mengakses lapisan data

**Diperiksa oleh:** Konsist: presentation-tanpa-data

## Apa yang diperiksa
Berkas di lapisan `presentation` (Screen, ViewModel) tidak boleh mengimpor apa pun dari lapisan `data`.

## Mengapa aturan ini ada
Pada data pra-usulan, 82% kelompok punya layar/ViewModel yang langsung mengimpor lapisan data. Akibatnya layar ikut berubah setiap sumber data berubah, dan ViewModel sulit diuji.

## Pertanyaan untuk direnungkan

- Jika sumber data berganti (API ke basis data lokal), berapa banyak layar yang ikut berubah?
- Jika API diganti dengan basis data lokal, berapa berkas di `presentation` yang harus kamu ubah?
- Apa peran lapisan `domain` di antara keduanya?

> Halaman ini sengaja tidak memberi resep perbaikan. Diskusikan dengan anggota kelompok, lalu catat
> keputusanmu di jurnal refleksi PR (isi, proses, premis). Gate bersifat formatif dan tidak memengaruhi nilai.
