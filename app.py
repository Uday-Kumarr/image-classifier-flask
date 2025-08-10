# app.py

import os
from flask import Flask, request, render_template, jsonify
from PIL import Image
import numpy as np
import tensorflow as tf

# Load the pre-trained MobileNetV2 model
# This model is trained on the ImageNet dataset and can classify 1000 different object categories
model = tf.keras.applications.MobileNetV2(weights="imagenet")

app = Flask(__name__)

# Function to preprocess the image for the model
def preprocess_image(image):
    # Resize the image to the size expected by MobileNetV2 (224x224)
    image = image.resize((224, 224))
    # Convert the image to a numpy array
    image_array = np.asarray(image)
    # Expand dimensions to match the model's input shape (1, 224, 224, 3)
    image_array = np.expand_dims(image_array, axis=0)
    # Preprocess the image for the model (scales pixel values)
    processed_image = tf.keras.applications.mobilenet_v2.preprocess_input(image_array)
    return processed_image

@app.route('/', methods=['GET'])
def index():
    # Render the main page
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        # Open the image file
        img = Image.open(file.stream).convert('RGB')
        
        # Preprocess the image
        processed_img = preprocess_image(img)
        
        # Make a prediction
        predictions = model.predict(processed_img)
        
        # Decode the predictions to human-readable labels
        decoded_predictions = tf.keras.applications.mobilenet_v2.decode_predictions(predictions, top=1)[0]
        
        # Get the top prediction
        top_prediction = decoded_predictions[0]
        class_name = top_prediction[1].replace('_', ' ') # Replace underscores with spaces
        confidence = float(top_prediction[2])

        # Return the result as JSON
        return jsonify({
            'prediction': class_name.title(),
            'confidence': f'{confidence:.2%}' # Format as percentage
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)