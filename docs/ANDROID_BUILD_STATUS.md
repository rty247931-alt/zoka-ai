# Mostafa AI Android build

The Android wrapper is generated in GitHub Actions from the existing Arabic web interface using Capacitor.

## Build

1. Open the repository Actions tab.
2. Select **Build Mostafa AI Android APK**.
3. Choose **Run workflow** if a build did not start automatically.
4. Open the completed workflow run and download the **mostafa-ai-debug-apk** artifact.

This is a debug APK for testing, not a signed Play Store release.

## Model server

The APK contains the app interface, not the 4B model weights. It connects to the separate GPU inference API. Open the server connection settings inside the app, enter the API base URL, and use the connection test. The server health endpoint must report model_loaded=true.

The LoRA archive is an adapter only. Inference must load both Qwen/Qwen3.5-4B-Base and the Mostafa AI adapter. A persistent GPU host is still required for always-on service; a temporary notebook/tunnel is only suitable for testing.
