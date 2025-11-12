from components.data_ingestion import DataIngestion
from components.data_transformation import DataTransformation
from components.model_training import ModelTrainer
from components.text_generation import TextGenerator
from logger import get_logger
from utils import save_object

logger = get_logger(__name__)

class TrainPipeline:
    def __init__(self):
        pass
    
    def run_pipeline(self):
        try:
            logger.info("Starting enhanced training pipeline...")
            
            # Data Ingestion
            data_ingestion = DataIngestion()
            data_path = data_ingestion.initiate_data_ingestion()
            
            # Data Transformation
            data_transformation = DataTransformation()
            features, target, df = data_transformation.initiate_data_transformation(data_path)
            
            # Model Training
            model_trainer = ModelTrainer()
            model_path, accuracy = model_trainer.initiate_model_training(features, target, df)
            
            # Initialize and save text generator
            text_generator = TextGenerator()
            save_object('artifacts/text_generator.pkl', text_generator)
            
            logger.info(f"Training pipeline completed successfully with accuracy: {accuracy}")
            return model_path, accuracy
            
        except Exception as e:
            logger.error(f"Error in training pipeline: {e}")
            raise e