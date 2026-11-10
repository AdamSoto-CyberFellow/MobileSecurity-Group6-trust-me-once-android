plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
}

val linkHost = providers.gradleProperty("linkHost").getOrElse("bankdemo.test")
require(linkHost.matches(Regex("[a-z0-9]+(?:[.-][a-z0-9]+)*"))) { "linkHost must be a lowercase DNS hostname" }

android {
    namespace = "com.group6.evildemo"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.group6.evildemo"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
        buildConfigField("String", "LINK_HOST", "\"$linkHost\"")
        manifestPlaceholders["linkHost"] = linkHost
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro",
            )
        }
    }

    buildFeatures {
        buildConfig = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.appcompat)
    implementation(libs.material)
}
