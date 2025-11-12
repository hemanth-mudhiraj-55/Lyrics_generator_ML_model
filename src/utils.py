import pickle
import os
import requests
import pandas as pd
from logger import get_logger

logger = get_logger(__name__)

def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)
        
        with open(file_path, "wb") as file_obj:
            pickle.dump(obj, file_obj)
        logger.info(f"Object saved successfully at {file_path}")
            
    except Exception as e:
        logger.error(f"Error in saving object: {e}")
        raise e

def load_object(file_path):
    try:
        with open(file_path, "rb") as file_obj:
            logger.info(f"Object loaded successfully from {file_path}")
            return pickle.load(file_obj)
    except Exception as e:
        logger.error(f"Error in loading object: {e}")
        raise e

def download_dataset(url, save_path):
    """Download dataset from URL"""
    try:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        logger.info(f"Dataset downloaded successfully to {save_path}")
        return save_path
    except Exception as e:
        logger.error(f"Error downloading dataset: {e}")
        raise e