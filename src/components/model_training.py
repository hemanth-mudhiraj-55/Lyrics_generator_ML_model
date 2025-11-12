import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import accuracy_score
from logger import get_logger
from exception import CustomException
import sys
import os
from utils import save_object
import random

logger = get_logger(__name__)

class ModelTrainer:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.knn_model = NearestNeighbors(n_neighbors=5, metric='cosine')
    
    def initiate_model_training(self, features, target, df):
        try:
            # Create labels for classification
            labels = np.arange(len(target))
            
            # Train-test split
            from sklearn.model_selection import train_test_split
            X_train, X_test, y_train, y_test = train_test_split(
                features, labels, test_size=0.2, random_state=42
            )
            
            logger.info("Training classification model...")
            self.model.fit(X_train, y_train)
            
            # Train KNN for similarity-based retrieval
            logger.info("Training KNN model for similarity search...")
            self.knn_model.fit(features)
            
            # Predictions
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            logger.info(f"Model accuracy: {accuracy}")
            
            # Save models
            model_path = 'artifacts/model.pkl'
            knn_path = 'artifacts/knn_model.pkl'
            
            save_object(model_path, self.model)
            save_object(knn_path, self.knn_model)
            
            logger.info("Model training completed successfully")
            return model_path, accuracy
            
        except Exception as e:
            logger.error(f"Error in model training: {e}")
            raise CustomException(e, sys)