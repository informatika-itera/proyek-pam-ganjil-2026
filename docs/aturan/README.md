# Quality gate proyek IF25-22017

Setiap pull request ke branch kelompok (`project/<KELAS>-<NN>`) diperiksa otomatis oleh GitHub Actions (`gate`):

| Alat | Yang diperiksa | Halaman |
|---|---|---|
| detekt | kompleksitas, ukuran fungsi/kelas, penanganan exception, gaya | [kompleksitas](kompleksitas.md), [ukuran](ukuran.md), [exception](exception.md), [angka ajaib](angka-ajaib.md), [gaya](gaya.md), [potensi bug](potensi-bug.md) |
| ktlint | format kode (gaya Android Studio: cukup *Reformat Code*) | [format](format.md) |
| Konsist | arsitektur MVVM berlapis | [presentation tanpa data](presentation-tanpa-data.md), [domain murni](domain-murni.md), [letak ViewModel](viewmodel-di-presentation.md), [repository lewat antarmuka](repository-lewat-antarmuka.md) |
| Kover | coverage baris unit test | [coverage](coverage.md) |
| unit test | `commonTest` lolos | [unit test](unit-test.md) |

Hasilnya muncul sebagai komentar di PR dan di halaman Proyek platform Kuliah Pak Habib.

**Gate bersifat formatif:** temuan tidak memengaruhi nilai. Gunanya sebagai pemicu: kode yang berjalan ternyata
melanggar aturan desain, lalu kamu merenungkan *mengapa* aturan itu ada dan menuliskannya di jurnal refleksi PR.
Komentar sengaja berisi pertanyaan, bukan resep perbaikan.

## Menjalankan di komputer sendiri

```bash
./gradlew detekt ktlintCheck testDebugUnitTest koverXmlReportDebug :quality:konsist:test
./gradlew ktlintFormat      # merapikan format otomatis
```

Laporan HTML: `composeApp/build/reports/detekt/detekt.html`, `composeApp/build/reports/kover/htmlDebug/index.html`.

## Baseline (utang teknis template)

`quality/detekt-baseline.xml` mencatat 9 temuan bawaan template (5 layar Compose terlalu panjang, 4 `catch (e: Exception)`).
Gate hanya menghitung temuan **baru**. Melunasi temuan baseline adalah latihan refaktor yang baik. Diskusikan dengan dosen
sebelum mengubah daftar baseline.

## Yang tidak bisa diubah lewat PR

`quality/`, `.github/`, `build.gradle.kts`, `settings.gradle.kts`, dan `.editorconfig` dikunci CODEOWNERS. Saat gate berjalan,
berkas-berkas itu selalu diambil dari branch tujuan, sehingga aturan dan ambang tidak bisa diubah dari dalam PR. `@Suppress`
baru tetap boleh, tetapi akan dicantumkan di komentar gate sebagai bahan refleksi.
