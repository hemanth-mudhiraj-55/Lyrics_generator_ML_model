from pipelines.train_pipeline import TrainPipeline
from logger import get_logger

logger = get_logger(__name__)

if __name__ == "__main__":
    try:
        # Run training pipeline
        logger.info("Starting enhanced training pipeline...")
        train_pipeline = TrainPipeline()
        model_path, accuracy = train_pipeline.run_pipeline()
        
        logger.info(f"Training completed! Model saved at: {model_path}")
        logger.info(f"Model accuracy: {accuracy:.2f}")
        
        print(f"\n🎵 Enhanced Training Completed Successfully! 🎵")
        print(f"📁 Model saved at: {model_path}")
        print(f"🎯 Accuracy: {accuracy:.2f}")
        print(f"✨ Text generator ready for creative lyrics generation!")
        print(f"🆕 Every request will generate NEW unique lyrics!")
        print(f"\nTo start the web application, run: python app.py")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        print(f"Error: {e}")