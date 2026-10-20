// Root build file for the Trust Me Once Android testbed.
// Plugins are declared here and applied in each module's build.gradle.kts.
plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.kotlin.android) apply false
}
