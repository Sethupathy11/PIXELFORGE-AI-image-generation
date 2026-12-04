::: {align="center"}
![PixelForge AI Banner](assets/pixelforge-banner.png)

# PixelForge AI

### AI Image Generation & Editing --- Cloudflare Workers AI Edition
:::

PixelForge AI is a locally run web application for generating images
from text prompts and editing images with a reference image. It uses
**Cloudflare Workers AI** models and provides a prompt helper, a local
SQLite gallery, and image downloads.

## Features

-   **Text-to-Image:** Generate images from text prompts using
    `@cf/black-forest-labs/flux-1-schnell`.
-   **Image-to-Image:** Edit an input image using
    `@cf/black-forest-labs/flux-2-klein-4b` (your Cloudflare account
    must have access to this model).
-   **Prompt Helper:** Helps prepare prompts for image generation.
-   **Local Gallery:** Stores generated images in a local SQLite
    gallery.
-   **Image Download:** Download generated images to your device.

> **Current limitations:** Precise mask-based inpainting, background
> removal, and image upscaling are not included in this build. They
> require separate model or API integrations.

## Tech Stack

-   Python
-   Flask
-   Cloudflare Workers AI
-   FLUX.1 Schnell
-   FLUX.2 Klein 4B
-   SQLite
-   HTML, CSS, and JavaScript

## Requirements

-   Python installed on your computer
-   A Cloudflare account
-   Cloudflare Account ID
-   Cloudflare API Token with the required Workers AI permissions
-   Access to the selected models in your Cloudflare account

## Setup (Windows)

1.  Download or clone this repository.

2.  Extract the ZIP file if you downloaded it as a ZIP.

3.  Open the project folder.

4.  Copy `.env.example` and rename the copy to `.env`.

5.  Add your Cloudflare credentials to `.env`:

    ``` env
    CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
    CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
    ```

6.  Open Command Prompt in the project folder. In File Explorer, click
    the address bar, type `cmd`, and press Enter.

7.  Create and activate a virtual environment:

    ``` bash
    py -m venv .venv
    .venv\Scripts\activate
    ```

8.  Install the required packages:

    ``` bash
    pip install -r requirements.txt
    ```

9.  Start the application:

    ``` bash
    python app.py
    ```

10. Open this address in Chrome:

    **http://127.0.0.1:5000**

## Models

  Feature          Cloudflare Workers AI model
  ---------------- -----------------------------------------
  Text-to-Image    `@cf/black-forest-labs/flux-1-schnell`
  Image-to-Image   `@cf/black-forest-labs/flux-2-klein-4b`

-   FLUX.1 Schnell accepts a prompt and a steps value (maximum 8) and
    returns Base64 image data.
-   FLUX.2 Klein 4B uses multipart form data and supports a reference
    image as editing input.
-   Model availability, account access, API schemas, quotas, and pricing
    may change. If a model access error occurs, check your Cloudflare
    dashboard.

## Security

-   **Never share your Cloudflare API token.**
-   Never upload your `.env` file to GitHub.
-   Keep `.env` out of version control. Make sure it is listed in
    `.gitignore`.
-   This project is intended for local development. Do not expose it
    directly to the public internet without adding appropriate
    authentication, validation, rate limiting, and production security
    controls.

## Privacy

When you use image-to-image editing, the source image is sent to
Cloudflare for inference. Do not upload sensitive or private images
unless you are comfortable with Cloudflare's current terms and
data-handling practices.

## Pricing

Cloudflare Workers AI usage may become chargeable after any included
free allowance. Check the current official pricing and limits before
use:

[Cloudflare Workers AI
Pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)

## Disclaimer

This project depends on third-party Cloudflare Workers AI services.
Their availability, model access, quotas, API behavior, and pricing are
controlled by Cloudflare and may change.

------------------------------------------------------------------------

::: {align="center"}
**PixelForge AI** · Built with Python, Flask & Cloudflare Workers AI
:::
