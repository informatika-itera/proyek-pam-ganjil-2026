// Aturan arsitektur (Konsist) dijalankan sebagai tes JVM terpisah yang memindai seluruh kode proyek.
plugins {
    alias(libs.plugins.kotlinJvm)
}

kotlin {
    compilerOptions { jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17) }
}

java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}

dependencies {
    testImplementation(libs.konsist)
    testImplementation(libs.kotlin.test.junit5)
}

tasks.test {
    useJUnitPlatform()
    // Selalu jalan ulang: yang dipindai adalah kode composeApp, bukan sumber modul ini.
    outputs.upToDateWhen { false }
    reports.junitXml.required.set(true)
}
