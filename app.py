from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from PIL import Image
import io
import cv2
import numpy as np
from model_check import detect_defects

app = Flask(__name__)

# Allow CORS for all domains (you can restrict this if needed)
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})  # Allow requests from the frontend URL

@app.route('/upload', methods=['POST'])
def upload_image():
    # Check if the 'image' file is in the request
    if 'image' not in request.files:
        return jsonify({'error': 'No image file in the request'}), 400

    image_file = request.files['image']

    # Check if the file is of valid image type
    if not image_file or not image_file.filename.lower().endswith(('png', 'jpg', 'jpeg')):
        return jsonify({'error': 'Invalid image format. Supported formats: PNG, JPG, JPEG.'}), 400

    try:
        # Load the image from the request
        image = Image.open(image_file)

    except Exception as e:
        print(f"Error opening image: {e}")
        return jsonify({'error': 'Failed to open the image file. The file may be corrupted or in an unsupported format.'}), 400

    try:
        # Run defect detection
        processed_image, defects = detect_defects(image)  # This should return the processed image (with defects marked)

        if processed_image is None:
            return jsonify({'error': 'Defect detection failed, no image processed.'}), 500
        if defects is None:
            return jsonify({'error': 'No defects detected or an error occurred during defect detection.'}), 500

    except Exception as e:
        print(f"Error during defect detection: {e}")
        return jsonify({'error': 'Error during defect detection.'}), 500

    try:
        # Convert PIL image to numpy array (RGB) and then to OpenCV format
        processed_image = np.array(processed_image)

    except Exception as e:
        print(f"Error converting PIL image to numpy array: {e}")
        return jsonify({'error': 'Failed to convert the image for processing.'}), 500

    try:
        # Convert the image to JPEG format using OpenCV
        _, img_encoded = cv2.imencode('.jpg', processed_image)

        if not _:
            return jsonify({'error': 'Failed to encode image to JPEG format.'}), 500

    except Exception as e:
        print(f"Error encoding image to JPEG: {e}")
        return jsonify({'error': 'Failed to encode the image to JPEG.'}), 500

    try:
        # Return the processed image as a response
        return send_file(
            io.BytesIO(img_encoded.tobytes()),
            mimetype='image/jpeg',
            as_attachment=False
        )
    except Exception as e:
        print(f"Error sending the image response: {e}")
        return jsonify({'error': 'Failed to send the image response.'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # Ensure the app runs on 0.0.0.0 for external access



