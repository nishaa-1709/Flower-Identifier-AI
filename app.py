
import os
import gradio as gr
import tensorflow as tf
import numpy as np
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "flower_model.keras")
class_path = os.path.join(BASE_DIR, "class_names.json")

model = tf.keras.models.load_model(model_path)

with open(class_path, "r") as f:
    class_names = json.load(f)

THRESHOLD = 0.70

def predict_flower(image):
    if image is None:
        return {}, "Please upload an image."

    image = image.convert("RGB").resize((224, 224))
    image_array = np.array(image)
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)[0]

    results = {
        class_names[i]: float(predictions[i])
        for i in range(len(class_names))
    }

    best_index = int(np.argmax(predictions))
    confidence = float(predictions[best_index])

    if confidence >= THRESHOLD:
        message = (
            f"Best match: **{class_names[best_index]}** "
            f"({confidence:.1%} confidence)"
        )
    else:
        message = "Not sure. This image may not belong to the five recognised flower categories."

    return results, message

demo = gr.Interface(
    fn=predict_flower,
    inputs=gr.Image(type="pil", label="Upload a Flower Image"),
    outputs=[
        gr.Label(num_top_classes=3, label="Flower Predictions"),
        gr.Markdown()
    ],
    title="🌸 Flower Identifier AI",
    description="Identify Daisy, Dandelion, Rose, Sunflower and Tulip using AI."
)

demo.launch()
