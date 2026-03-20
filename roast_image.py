import os
from PIL import Image
import requests
from transformers import BlipProcessor, BlipForConditionalGeneration
from dotenv import load_dotenv

# Load Hugging Face token from .env file
load_dotenv()
hf_token = os.getenv("HF_TOKEN")  # make sure .env has HF_TOKEN=your_token

# Load processor and model
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base", use_auth_token=hf_token)
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base", use_auth_token=hf_token)

def generate_caption(image_path, prompt="a funny caption of this image"):
    image = Image.open(image_path).convert("RGB")
    
    inputs = processor(images=image, text=prompt, return_tensors="pt")
    out = model.generate(**inputs)
    return processor.decode(out[0], skip_special_tokens=True)

