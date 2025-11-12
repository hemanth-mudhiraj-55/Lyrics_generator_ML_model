import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from logger import get_logger
from exception import CustomException
import sys
import os
from utils import save_object

logger = get_logger(__name__)

class DataTransformation:
    def __init__(self):
        self.genre_encoder = LabelEncoder()
        self.mood_encoder = LabelEncoder()
        self.theme_encoder = LabelEncoder()
        self.tfidf = TfidfVectorizer(max_features=500, stop_words='english', ngram_range=(1, 2))
    
    def initiate_data_transformation(self, data_path):
        try:
            # Load data
            df = pd.read_csv(data_path)
            logger.info(f"Data loaded for transformation. Shape: {df.shape}")
            
            # Encode categorical features
            df['genre_encoded'] = self.genre_encoder.fit_transform(df['genre'])
            df['mood_encoded'] = self.mood_encoder.fit_transform(df['mood'])
            df['theme_encoded'] = self.theme_encoder.fit_transform(df['theme'])
            
            # Transform lyrics using TF-IDF
            lyrics_tfidf = self.tfidf.fit_transform(df['lyrics']).toarray()
            
            # Combine features
            categorical_features = df[['genre_encoded', 'mood_encoded', 'theme_encoded']].values
            features = np.concatenate([categorical_features, lyrics_tfidf], axis=1)
            
            # Prepare target (lyrics text for generation training)
            target = df['lyrics'].values
            
            # Save transformers
            os.makedirs('artifacts/transformers', exist_ok=True)
            save_object('artifacts/transformers/genre_encoder.pkl', self.genre_encoder)
            save_object('artifacts/transformers/mood_encoder.pkl', self.mood_encoder)
            save_object('artifacts/transformers/theme_encoder.pkl', self.theme_encoder)
            save_object('artifacts/transformers/tfidf.pkl', self.tfidf)
            
            # Save the full dataset for text generation
            save_object('artifacts/lyrics_dataset.pkl', df)
            
            logger.info("Data transformation completed successfully")
            return features, target, df
            
        except Exception as e:
            logger.error(f"Error in data transformation: {e}")
            raise CustomException(e, sys)