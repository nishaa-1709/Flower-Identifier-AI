
# Flower Identifier AI

## About the Project
Flower Identifier AI is an image classification project that uses deep learning to identify five types of flowers from uploaded images.

The model uses MobileNetV2 with transfer learning and fine-tuning.

## Flower Categories
1. Daisy
2. Dandelion
3. Rose
4. Sunflower
5. Tulip

## Technologies Used
- Python
- TensorFlow and Keras
- MobileNetV2
- NumPy
- Matplotlib
- Scikit-learn
- Gradio
- Google Colab

## Dataset
The project uses the TensorFlow Flowers dataset containing 3,670 images.

Dataset source:
http://download.tensorflow.org/example_images/flower_photos.tgz

Licence: Creative Commons Attribution 2.0 (CC BY 2.0).

## Model Performance
- Test Accuracy: 90.20%
- Test Loss: 0.2674
- Confidence Threshold: 70%
- Accuracy on covered test images: 94.8%
- Test images covered at this threshold: 90.0%

## Project Files
- `flowers_classifier.ipynb` – Model training and evaluation
- `flower_model.keras` – Trained MobileNetV2 model
- `flower_cnn_model.keras` – CNN baseline model
- `class_names.json` – Flower class names
- `app.py` – Gradio application
- `requirements.txt` – Required libraries
- `MODEL_CARD.md` – Model details and limitations
- `confusion_matrix.png` – Model evaluation

## How to Run
1. Install the required libraries:

   `pip install -r requirements.txt`

2. Keep `app.py`, `flower_model.keras`, and `class_names.json` in the same folder.

3. Run the application:

   `python app.py`

## Limitations
The model recognises only five flower categories. It may give incorrect predictions for unclear images or images outside these categories.

It should not be used for deciding whether a plant is safe to eat or touch.

## Author
Student Project – Flower Identifier AI
