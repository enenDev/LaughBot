import os
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
# from transformers import BlipProcessor, BlipForConditionalGeneration

class MultimodalLaughBot:
    def __init__(self):
        """Initialize the MultimodalLaughBot with Gemini Pro Vision"""
        # Load environment variables
        load_dotenv()
        """Gemini model configuration"""
        # api_key = os.getenv("GEMINI_API_KEY")
        # genai.configure(api_key=api_key)
        
        # # Initialize the model
        # self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # # Set generation config
        # self.generation_config = {
        #     "temperature": 0.8,
        #     "top_p": 0.9,
        #     "top_k": 40,
        #     "max_output_tokens": 200,
        # }
        """Blip model configuration"""
        hf_token = os.getenv("HF_TOKEN")
        
        # Initialize BLIP model and processor
        # self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base", use_auth_token=hf_token)
        # self.model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base", use_auth_token=hf_token)
        
        
    def process_image(self, image_path):
        """Process an image and prepare it for the model"""
        return Image.open(image_path).convert('RGB')

    """Base function to generate responses from images. This function can be overridden for specific response types
    i.e.(e.g., generate_comedy_response, generate_meme_caption, roast_image) to handle different types of responses"""
    def _generate_response(self, image_path, prompt):
        """Base function to generate responses from images
        
        Args:
            image_path (str): Path to the image file
            prompt (str): The prompt to guide the model's response
            
        Returns:
            str: Generated response or error message
        """
        try:
            # Process image
            image = self.process_image(image_path)
            
            # # Generate response using Gemini model
            # response = self.model.generate_content(
            #     [prompt, image],
            #     generation_config=self.generation_config
            # )
            # return response.text
        
            # Generate caption using BLIP model
            inputs = self.processor(images=image, text=prompt, return_tensors="pt")
            out = self.model.generate(**inputs)
            return self.processor.decode(out[0], skip_special_tokens=True)
            
            
        except Exception as e:
            return f"Error processing image: {str(e)}"

    def generate_comedy_response(self, image_path):
        """Generate a witty, comedic observation about the image"""
        prompt = """Be a funny comedian and make a witty observation about this image. 
                   Focus on unexpected details and create humor through clever observations.
                   Be creative and humorous, but keep it friendly: """
        return self._generate_response(image_path, prompt)
            
    def generate_meme_caption(self, image_path):
        """Generate a viral-worthy meme caption for the image"""
        prompt = """Act as a meme creator specializing in viral content. 
                   Create a funny, internet-culture aware caption for this image.
                   Make it clever, shareable, and relevant to current meme trends: """
        return self._generate_response(image_path, prompt)
        
    def roast_image(self, image_path):
        """Generate a playful roast based on the image"""
        prompt = """You're a savage comedy roast master at a friendly roast session.
                   Give your most creative and humorous roast about what you see,
                   keeping it playful and entertaining without being mean-spirited: """
        return self._generate_response(image_path, prompt)
