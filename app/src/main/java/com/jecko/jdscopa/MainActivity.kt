package com.jecko.jdscopa

import android.annotation.SuppressLint
import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient

class MainActivity : Activity() {
    private lateinit var web: WebView

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = android.graphics.Color.rgb(243, 240, 231)
        window.navigationBarColor = android.graphics.Color.rgb(243, 240, 231)
        window.decorView.systemUiVisibility =
            android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR or
            android.view.View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
        web = WebView(this).apply {
            setBackgroundColor(android.graphics.Color.rgb(243, 240, 231))
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            settings.allowFileAccess = true
            settings.allowContentAccess = false
            webViewClient = object : WebViewClient() {
                override fun shouldOverrideUrlLoading(view: WebView?, request: WebResourceRequest?): Boolean {
                    val uri = request?.url ?: return false
                    if (uri.scheme == "https" || uri.scheme == "http") {
                        startActivity(Intent(Intent.ACTION_VIEW, uri))
                        return true
                    }
                    return false
                }
            }
            webChromeClient = WebChromeClient()
        }
        setContentView(web)
        val preview = intent.getStringExtra("preview")
        val previewQuery = if (preview == "game" || preview == "home" || preview == "rules") "?preview=$preview" else ""
        web.loadUrl("file:///android_asset/index.html$previewQuery")
    }

    @Deprecated("Deprecated in Android but retained for older supported devices")
    override fun onBackPressed() {
        web.evaluateJavascript("backToHome()", null)
    }
}
