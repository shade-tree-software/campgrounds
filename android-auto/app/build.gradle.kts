plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// CI stamps the version from the run number so every build installs over the last.
val runNumber = System.getenv("GITHUB_RUN_NUMBER")?.toIntOrNull() ?: 1

android {
    namespace = "com.ekko.auto"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.ekko.auto"
        minSdk = 26
        targetSdk = 34
        versionCode = runNumber
        versionName = "0.1.$runNumber"
    }

    // A fixed signing key (from CI secrets) lets each build update the installed
    // app in place; without one the build falls back to a throwaway debug key and
    // an update means uninstalling first.
    val keystore = System.getenv("EKKO_KEYSTORE")
    signingConfigs {
        if (keystore != null) {
            create("ekko") {
                storeFile = file(keystore)
                storePassword = System.getenv("EKKO_KEYSTORE_PASSWORD")
                keyAlias = System.getenv("EKKO_KEY_ALIAS")
                keyPassword = System.getenv("EKKO_KEY_PASSWORD")
            }
        }
    }
    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.findByName("ekko") ?: signingConfigs.getByName("debug")
        }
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
    implementation("androidx.car.app:app:1.4.0")
    implementation("androidx.car.app:app-projected:1.4.0")
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.lifecycle:lifecycle-common:2.6.2")
}
