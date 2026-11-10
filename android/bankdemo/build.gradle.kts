plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
}

val linkHost = providers.gradleProperty("linkHost").getOrElse("bankdemo.test")
require(linkHost.matches(Regex("[a-z0-9]+(?:[.-][a-z0-9]+)*"))) { "linkHost must be a lowercase DNS hostname" }

android {
    namespace = "com.group6.bankdemo"
    compileSdk = 34

    defaultConfig {
        // One shared applicationId across all flavors so only ONE BankDemo
        // configuration is installed at a time. This keeps routing comparisons
        // clean and lets a single assetlinks.json cover every verified flavor.
        applicationId = "com.group6.bankdemo"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"

        // Demo-only HMAC key used by the hardenedLinks flavor to authenticate
        // deep links. This is NOT a real secret and exists only so the testbed
        // can demonstrate signed-link validation end to end.
        buildConfigField("String", "LINK_HMAC_KEY", "\"trust-me-once-demo-key-v1\"")
        buildConfigField("String", "LINK_HOST", "\"$linkHost\"")
        manifestPlaceholders["linkHost"] = linkHost
        buildConfigField("String", "LINK_SCHEME", "\"bankdemo\"")
    }

    signingConfigs {
        // Shared demo debug key, committed so every teammate produces the SAME
        // signing-certificate SHA-256 fingerprint. That makes the single
        // committed assetlinks.json verify for everyone. Never used for release.
        create("shared") {
            storeFile = file("../app-signing/bankdemo-shared-debug.keystore")
            storePassword = "bankdemo"
            keyAlias = "bankdemo-debug"
            keyPassword = "bankdemo"
        }
    }

    buildTypes {
        debug {
            signingConfig = signingConfigs.getByName("shared")
        }
        release {
            // Demo project: release is signed with the shared debug key too so
            // App Links verification behaves identically. Do not ship this.
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("shared")
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro",
            )
        }
    }

    flavorDimensions += "security"
    productFlavors {
        create("customScheme") {
            dimension = "security"
            resValue("string", "app_name", "BankDemo (custom scheme)")
            buildConfigField("boolean", "HARDENED", "false")
            buildConfigField("String", "LINK_MODE", "\"CUSTOM_SCHEME\"")
        }
        create("unverifiedWeb") {
            dimension = "security"
            resValue("string", "app_name", "BankDemo (unverified web)")
            buildConfigField("boolean", "HARDENED", "false")
            buildConfigField("String", "LINK_MODE", "\"WEB_UNVERIFIED\"")
        }
        create("verifiedLinks") {
            dimension = "security"
            resValue("string", "app_name", "BankDemo (verified links)")
            buildConfigField("boolean", "HARDENED", "false")
            buildConfigField("String", "LINK_MODE", "\"WEB_VERIFIED\"")
        }
        create("hardenedLinks") {
            dimension = "security"
            resValue("string", "app_name", "BankDemo (hardened)")
            buildConfigField("boolean", "HARDENED", "true")
            buildConfigField("String", "LINK_MODE", "\"WEB_HARDENED\"")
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
    implementation(libs.androidx.constraintlayout)
    implementation(libs.androidx.activity.ktx)
    testImplementation(libs.junit)
}
