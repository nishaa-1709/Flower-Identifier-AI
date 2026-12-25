
# Model Card: Flower Identifier AI

## 1. Model Details
- Project Name: Flower Identifier AI
- Model: MobileNetV2
- Technique: Transfer Learning and Fine-Tuning
- Input Image Size: 224 x 224 pixels
- Output Classes: 5
- Date: 25 December 2026

## 2. Intended Use
This model is designed to identify five common flower types from images:
- Daisy
- Dandelion
- Rose
- Sunflower
- Tulip

It is developed as a student learning project and proof of concept for image classification.

## 3. Not Intended For
- Identifying every type of plant or flower.
- Deciding whether a plant is safe to eat or touch.
- Medical, health, or safety-related decisions.
- Professional botanical identification.

## 4. Training Data
- Dataset: TensorFlow Flowers
- Total Images: 3,670
- Licence: Creative Commons Attribution 2.0 (CC BY 2.0)
- Training Images: 2,569
- Validation Images: 550
- Testing Images: 551
- Image Size: 224 x 224 pixels

## 5. Model Performance
- Test Accuracy: 90.20%
- Test Loss: 0.2674
- Confidence Threshold: 70%
- Images Covered at 70% Threshold: 90.0%
- Accuracy on Covered Images: 94.8%

### Per-Class Recall
- Daisy: 94%
- Dandelion: 90%
- Rose: 85%
- Sunflower: 90%
- Tulip: 92%

## 6. Known Limitations
- The model recognises only five flower categories.
- It may make incorrect predictions for unclear or unusual images.
- It may struggle with different lighting, backgrounds, and image quality.
- The confidence threshold does not guarantee that an uploaded image is a flower.
- The model should not be used for safety-related plant identification.

## 7. Ethical Considerations
- The dataset uses photos licensed under CC BY 2.0.
- Photographer credits should be respected when redistributing dataset photos.
- Users should avoid uploading private or sensitive images.
- Predictions should be treated as suggestions, not guaranteed results.

## 8. Conclusion
The Flower Identifier AI achieved 90.20% test accuracy using MobileNetV2 transfer learning. It demonstrates how deep learning can be used for flower image classification while also showing the importance of understanding model limitations.
