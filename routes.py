import os
from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model

# Blueprint setup
main = Blueprint('main', __name__)

# Load model
MODEL_PATH = 'models/transfer_resnet50_model.h5'
model = load_model(MODEL_PATH)

# Kategori
class_names = ['Cardboard', 'Glass', 'Metal', 'Paper', 'Plastic', 'Food', 'Textile', 'Vegetation', 'Trash']

# Upload folder
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'image' not in request.files:
            return 'No image uploaded', 400

        file = request.files['image']
        if file.filename == '':
            return 'No selected file', 400

        # Simpan file upload
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        # Proses prediksi
        img = Image.open(filepath).convert('RGB')
        img = img.resize((384, 384))  # sesuaikan dengan input model
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        predictions = model.predict(img_array)
        pred_index = np.argmax(predictions)
        label = class_names[pred_index]
        prob = round(100 * float(np.max(predictions)), 2)

        return render_template('result.html', label=label, prob=prob, image_file=filepath)

    return render_template('upload.html')

@main.route('/result')
def result():
    return render_template('result.html')
