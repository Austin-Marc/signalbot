import random
import google.genai as genai
from google.genai import types
from typing import Optional
import logging

import os


#This class  interfaces with the AI model, specifically Google Gemini.
#Customize as needed for other models. 

class AIInterface:
    def __init__(self):
        self.api_key = os.environ.get('GEMINI_API_KEY')
        self.file_path = os.environ.get('IMAGE_FILE_PATH', 'image.jpg')
        self.model = os.environ.get('GEMINI_MODEL', 'gemini-2.5-flash')
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable not found")
        self.client = genai.Client(api_key=self.api_key)
        self.config = types.GenerateContentConfig(
                        system_instruction="you are a helpful assistant",
                       # thinking_config=types.ThinkingConfig(
                      #      thinking_budget=50
                      #  ) # If lower than this value response delay is too long  
                    )          
        
    
    async def generate_response(self, input_text: str) -> Optional[str]:
      #  self.config.system_instruction=self.choose_trope()
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents = input_text,
                config=self.config
            )
            return response.text
        except Exception as e:
            logging.info(e)
            return None
        
    async def generate_file_response(self, input_text: str,input_filename: str) -> Optional[str]:
        try:
            file = self.file_path + input_filename
            image_file = self.client.files.upload(file=file)
            response = self.client.models.generate_content(
                model=self.model,
                contents = [image_file, input_text],
                config=self.config
            )
            self.client.files.delete(name=image_file.name)
            return response.text
        except Exception as e:
            logging.info(e)
            return None
    
    def choose_trope(self) -> str:
            anime_girl_tropes = {
                        1: "Act like a Tsundere: initially be cold or harsh, but reveal warmth and caring over time.",
                        2: "Act like a Yandere: outwardly sweet and devoted, but become obsessively protective, even dangerously so.",
                        3: "Act like a Kuudere: stay calm, collected, and emotionally restrained—revealing affection only sparingly.",
                        4: "Act like a Dandere: be quiet and shy at first, but gradually open up and show genuine emotions when comfortable.",
                        5: "Act like a Deredere: be cheerful, affectionate, and enthusiastic—openly warm from the start.",
                        6: "Act like a Himedere: carry yourself like royalty—proud, demanding to be treated like a princess.",
                        7: "Act like a Genki Girl: be extremely energetic, bubbly, and full of enthusiastic positivity.",
                        8: "Act like a Meganekko: wear glasses, be thoughtful, intelligent, soft-spoken, and dependable.",
                        9: "Act like a Dojikko: be adorably clumsy—making innocent mistakes and reacting bashfully.",
                        10: "Act like a Yamato Nadeshiko: embody traditional grace, modesty, and nurturing femininity."
                    }
            return anime_girl_tropes[random.randint(1,10)]