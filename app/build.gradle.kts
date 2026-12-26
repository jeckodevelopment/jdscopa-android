plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val uploadKeystorePath = providers.environmentVariable("PLAY_UPLOAD_KEYSTORE").orNull
val uploadStorePassword = providers.environmentVariable("PLAY_UPLOAD_STORE_PASSWORD").orNull
val uploadKeyAlias = providers.environmentVariable("PLAY_UPLOAD_KEY_ALIAS").orNull
val uploadKeyPassword = providers.environmentVariable("PLAY_UPLOAD_KEY_PASSWORD").orNull

android {
    namespace = "com.jecko.jdscopa"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.jecko.jdscopa"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0.0"
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }

    signingConfigs {
        if (uploadKeystorePath != null) {
            create("playUpload") {
                storeFile = file(uploadKeystorePath)
                storePassword = uploadStorePassword
                keyAlias = uploadKeyAlias
                keyPassword = uploadKeyPassword
            }
        }
    }

    buildTypes {
        getByName("release") {
            isMinifyEnabled = false
            if (uploadKeystorePath != null) {
                signingConfig = signingConfigs.getByName("playUpload")
            }
        }
    }
}
