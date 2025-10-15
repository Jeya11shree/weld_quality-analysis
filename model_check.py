import torch
from PIL import Image, ImageDraw, ImageFont
import numpy as np

# Load the YOLO model
def load_model(model_path=r'D:\\Atsuya_technologies\\weld_main\\best.pt'):
    try:
        # Load YOLOv8 model
        from ultralytics import YOLO
        model = YOLO(model_path)  # Load your trained YOLOv8 model
        print("Model loaded successfully.")
        return model
    except Exception as e:
        print(f"Error loading YOLO model: {e}")
        raise RuntimeError(f"Error loading YOLO model: {e}")

# Detect defects in the image using the YOLO model
def detect_defects(image):
    try:
        model = load_model()  # Load the model

        # Convert PIL image to numpy array (RGB)
        image_np = np.array(image.convert('RGB'))

        # Perform inference on the image

    
        results = model(image_np)  # YOLO processes numpy array (BGR)

        # Extract results and draw bounding boxes
        defects = []
        annotated_image = image.copy()
        draw = ImageDraw.Draw(annotated_image)
        font = ImageFont.truetype('arial.ttf', 50)  # Set the font size to 50

        for result in results[0].boxes.data.tolist():  # Iterate over detected objects
            x_min, y_min, x_max, y_max, conf, class_id = result

            # Get class label from model
            class_label = model.names[int(class_id)]
            defects.append({
                'class': class_label,
                'confidence': conf,
                'coordinates': {
                    'x_min': x_min,
                    'y_min': y_min,
                    'x_max': x_max,
                    'y_max': y_max
                }
            })

            # Draw bounding box
            draw.rectangle([x_min, y_min, x_max, y_max], outline="red", width=5)

            # Text to be displayed
            text = f"{class_label} {conf:.2f}"

            # Calculate the text bounding box (the space the text will occupy)
            text_bbox = draw.textbbox((x_min, y_min - 10), text, font=font)

            # Calculate the height of the text box
            text_height = text_bbox[3] - text_bbox[1]

            # If the text is too large and overlaps with the bounding box, adjust the position
            if y_min - text_height - 10 < 0:
                # If there's not enough space above the bounding box, move the text below the bounding box
                draw.text((x_min, y_max + 10), text, fill="blue", font=font)
            else:
                # Otherwise, place it above the bounding box
                draw.text((x_min, y_min - text_height - 10), text, fill="blue", font=font)

        return annotated_image, defects

    except Exception as e:
        print(f"Error during defect detection: {e}")
        raise RuntimeError(f"Error during defect detection: {e}")



#2nd
'''
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import torch

# Load the YOLO model
def load_model(model_path=r'D:\Atsuya_technologies\weld_main\best.pt'):
    try:
        # Load YOLOv8 model
        from ultralytics import YOLO
        model = YOLO(model_path)  # Load your trained YOLOv8 model
        print("Model loaded successfully.")
        return model
    except Exception as e:
        print(f"Error loading YOLO model: {e}")
        raise RuntimeError(f"Error loading YOLO model: {e}")

# Detect defects in the image using the YOLO model
def detect_defects(image):
    try:
        model = load_model()  # Load the model

        # Convert PIL image to numpy array (RGB)
        image_np = np.array(image.convert('RGB'))

        # Perform inference on the image
        results = model(image_np)  # YOLO processes numpy array (BGR)

        # Extract results and draw bounding boxes
        defects = []
        annotated_image = image.copy()
        draw = ImageDraw.Draw(annotated_image)

        # Load a custom font with a larger size (adjust the font path and size as needed)
        try:
            font = ImageFont.truetype("arial.ttf", 50)  # You can change "arial.ttf" to any available font
        except IOError:
            font = ImageFont.load_default()  # Fallback to default if custom font is not found

        for result in results[0].boxes.data.tolist():  # Iterate over detected objects
            x_min, y_min, x_max, y_max, conf, class_id = result

            # Get class label from model
            class_label = model.names[int(class_id)]
            defects.append({
                'class': class_label,
                'confidence': conf,
                'coordinates': {
                    'x_min': x_min,
                    'y_min': y_min,
                    'x_max': x_max,
                    'y_max': y_max
                }
            })

            # Draw bounding box
            draw.rectangle([x_min, y_min, x_max, y_max], outline="blue", width=5)

            # Draw the label with increased font size
            label_text = f"{class_label} {conf:.2f}"
            draw.text((x_min, y_min - 10), label_text, fill="red", font=font)

        return annotated_image, defects

    except Exception as e:
        print(f"Error during defect detection: {e}")
        raise RuntimeError(f"Error during defect detection: {e}")

'''

