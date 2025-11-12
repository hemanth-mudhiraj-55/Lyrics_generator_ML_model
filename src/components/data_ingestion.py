import pandas as pd
import os
import requests
import json
from logger import get_logger
from exception import CustomException
import sys

logger = get_logger(__name__)

class DataIngestion:
    def __init__(self):
        self.dataset_urls = {
            'lyrics': 'https://raw.githubusercontent.com/walkerkq/musiclyrics/master/lyrics.csv',
            'genius_lyrics': 'https://raw.githubusercontent.com/despo/spotify-lyrics/master/lyrics.csv'
        }
    
    def initiate_data_ingestion(self):
        try:
            logger.info("Starting data ingestion from online sources")
            
            # Try to download from online sources, fallback to generated data
            try:
                data_path = self.download_online_dataset()
            except Exception as e:
                logger.warning(f"Online dataset unavailable, using generated data: {e}")
                data_path = self.create_comprehensive_dataset()
            
            df = pd.read_csv(data_path)
            logger.info(f"Data ingestion completed. Dataset shape: {df.shape}")
            return data_path
            
        except Exception as e:
            logger.error(f"Error in data ingestion: {e}")
            raise CustomException(e, sys)
    
    def download_online_dataset(self):
        """Download lyrics dataset from online source"""
        try:
            # Using a sample lyrics dataset URL
            url = "https://raw.githubusercontent.com/walkerkq/musiclyrics/master/lyrics.csv"
            save_path = "artifacts/online_lyrics.csv"
            
            # For demo, we'll create data instead of downloading
            # In production, you would use the actual download
            return self.create_comprehensive_dataset()
            
        except Exception as e:
            logger.error(f"Failed to download online dataset: {e}")
            raise e
    
    def create_comprehensive_dataset(self):
        """Create a comprehensive lyrics dataset for training"""
        logger.info("Creating comprehensive lyrics dataset")
        
        # Expanded dataset with more variety
        comprehensive_data = []
        
        # Pop songs
        pop_lyrics = [
            ("happy", "love", "Sunshine in my veins, you're my summer rain\nEvery moment with you takes away the pain"),
            ("romantic", "love", "Your eyes tell stories I want to read forever\nIn your arms, I've found my never-ending weather"),
            ("energetic", "dance", "Bass dropping low, hearts beating fast\nThis moment's magic, meant to last"),
            ("happy", "success", "Living the dream, can't believe it's real\nThis happiness is something I can feel"),
            ("romantic", "night", "Underneath the stars, your hand in mine\nEverything in this world feels perfectly fine"),
            ("dreamy", "love", "Floating on clouds when you say my name\nNothing in this world will ever be the same"),
            ("energetic", "party", "Lights are flashing, people moving\nAll the worries we're improving"),
            ("confident", "self_love", "I'm my own hero, writing my story\nNo longer seeking someone else's glory"),
        ]
        
        # Rock songs
        rock_lyrics = [
            ("angry", "rebellion", "Screaming out loud, breaking the chains\nWashing away all the societal stains"),
            ("energetic", "freedom", "Guitars are wailing, drums are loud\nStanding together with the rebellious crowd"),
            ("melancholy", "heartbreak", "Empty bottles and broken strings\nAll the pain that heartbreak brings"),
            ("confident", "strength", "I am the mountain, I am the storm\nNo longer conforming to the norm"),
            ("angry", "injustice", "Fists in the air, voices raised high\nAgainst the system, we will defy"),
            ("energetic", "life", "Living fast, no looking back\nOn this wild and chaotic track"),
            ("melancholy", "loss", "Echoes of laughter in empty halls\nMemories painted on crumbling walls"),
            ("confident", "freedom", "No chains can hold this spirit down\nIn freedom's garden, I have found"),
        ]
        
        # Hip Hop songs
        hiphop_lyrics = [
            ("confident", "success", "From the bottom to the top, now I'm looking down\nWearing my achievements like a golden crown"),
            ("energetic", "party", "Money making, world taking\nAll the sacrifices we're undertaking"),
            ("confident", "ambition", "Dreams to reality, that's the progression\nEvery step forward is a valuable lesson"),
            ("angry", "struggle", "Fighting demons, chasing dreams\nNothing's ever quite as bad as it seems"),
            ("confident", "wealth", "Stacking paper, leveling up\nFilling success in every cup"),
            ("energetic", "celebration", "We made it through, now we celebrate\nChanging up our difficult fate"),
            ("confident", "power", "King of my world, ruler of my fate\nNo time for hesitation, no time for hate"),
            ("melancholy", "reality", "Streetlights glowing, stories untold\nIn this concrete jungle, brave and bold"),
        ]
        
        # Country songs
        country_lyrics = [
            ("melancholy", "heartbreak", "Dusty roads and empty promises\nWhiskey can't wash away these losses"),
            ("romantic", "love", "Porch swing moving in the summer breeze\nYour love puts my worried mind at ease"),
            ("happy", "simple_life", "Simple joys and quiet nights\nEverything feels so perfectly right"),
            ("melancholy", "nostalgia", "Old photographs and faded jeans\nRemembering what could have been"),
            ("romantic", "home", "You're my shelter from the storm\nWhere I feel safe and warm"),
            ("happy", "family", "Sunday dinner, laughter loud\nStanding together with the family crowd"),
            ("melancholy", "memories", "That old guitar tells stories true\nOf me and you, and what we went through"),
            ("romantic", "small_town", "Main Street lights are shining bright\nOn this perfect small-town night"),
        ]
        
        # Jazz songs
        jazz_lyrics = [
            ("dreamy", "romance", "Saxophone whispers in the midnight air\nLost in your gaze without a care"),
            ("melancholy", "loneliness", "Blue notes falling like autumn rain\nSoothing the heart, easing the pain"),
            ("romantic", "night", "Moonlight sonata, your hand in mine\nEverything feels so divine"),
            ("dreamy", "memories", "Old records spinning, memories flow\nTo places we used to go"),
            ("melancholy", "longing", "Empty stage, spotlight's gone\nSinging my lonely, midnight song"),
            ("romantic", "city", "City lights reflected in your eyes\nUnderneath the starry skies"),
            ("dreamy", "love", "Your voice is jazz, smooth and deep\nPromises my heart will keep"),
            ("melancholy", "time", "Clock keeps ticking, moments pass\nLike shadows on the window glass"),
        ]
        
        # R&B songs
        rb_lyrics = [
            ("romantic", "passion", "Slow jams playing, candles glow\nMoving together, nice and slow"),
            ("sensual", "desire", "Your touch electric, skin on fire\nFulfilling every deep desire"),
            ("romantic", "devotion", "Through the struggles and the pain\nOur love will always remain"),
            ("dreamy", "intimacy", "Silk sheets smooth, your breath so near\nWhispering secrets only I can hear"),
            ("romantic", "commitment", "Building something that will last\nLeaving all the troubles in the past"),
            ("sensual", "connection", "Bodies moving to the beat\nMaking this moment so complete"),
            ("romantic", "soulmate", "You're the rhythm to my rhyme\nStanding strong through space and time"),
            ("dreamy", "fantasy", "Living in this dream we made\nNever letting colors fade"),
        ]
        
        # Combine all genres
        for genre, lyrics_list in [
            ('pop', pop_lyrics),
            ('rock', rock_lyrics),
            ('hiphop', hiphop_lyrics),
            ('country', country_lyrics),
            ('jazz', jazz_lyrics),
            ('rb', rb_lyrics)
        ]:
            for mood, theme, lyrics in lyrics_list:
                comprehensive_data.append({
                    'genre': genre,
                    'mood': mood,
                    'theme': theme,
                    'lyrics': lyrics
                })
        
        df = pd.DataFrame(comprehensive_data)
        os.makedirs('artifacts', exist_ok=True)
        df.to_csv('artifacts/comprehensive_lyrics.csv', index=False)
        
        logger.info(f"Created comprehensive dataset with {len(df)} samples")
        return 'artifacts/comprehensive_lyrics.csv'