from flask import Flask, request, render_template, jsonify, send_from_directory
import cv2 as cv
import numpy as np
import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import tf_keras as keras
import os
from werkzeug.utils import secure_filename
import logging
from disease_info import DISEASE_DATABASE, get_disease_info, get_all_diseases, get_diseases_by_plant, get_disease_slug

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

label_name = ['Apple scab', 'Apple Black rot', 'Apple Cedar apple rust', 'Apple healthy', 'Cherry Powdery mildew',
              'Cherry healthy', 'Corn Cercospora leaf spot Gray leaf spot', 'Corn Common rust', 'Corn Northern Leaf Blight', 'Corn healthy',
              'Grape Black rot', 'Grape Esca', 'Grape Leaf blight', 'Grape healthy', 'Peach Bacterial spot', 'Peach healthy',
              'Pepper bell Bacterial spot', 'Pepper bell healthy', 'Potato Early blight', 'Potato Late blight', 'Potato healthy',
              'Strawberry Leaf scorch', 'Strawberry healthy', 'Tomato Bacterial spot', 'Tomato Early blight', 'Tomato Late blight',
              'Tomato Leaf Mold', 'Tomato Septoria leaf spot', 'Tomato Spider mites', 'Tomato Target Spot',
              'Tomato Yellow Leaf Curl Virus', 'Tomato mosaic virus', 'Tomato healthy']

try:
    # Load the model
    model = keras.models.load_model('Training/model/Leaf Deases(96,88).h5')
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Error loading model: {str(e)}")
    model = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/features')
def features():
    return render_template('features.html')

@app.route('/detect')
def detect():
    return render_template('detect.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/diseases')
def diseases():
    # Get all unique plant types
    plants = list(set([info['plant'] for info in DISEASE_DATABASE.values()]))
    plants.sort()
    return render_template('diseases.html', diseases=DISEASE_DATABASE, plants=plants)

@app.route('/disease/<disease_slug>')
def disease_detail(disease_slug):
    # Find disease by slug
    disease_name = None
    for name in DISEASE_DATABASE.keys():
        if get_disease_slug(name) == disease_slug:
            disease_name = name
            break
    
    if disease_name:
        disease_info = DISEASE_DATABASE[disease_name]
        return render_template('disease_detail.html', disease_name=disease_name, disease=disease_info)
    else:
        return render_template('404.html'), 404

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded. Please check server logs.'}), 500

    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload a JPG, JPEG, or PNG file.'}), 400
    
    # try:
        # Save the file
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
        
        # Process the image
    img = cv.imread(filepath)
    if img is None:
        raise ValueError("Could not read the image file")
            
    normalized_image = np.expand_dims(cv.resize(cv.cvtColor(img, cv.COLOR_BGR2RGB), (150, 150)), axis=0)
    predictions = model.predict(normalized_image)
    confidence = float(predictions[0][np.argmax(predictions)] * 100)
    prediction = label_name[np.argmax(predictions)]
        
    result = {
        'success': confidence >= 80,
        'prediction': prediction,
        'confidence': confidence,
        'image_path': os.path.join('uploads', filename)
    }
        
    logger.info(f"Prediction made: {prediction} with confidence: {confidence}%")
    return jsonify(result)
    
    # except Exception as e:
    #     logger.error(f"Error during prediction: {str(e)}")
    #     return jsonify({'error': 'An error occurred while processing the image'}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'File is too large. Maximum size is 16MB'}), 413

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'An internal server error occurred'}), 500

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Resource not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)