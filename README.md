# Instagram Photo Uploader

A Python script using the **`instabot`** library to authenticate with an Instagram account and upload an image file with a caption.

## Features
- **Configurable Credentials & Media:** Supports `INSTAGRAM_USERNAME` / `INSTAGRAM_PASSWORD` environment variables or `USERNAME` / `PASSWORD` constants, plus configurable `IMAGE_PATH` and `CAPTION`.
- **Input Validation:** Verifies that login credentials and the target image file exist before attempting an upload.
- **Session Cleanup:** Logs out cleanly in a `finally` block when a session is established.

## Prerequisites
- **Python 3.8+**
- **`instabot` package:**
  ```bash
  pip install instabot
