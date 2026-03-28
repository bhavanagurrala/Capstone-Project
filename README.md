# PlantPulse AI - Advanced Plant Disease Detection System

![Demo](Media/website.gif)

**PlantPulse AI** is a state-of-the-art plant disease detection platform powered by deep learning and computer vision. Check the pulse of your plants with instant, accurate diagnosis of 33 different plant diseases across 9 crop species. Built for farmers, agronomists, and agricultural enthusiasts with a modern interface featuring glassmorphism design and vibrant green gradients.

## 🌟 Key Features

- 🧠 **Advanced AI Technology**: Powered by Convolutional Neural Networks (CNN) and transfer learning
- 🎯 **96% Accuracy**: Industry-leading disease classification accuracy
- ⚡ **Real-time Analysis**: Get instant results in under 3 seconds
- 📱 **Fully Responsive**: Beautiful experience on desktop, tablet, and mobile devices
- 🎨 **Modern UI/UX**: Glassmorphism effects, smooth animations, and intuitive navigation
- 🖼️ **Drag & Drop Upload**: Easy-to-use image upload with preview
- 📚 **Comprehensive Disease Database**: Searchable catalog with detailed information
- 💊 **Treatment Recommendations**: Detailed symptoms, causes, treatments, and prevention methods
- 📊 **Confidence Scores**: Transparent AI predictions with probability scores
- 🌍 **Multi-page Architecture**: Dedicated pages for features, detection, diseases, about, and contact
- 📈 **User Dashboard**: Track scan history and manage your profile

## 🌿 Supported Plants

- 🍎 Apple
- 🍒 Cherry  
- 🌽 Corn
- 🍇 Grape
- 🍑 Peach
- 🌶️ Pepper
- 🥔 Potato
- 🍓 Strawberry
- 🍅 Tomato

## � Dataset

The PlantPulse AI model is trained on a comprehensive dataset of healthy and diseased plant leaves. You can download the dataset to explore the data or train your own models.

[**Download Plant Disease Dataset**](https://drive.google.com/file/d/10aZuSs0q6ELCyEBNv_XAlT9lLYiXq4j_/view?usp=sharing)


## �🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3 (with Glassmorphism), JavaScript (ES6+)
- **AI/ML**: TensorFlow/Keras, Deep Learning CNNs
- **Image Processing**: OpenCV, NumPy
- **UI Framework**: Bootstrap 5
- **Fonts**: Google Fonts (Inter, Poppins)
- **Animations**: AOS (Animate On Scroll)
- **Icons**: Font Awesome 6

## Installation

1. Extract the repository:
```bash
Extract the download Zip file
cd leaf-diseases-detect
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Use the application:
   - Upload a leaf image using the drag & drop interface or file browser
   - Wait for the AI model to analyze the image
   - View the detection results with confidence scores

## Model Details

The leaf disease detection model is built using deep learning techniques and transfer learning. Key features include:

- Pre-trained on a comprehensive dataset of plant leaf images
- Supports 33 different types of leaf diseases
- Provides confidence scores for predictions
- Optimized for real-time inference

## Development

To contribute to the project:

1. Fork the repository
2. Create a new branch for your feature
3. Make your changes
4. Submit a pull request

## API Documentation

The application provides a REST API endpoint for disease detection:

### POST /predict

Upload an image for disease detection.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (image file)

**Response:**
```json
{
    "success": true,
    "prediction": "Disease Name",
    "confidence": 95.5,
    "image_path": "path/to/image"
}
```

## Best Practices for Image Upload

For optimal results:
- Use clear, well-lit images
- Focus on a single leaf
- Ensure the leaf fills most of the frame
- Use supported file formats (JPG, JPEG, PNG)
- Keep file size under 16MB

