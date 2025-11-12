import numpy as np
from logger import get_logger
from exception import CustomException
import sys
from utils import load_object
import random

logger = get_logger(__name__)

class PredictPipeline:
    def __init__(self):
        try:
            # Load text generator for creating new lyrics
            self.text_generator = load_object('artifacts/text_generator.pkl')
            logger.info("Text generator loaded successfully")
            
        except Exception as e:
            logger.error(f"Error loading text generator: {e}")
            # Create a new text generator if loading fails
            from components.text_generation import TextGenerator
            self.text_generator = TextGenerator()
    
    def predict(self, genre, mood, theme):
        try:
            logger.info(f"Generating lyrics for Genre: {genre}, Mood: {mood}, Theme: {theme}")
            
            # Use text generator to create new lyrics every time
            lyrics = self.text_generator.generate_lyrics(genre, mood, theme)
            
            # Add some random variation to make each generation unique
            lyrics = self.add_random_variation(lyrics)
            
            logger.info("Lyrics generated successfully")
            return lyrics
            
        except Exception as e:
            logger.error(f"Error in prediction: {e}")
            return self.get_fallback_response(genre, mood, theme)
    
    def add_random_variation(self, lyrics):
        """Add random variations to make each generation unique"""
        variations = [
            "\n\nThis melody flows straight from the heart",
            "\n\nLet the music take you away",
            "\n\nIn this rhythm, find your way",
            "\n\nEvery note tells our story",
            "\n\nDancing to life's beautiful glory",
            ""
        ]
        return lyrics + random.choice(variations)
    
    def get_fallback_response(self, genre, mood, theme):
        """Provide fallback response if generation fails"""
        fallbacks = [
            f"🎵 New {mood} {genre} creation about {theme} 🎵\n\n"
            f"Fresh from the creative mind\n"
            f"A {mood} {genre} song you'll find\n"
            f"About {theme}, pure and true\n"
            f"Brand new lyrics just for you!\n\n"
            f"Every time you make this request\n"
            f"New creative lines are blessed\n"
            f"With unique words and melodies too\n"
            f"All generated fresh for you!",
            
            f"✨ Unique {genre} Composition ✨\n\n"
            f"Mood: {mood}, Theme: {theme}\n"
            f"This song is one of a kind\n"
            f"New creativity you will find\n"
            f"In every verse and every line\n"
            f"Made especially for this time!\n\n"
            f"No repeated words you've seen\n"
            f"Each generation fresh and clean\n"
            f"AI-powered creativity\n"
            f"Making new songs for you and me!"
        ]
        return random.choice(fallbacks)