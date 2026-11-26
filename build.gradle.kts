plugins {
    // Plugins are applied in subprojects
    alias(libs.plugins.androidApplication) apply false
    alias(libs.plugins.androidLibrary) apply false
    alias(libs.plugins.composeMultiplatform) apply false
    alias(libs.plugins.composeCompiler) apply false
    alias(libs.plugins.kotlinMultiplatform) apply false
    alias(libs.plugins.kotlinSerialization) apply false
    alias(libs.plugins.sqldelight) apply false
    alias(libs.plugins.kotlinJvm) apply false
    alias(libs.plugins.detekt) apply false
    alias(libs.plugins.ktlint) apply false
    alias(libs.plugins.kover) apply false
}

// ---------------------------------------------------------------------------------------------
// Quality gate IF25-22017 (dikunci CODEOWNERS; di CI berkas ini selalu diambil dari branch tujuan).
// Alat hanya MELAPORKAN (ignoreFailures); lolos/tidaknya diputuskan quality/ringkas.py dari laporannya.
// Jalankan lokal: ./gradlew detekt ktlintCheck testDebugUnitTest koverXmlReportDebug :quality:konsist:test
// ---------------------------------------------------------------------------------------------
project(":composeApp") {
    apply(plugin = "io.gitlab.arturbosch.detekt")
    apply(plugin = "org.jlleitschuh.gradle.ktlint")
    apply(plugin = "org.jetbrains.kotlinx.kover")

    extensions.configure<io.gitlab.arturbosch.detekt.extensions.DetektExtension> {
        buildUponDefaultConfig = true
        config.setFrom(rootProject.file("quality/detekt.yml"))
        // Temuan bawaan template yang belum dilunasi (utang teknis tercatat, lihat docs/aturan/README.md).
        // Gate hanya menghitung temuan BARU. Kelompok boleh melunasi temuan baseline; tidak boleh menambahinya.
        baseline = rootProject.file("quality/detekt-baseline.xml")
        ignoreFailures = true
        source.setFrom(
            files("src/commonMain/kotlin", "src/androidMain/kotlin", "src/iosMain/kotlin")
                .filter { it.exists() },
        )
    }
    tasks.withType<io.gitlab.arturbosch.detekt.Detekt>().configureEach {
        reports {
            xml.required.set(true)
            html.required.set(true)
            sarif.required.set(false)
            md.required.set(false)
            txt.required.set(false)
        }
    }

    extensions.configure<org.jlleitschuh.gradle.ktlint.KtlintExtension> {
        version.set("1.3.1")
        ignoreFailures.set(true)
        reporters {
            reporter(org.jlleitschuh.gradle.ktlint.reporter.ReporterType.CHECKSTYLE)
            reporter(org.jlleitschuh.gradle.ktlint.reporter.ReporterType.PLAIN)
        }
        filter {
            exclude { it.file.path.contains("/build/") }
        }
    }

    extensions.configure<kotlinx.kover.gradle.plugin.dsl.KoverProjectExtension> {
        reports {
            filters {
                excludes {
                    // Kode hasil generator & UI murni tidak dihitung coverage-nya.
                    packages("*.db", "noteai.composeapp.generated.resources")
                    classes("*BuildConfig*", "*ComposableSingletons*", "*_Factory*")
                    annotatedBy("androidx.compose.runtime.Composable", "androidx.compose.ui.tooling.preview.Preview")
                }
            }
        }
    }
}
