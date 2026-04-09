import os
import base64
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from ultralytics import YOLO

app = Flask(__name__)

# Load your trained YOLO model (ensure best.pt is in the same directory)
model = YOLO('best.pt')

@app.route('/')
def index():
    # Render the main GUI
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'})
    
    file = request.files['image']
    
    # Read image from the request
    img_bytes = file.read()
    nparr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Run YOLO inference
    results = model(img)
    
    # Extract detection statistics
    detections_count = {}
    names = model.names
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        class_name = names[class_id]
        detections_count[class_name] = detections_count.get(class_name, 0) + 1

    # Draw bounding boxes on the image
    res_img = results[0].plot()
    
    # Convert image to Base64 to send it back to the frontend without saving to disk
    _, buffer = cv2.imencode('.jpg', res_img)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    
    # Return the processed image and stats
    return jsonify({
        'image': f"data:image/jpeg;base64,{img_base64}",
        'stats': detections_count
    })

if __name__ == '__main__':
    # Run the server
    app.run(host='0.0.0.0', port=5000, debug=True)