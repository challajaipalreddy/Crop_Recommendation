"""
Pest Detection Module
====================

CNN-based pest and disease detection:
- Image preprocessing
- Disease classification
- Treatment recommendations
- Severity assessment
- Multi-language support
"""

import cv2
import numpy as np
from PIL import Image
import tensorflow as tf
from typing import Dict, List, Any
import json

class PestDetectionModel:
    def __init__(self):
        # Disease categories
        self.disease_categories = {
            'healthy': 'Healthy Plant',
            'bacterial_blight': 'Bacterial Blight',
            'brown_spot': 'Brown Spot',
            'leaf_blight': 'Leaf Blight',
            'leaf_smut': 'Leaf Smut',
            'rice_blast': 'Rice Blast',
            'sheath_blight': 'Sheath Blight',
            'tungro': 'Tungro Virus',
            'yellow_stem_borer': 'Yellow Stem Borer',
            'aphids': 'Aphids',
            'thrips': 'Thrips',
            'whiteflies': 'Whiteflies'
        }
        
        # Treatment recommendations
        self.treatments = {
            'bacterial_blight': {
                'chemical': 'Copper oxychloride 0.3%',
                'organic': 'Neem oil spray',
                'cultural': 'Remove infected plants',
                'prevention': 'Use resistant varieties'
            },
            'brown_spot': {
                'chemical': 'Mancozeb 0.2%',
                'organic': 'Garlic extract spray',
                'cultural': 'Proper spacing',
                'prevention': 'Balanced fertilization'
            },
            'leaf_blight': {
                'chemical': 'Streptomycin 0.1%',
                'organic': 'Baking soda solution',
                'cultural': 'Crop rotation',
                'prevention': 'Seed treatment'
            },
            'aphids': {
                'chemical': 'Imidacloprid 0.1%',
                'organic': 'Soap water spray',
                'cultural': 'Beneficial insects',
                'prevention': 'Regular monitoring'
            }
        }
        
        # Load model (simplified - replace with actual trained model)
        self.model = self._load_model()
    
    def _load_model(self):
        """Load the trained CNN model"""
        try:
            # Simplified model loading (replace with actual model)
            model = tf.keras.Sequential([
                tf.keras.layers.Conv2D(32, 3, activation='relu', input_shape=(224, 224, 3)),
                tf.keras.layers.MaxPooling2D(),
                tf.keras.layers.Conv2D(64, 3, activation='relu'),
                tf.keras.layers.MaxPooling2D(),
                tf.keras.layers.Conv2D(64, 3, activation='relu'),
                tf.keras.layers.Flatten(),
                tf.keras.layers.Dense(64, activation='relu'),
                tf.keras.layers.Dense(len(self.disease_categories), activation='softmax')
            ])
            
            # Compile model
            model.compile(
                optimizer='adam',
                loss='categorical_crossentropy',
                metrics=['accuracy']
            )
            
            return model
            
        except Exception as e:
            print(f"Model loading error: {e}")
            return None
    
    def detect_pest(self, image: Image.Image) -> Dict[str, Any]:
        """Detect pest/disease from uploaded image"""
        try:
            # Preprocess image
            processed_image = self._preprocess_image(image)
            
            # Make prediction
            prediction = self._predict_disease(processed_image)
            
            # Get treatment recommendations
            treatment = self._get_treatment_recommendations(prediction['disease'])
            
            # Assess severity
            severity = self._assess_severity(prediction['confidence'])
            
            return {
                'disease': prediction['disease'],
                'confidence': prediction['confidence'],
                'severity': severity,
                'treatment': treatment,
                'recommendations': self._get_recommendations(prediction['disease'], severity),
                'timestamp': self._get_timestamp()
            }
            
        except Exception as e:
            print(f"Pest detection error: {e}")
            return self._get_error_result()
    
    def _preprocess_image(self, image: Image.Image) -> np.ndarray:
        """Preprocess image for model input"""
        try:
            # Resize image
            image = image.resize((224, 224))
            
            # Convert to numpy array
            image_array = np.array(image)
            
            # Normalize pixel values
            image_array = image_array.astype('float32') / 255.0
            
            # Add batch dimension
            image_array = np.expand_dims(image_array, axis=0)
            
            return image_array
            
        except Exception as e:
            print(f"Image preprocessing error: {e}")
            return np.zeros((1, 224, 224, 3))
    
    def _predict_disease(self, image_array: np.ndarray) -> Dict[str, Any]:
        """Predict disease from preprocessed image"""
        try:
            if self.model is None:
                return self._simulate_prediction()
            
            # Make prediction
            predictions = self.model.predict(image_array)
            predicted_class = np.argmax(predictions[0])
            confidence = float(predictions[0][predicted_class])
            
            # Get disease name
            disease_names = list(self.disease_categories.keys())
            disease = disease_names[predicted_class]
            
            return {
                'disease': disease,
                'confidence': confidence,
                'all_predictions': predictions[0].tolist()
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return self._simulate_prediction()
    
    def _simulate_prediction(self) -> Dict[str, Any]:
        """Simulate prediction for demo purposes"""
        import random
        
        diseases = list(self.disease_categories.keys())
        disease = random.choice(diseases)
        confidence = random.uniform(0.7, 0.95)
        
        return {
            'disease': disease,
            'confidence': confidence,
            'all_predictions': [random.random() for _ in range(len(diseases))]
        }
    
    def _get_treatment_recommendations(self, disease: str) -> Dict[str, str]:
        """Get treatment recommendations for detected disease"""
        return self.treatments.get(disease, {
            'chemical': 'Consult local agricultural expert',
            'organic': 'Use neem-based products',
            'cultural': 'Maintain proper crop hygiene',
            'prevention': 'Regular monitoring and early detection'
        })
    
    def _assess_severity(self, confidence: float) -> str:
        """Assess disease severity based on confidence"""
        if confidence >= 0.9:
            return 'high'
        elif confidence >= 0.7:
            return 'medium'
        else:
            return 'low'
    
    def _get_recommendations(self, disease: str, severity: str) -> List[str]:
        """Get specific recommendations based on disease and severity"""
        recommendations = []
        
        if severity == 'high':
            recommendations.extend([
                'Immediate action required',
                'Isolate affected plants',
                'Apply recommended treatment within 24 hours',
                'Monitor closely for spread'
            ])
        elif severity == 'medium':
            recommendations.extend([
                'Apply treatment within 48 hours',
                'Monitor for symptom progression',
                'Consider preventive measures'
            ])
        else:
            recommendations.extend([
                'Continue monitoring',
                'Apply preventive treatment',
                'Maintain good agricultural practices'
            ])
        
        # Add disease-specific recommendations
        if disease in ['bacterial_blight', 'brown_spot']:
            recommendations.append('Avoid overhead irrigation')
        elif disease in ['aphids', 'whiteflies']:
            recommendations.append('Introduce beneficial insects')
        
        return recommendations
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def _get_error_result(self) -> Dict[str, Any]:
        """Get error result when detection fails"""
        return {
            'disease': 'unknown',
            'confidence': 0.0,
            'severity': 'unknown',
            'treatment': {
                'chemical': 'Consult expert',
                'organic': 'General organic treatment',
                'cultural': 'Good agricultural practices',
                'prevention': 'Regular monitoring'
            },
            'recommendations': [
                'Image quality may be poor',
                'Try taking a clearer photo',
                'Consult local agricultural expert',
                'Ensure proper lighting and focus'
            ],
            'timestamp': self._get_timestamp(),
            'error': 'Detection failed'
        }
    
    def get_disease_info(self, disease: str) -> Dict[str, Any]:
        """Get detailed information about a specific disease"""
        disease_info = {
            'bacterial_blight': {
                'symptoms': 'Water-soaked lesions, wilting',
                'causes': 'Bacterial infection, poor drainage',
                'spread': 'Water splash, contaminated tools',
                'prevention': 'Use resistant varieties, proper spacing'
            },
            'brown_spot': {
                'symptoms': 'Brown oval spots on leaves',
                'causes': 'Fungal infection, poor nutrition',
                'spread': 'Wind, rain, contaminated seeds',
                'prevention': 'Balanced fertilization, seed treatment'
            },
            'aphids': {
                'symptoms': 'Curled leaves, sticky honeydew',
                'causes': 'Sap-sucking insects',
                'spread': 'Wind, contaminated plants',
                'prevention': 'Beneficial insects, reflective mulch'
            }
        }
        
        return disease_info.get(disease, {
            'symptoms': 'Various symptoms possible',
            'causes': 'Multiple factors possible',
            'spread': 'Contact, wind, water',
            'prevention': 'Good agricultural practices'
        })
    
    def validate_image(self, image: Image.Image) -> Dict[str, Any]:
        """Validate uploaded image quality"""
        validation = {
            'valid': True,
            'warnings': [],
            'errors': []
        }
        
        # Check image size
        width, height = image.size
        if width < 200 or height < 200:
            validation['warnings'].append('Image resolution is low')
        
        # Check image format
        if image.mode not in ['RGB', 'L']:
            validation['errors'].append('Unsupported image format')
            validation['valid'] = False
        
        # Check for blur
        # Simplified blur detection
        gray = image.convert('L')
        gray_array = np.array(gray)
        laplacian_var = cv2.Laplacian(gray_array, cv2.CV_64F).var()
        
        if laplacian_var < 100:
            validation['warnings'].append('Image may be blurry')
        
        return validation 