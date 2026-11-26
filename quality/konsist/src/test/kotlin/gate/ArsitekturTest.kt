package gate

import com.lemonappdev.konsist.api.Konsist
import com.lemonappdev.konsist.api.verify.assertFalse
import com.lemonappdev.konsist.api.verify.assertTrue
import kotlin.test.Test

/**
 * Aturan arsitektur MVVM berlapis (presentation → domain ← data) untuk proyek IF25-22017.
 * Nama paket aplikasi boleh diganti; aturan memakai pola lapisan `..presentation..`, `..domain..`, `..data..`.
 * Setiap aturan punya penjelasan dan pertanyaan pemicu di docs/aturan/.
 */
class ArsitekturTest {
    private val kodeAplikasi =
        Konsist
            .scopeFromProduction()
            .files
            .filterNot { it.path.contains("/quality/") || it.path.contains("/build/") }

    private fun lapisan(nama: String) = kodeAplikasi.filter { it.packagee?.name?.contains(".$nama") == true }

    /** docs/aturan/presentation-tanpa-data.md */
    @Test
    fun `presentation tidak mengimpor lapisan data`() {
        lapisan("presentation").assertFalse(testName = "presentation-tanpa-data") { berkas ->
            berkas.imports.any { it.name.contains(".data.") }
        }
    }

    /** docs/aturan/domain-murni.md */
    @Test
    fun `domain tidak bergantung pada data, presentation, atau framework`() {
        val terlarang = listOf(".data.", ".presentation.", "io.ktor.", "app.cash.sqldelight.", "androidx.compose.")
        lapisan("domain").assertFalse(testName = "domain-murni") { berkas ->
            berkas.imports.any { imp -> terlarang.any { imp.name.contains(it) } }
        }
    }

    /** docs/aturan/viewmodel-di-presentation.md */
    @Test
    fun `ViewModel berada di lapisan presentation`() {
        kodeAplikasi
            .flatMap { it.classes() }
            .filter { it.name.endsWith("ViewModel") }
            .assertTrue(testName = "viewmodel-di-presentation") { it.resideInPackage("..presentation..") }
    }

    /** docs/aturan/repository-lewat-antarmuka.md */
    @Test
    fun `implementasi repository ada di data dan mengimplementasikan antarmuka domain`() {
        kodeAplikasi
            .flatMap { it.classes() }
            .filter { it.name.endsWith("RepositoryImpl") }
            .assertTrue(testName = "repository-lewat-antarmuka") { kelas ->
                kelas.resideInPackage("..data..") &&
                    kelas.parentInterfaces().any { it.name.endsWith("Repository") }
            }
    }
}
