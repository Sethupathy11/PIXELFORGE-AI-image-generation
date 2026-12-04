PIXELFORGE AI — Cloudflare Workers AI Edition
===============================================

முக்கியம்:
- இந்த ZIP Cloudflare Workers AI-க்கு மாற்றப்பட்டுள்ளது.
- Text-to-Image: @cf/black-forest-labs/flux-1-schnell
- Image-to-Image: @cf/black-forest-labs/flux-2-klein-4b (Cloudflare account-ல் model access இருக்க வேண்டும்)
- Prompt helper, SQLite gallery, image download ஆகியவை local-ஆக இயங்கும்.
- Precise mask inpainting, background removal, upscaling இந்த build-ல் இன்னும் இணைக்கப்படவில்லை. அவற்றுக்கு தனி model/API integration தேவை.

SETUP:
1. ZIP extract செய்யவும்.
2. .env.example-ஐ copy செய்து .env என்று பெயர் மாற்றவும்.
3. .env-ல் Cloudflare Account ID மற்றும் API Token சேர்க்கவும்.
   CLOUDFLARE_ACCOUNT_ID=உங்கள்_ACCOUNT_ID
   CLOUDFLARE_API_TOKEN=உங்கள்_API_TOKEN
4. Windows File Explorer address bar-ல் cmd என type செய்து Enter அழுத்தவும்.
5. Commands:
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
6. Chrome-ல் http://127.0.0.1:5000 திறக்கவும்.

API KEY SECURITY:
- Token-ஐ யாரிடமும் பகிர வேண்டாம்.
- .env file-ஐ GitHub-ல் upload செய்ய வேண்டாம்.
- இந்த app local development-க்காக மட்டுமே; public internet-ல் அப்படியே deploy செய்ய வேண்டாம்.

MODEL DETAILS:
- FLUX.1 Schnell accepts prompt and steps (max 8), and returns Base64 image data.
- FLUX.2 Klein 4B uses multipart form-data and supports reference image input for editing.
- Cloudflare Workers AI usage may be chargeable after any included free allowance. Check current pricing/limits:
  https://developers.cloudflare.com/workers-ai/platform/pricing/
- Model availability, quotas, API schema, and pricing may change. A model/account access error must be checked in the Cloudflare dashboard.

Privacy:
Uploaded source images are sent to Cloudflare for inference. Do not upload sensitive/private images unless you are comfortable with the provider's current terms and data handling.
