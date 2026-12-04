<div align="center">

<img src="assets/pixelforge-banner.png" alt="PixelForge AI - AI Image Generation and Editing" width="100%">

# ✨ PixelForge AI

### 🎨 AI Image Generation & Editing — Powered by Cloudflare Workers AI

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20App-black?style=for-the-badge&logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/Cloudflare-Workers%20AI-F38020?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Cloudflare Workers AI">
  <img src="https://img.shields.io/badge/AI-FLUX%20Models-8A2BE2?style=for-the-badge" alt="FLUX Models">
</p>

**Turn your ideas into images. Create, explore, and edit with AI.** 🚀

</div>

---

## 🌟 About the Project

**PixelForge AI** is a locally run web application that lets users generate images from text prompts and edit images using a reference image. It uses **Cloudflare Workers AI** models and includes a prompt helper, a local SQLite gallery, and image downloads.

The project brings together AI image generation, Python backend development, and an interactive web interface in one application.

## 🚀 Features

| Feature | Description |
|---|---|
| 🖼️ **Text-to-Image** | Generate images from text prompts using `@cf/black-forest-labs/flux-1-schnell`. |
| 🎭 **Image-to-Image** | Edit an input image using `@cf/black-forest-labs/flux-2-klein-4b` (model access is required). |
| ✍️ **Prompt Helper** | Helps prepare prompts for image generation. |
| 🗂️ **Local Gallery** | Stores generated images in a local SQLite gallery. |
| ⬇️ **Image Download** | Download generated images to your device. |

> ⚠️ **Current limitations:** Precise mask-based inpainting, background removal, and image upscaling are not included in this build. They require separate model or API integrations.

## 🧰 Tech Stack

- 🐍 **Python**
- 🌶️ **Flask**
- ☁️ **Cloudflare Workers AI**
- 🎨 **FLUX.1 Schnell**
- 🪄 **FLUX.2 Klein 4B**
- 🗃️ **SQLite**
- 🌐 **HTML, CSS, and JavaScript**

## 📋 Requirements

Before you start, make sure you have:

- Python installed on your computer
- A Cloudflare account
- Cloudflare Account ID
- Cloudflare API Token with the required Workers AI permissions
- Access to the selected models in your Cloudflare account

## ⚙️ Installation & Setup (Windows)

### 1️⃣ Download the project

Download or clone this repository, then extract the ZIP file if needed.

### 2️⃣ Configure environment variables

Open the project folder. Copy `.env.example`, rename the copy to `.env`, and add your Cloudflare credentials:

```env
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
```

### 3️⃣ Open Command Prompt

In File Explorer, open the project folder, click the address bar, type `cmd`, and press Enter.

### 4️⃣ Create and activate a virtual environment

```bash
py -m venv .venv
.venv\Scripts\activate
```

### 5️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the application

```bash
python app.py
```

### 7️⃣ Open PixelForge AI

Open Chrome and visit:

<div align="center">

### 🌐 http://127.0.0.1:5000

</div>

## 🧠 AI Models

| Capability | Cloudflare Workers AI model |
|---|---|
| 🖼️ Text-to-Image | `@cf/black-forest-labs/flux-1-schnell` |
| 🎭 Image-to-Image | `@cf/black-forest-labs/flux-2-klein-4b` |

- **FLUX.1 Schnell** accepts a prompt and a steps value (maximum 8), and returns Base64 image data.
- **FLUX.2 Klein 4B** uses multipart form data and supports a reference image as editing input.
- Model availability, account access, API schemas, quotas, and pricing may change. If a model access error occurs, check your Cloudflare dashboard.

## 🔐 Security Notes

- 🔑 **Never share your Cloudflare API Token.**
- 🚫 Never upload your `.env` file to GitHub.
- 🛡️ Keep `.env` listed in `.gitignore`.
- 🧪 This project is intended for local development. Do not expose it directly to the public internet without appropriate authentication, validation, rate limiting, and production security controls.

## 🕵️ Privacy

When you use image-to-image editing, the source image is sent to Cloudflare for inference. Do not upload sensitive or private images unless you are comfortable with Cloudflare's current terms and data-handling practices.

## 💳 Pricing

Cloudflare Workers AI usage may become chargeable after any included free allowance. Check the current official pricing and limits before use:

🔗 [Cloudflare Workers AI Pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)

## ⚠️ Disclaimer

This project depends on third-party Cloudflare Workers AI services. Their availability, model access, quotas, API behavior, and pricing are controlled by Cloudflare and may change.

---

<div align="center">

### 💜 PixelForge AI

**Built with 🐍 Python · 🌶️ Flask · ☁️ Cloudflare Workers AI**

*Create beyond imagination.* ✨

</div>
