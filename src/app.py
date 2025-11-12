from flask import Flask, render_template, request, jsonify
from pipelines.predict_pipeline import PredictPipeline
from logger import get_logger
import os

app = Flask(__name__)
logger = get_logger(__name__)

# Initialize predict pipeline
try:
    predict_pipeline = PredictPipeline()
    logger.info("Predict pipeline initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize predict pipeline: {e}")
    predict_pipeline = None

@app.route('/', methods=['GET', 'POST'])
def home():
    lyrics = None
    error = None
    
    if request.method == 'POST':
        try:
            genre = request.form['genre']
            mood = request.form['mood']
            theme = request.form['theme']
            
            logger.info(f"Received request - Genre: {genre}, Mood: {mood}, Theme: {theme}")
            
            if predict_pipeline:
                lyrics = predict_pipeline.predict(genre, mood, theme)
                logger.info("New lyrics generated successfully")
            else:
                error = "Model not loaded. Please train the model first."
                
        except Exception as e:
            error = f"Error generating lyrics: {str(e)}"
            logger.error(f"Error in home route: {e}")
    
    return render_template('index.html', lyrics=lyrics, error=error)

@app.route('/api/generate', methods=['POST'])
def api_generate():
    """API endpoint for lyrics generation"""
    try:
        data = request.get_json()
        genre = data.get('genre', 'pop')
        mood = data.get('mood', 'happy')
        theme = data.get('theme', 'love')
        
        if predict_pipeline:
            lyrics = predict_pipeline.predict(genre, mood, theme)
            return jsonify({
                'success': True,
                'lyrics': lyrics,
                'genre': genre,
                'mood': mood,
                'theme': theme
            })
        else:
            return jsonify({'success': False, 'error': 'Model not loaded'})
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/train', methods=['GET'])
def train_model():
    try:
        from pipelines.train_pipeline import TrainPipeline
        train_pipeline = TrainPipeline()
        model_path, accuracy = train_pipeline.run_pipeline()
        return f"Model trained successfully! Accuracy: {accuracy:.2f}"
    except Exception as e:
        return f"Error training model: {str(e)}"

if __name__ == '__main__':
    # Create artifacts directory if it doesn't exist
    os.makedirs('artifacts', exist_ok=True)
    os.makedirs('artifacts/transformers', exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5001)