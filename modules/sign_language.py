"""
Sign Language Processor Module
=============================

Handles sign language input via webcam:
- Hand gesture recognition
- Gesture to text conversion
- Parameter value mapping
- Real-time processing
- Accessibility features
"""

import cv2
import numpy as np
from typing import Dict, List, Any
import mediapipe as mp
import json

class SignLanguageProcessor:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        
        # Gesture mappings
        self.gesture_mappings = {
            'pinch': 'increase',
            'fist': 'decrease',
            'open_palm': 'next_parameter',
            'thumb_up': 'confirm',
            'point': 'select',
            'two_fingers': 'switch_mode'
        }
        
        # Parameter ranges for validation
        self.parameter_ranges = {
            'Nitrogen': {'min': 0, 'max': 200, 'step': 1.0},
            'Phosporus': {'min': 5, 'max': 145, 'step': 1.0},
            'Potassium': {'min': 5, 'max': 205, 'step': 1.0},
            'Temperature': {'min': 8.8, 'max': 43.7, 'step': 0.5},
            'Humidity': {'min': 14.3, 'max': 100, 'step': 1.0},
            'Ph': {'min': 3.5, 'max': 10, 'step': 0.1},
            'Rainfall': {'min': 20.2, 'max': 300, 'step': 1.0}
        }
    
    def process_gestures(self, gesture_data: Dict[str, Any]) -> Dict[str, float]:
        """Process sign language gestures and convert to parameter values"""
        try:
            processed_values = {}
            
            # Extract gesture information
            gesture_type = gesture_data.get('gesture_type', '')
            current_parameter = gesture_data.get('current_parameter', 'Nitrogen')
            current_value = gesture_data.get('current_value', 0)
            
            # Map gesture to action
            action = self.gesture_mappings.get(gesture_type, 'no_action')
            
            # Apply action to parameter
            if action == 'increase':
                new_value = self._increase_parameter(current_parameter, current_value)
                processed_values[current_parameter] = new_value
            elif action == 'decrease':
                new_value = self._decrease_parameter(current_parameter, current_value)
                processed_values[current_parameter] = new_value
            elif action == 'next_parameter':
                next_param = self._get_next_parameter(current_parameter)
                processed_values['active_parameter'] = next_param
            elif action == 'confirm':
                processed_values['confirmed'] = True
            elif action == 'select':
                processed_values['selected'] = True
            
            return processed_values
            
        except Exception as e:
            print(f"Gesture processing error: {e}")
            return {}
    
    def _increase_parameter(self, parameter: str, current_value: float) -> float:
        """Increase parameter value within valid range"""
        if parameter in self.parameter_ranges:
            step = self.parameter_ranges[parameter]['step']
            max_val = self.parameter_ranges[parameter]['max']
            new_value = min(current_value + step, max_val)
            return new_value
        return current_value
    
    def _decrease_parameter(self, parameter: str, current_value: float) -> float:
        """Decrease parameter value within valid range"""
        if parameter in self.parameter_ranges:
            step = self.parameter_ranges[parameter]['step']
            min_val = self.parameter_ranges[parameter]['min']
            new_value = max(current_value - step, min_val)
            return new_value
        return current_value
    
    def _get_next_parameter(self, current_parameter: str) -> str:
        """Get next parameter in sequence"""
        parameters = list(self.parameter_ranges.keys())
        try:
            current_index = parameters.index(current_parameter)
            next_index = (current_index + 1) % len(parameters)
            return parameters[next_index]
        except ValueError:
            return 'Nitrogen'
    
    def detect_hand_landmarks(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """Detect hand landmarks in image"""
        try:
            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Process image
            results = self.hands.process(rgb_image)
            
            landmarks_list = []
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    landmarks = []
                    for landmark in hand_landmarks.landmark:
                        landmarks.append({
                            'x': landmark.x,
                            'y': landmark.y,
                            'z': landmark.z
                        })
                    landmarks_list.append(landmarks)
            
            return landmarks_list
            
        except Exception as e:
            print(f"Landmark detection error: {e}")
            return []
    
    def classify_gesture(self, landmarks: List[Dict[str, float]]) -> str:
        """Classify hand gesture based on landmarks"""
        try:
            if not landmarks or len(landmarks) < 21:
                return 'unknown'
            
            # Extract key points
            thumb_tip = landmarks[4]
            index_tip = landmarks[8]
            middle_tip = landmarks[12]
            ring_tip = landmarks[16]
            pinky_tip = landmarks[20]
            wrist = landmarks[0]
            
            # Calculate distances
            pinch_distance = self._calculate_distance(thumb_tip, index_tip)
            spread_distance = self._calculate_distance(index_tip, middle_tip)
            
            # Count extended fingers
            extended_fingers = self._count_extended_fingers(landmarks, wrist)
            
            # Classify gesture
            if pinch_distance < 0.05:
                return 'pinch'
            elif extended_fingers == 0:
                return 'fist'
            elif extended_fingers >= 4:
                return 'open_palm'
            elif extended_fingers == 1 and self._is_thumb_extended(landmarks):
                return 'thumb_up'
            elif extended_fingers == 1:
                return 'point'
            elif extended_fingers == 2:
                return 'two_fingers'
            else:
                return 'unknown'
                
        except Exception as e:
            print(f"Gesture classification error: {e}")
            return 'unknown'
    
    def _calculate_distance(self, point1: Dict[str, float], point2: Dict[str, float]) -> float:
        """Calculate Euclidean distance between two points"""
        return np.sqrt((point1['x'] - point2['x'])**2 + (point1['y'] - point2['y'])**2)
    
    def _count_extended_fingers(self, landmarks: List[Dict[str, float]], wrist: Dict[str, float]) -> int:
        """Count number of extended fingers"""
        finger_tips = [8, 12, 16, 20]  # Index, middle, ring, pinky
        extended_count = 0
        
        for tip_index in finger_tips:
            tip = landmarks[tip_index]
            pip = landmarks[tip_index - 1]  # PIP joint
            
            # Finger is extended if tip is above PIP joint
            if tip['y'] < pip['y']:
                extended_count += 1
        
        return extended_count
    
    def _is_thumb_extended(self, landmarks: List[Dict[str, float]]) -> bool:
        """Check if thumb is extended"""
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        
        return thumb_tip['y'] < thumb_ip['y']
    
    def get_gesture_feedback(self, gesture: str) -> Dict[str, Any]:
        """Get feedback for detected gesture"""
        feedback = {
            'gesture': gesture,
            'action': self.gesture_mappings.get(gesture, 'no_action'),
            'confidence': 0.8,
            'message': f"Detected: {gesture}"
        }
        
        return feedback
    
    def validate_parameter_values(self, values: Dict[str, float]) -> Dict[str, Any]:
        """Validate parameter values within acceptable ranges"""
        validation_result = {
            'valid': True,
            'errors': [],
            'warnings': []
        }
        
        for param, value in values.items():
            if param in self.parameter_ranges:
                min_val = self.parameter_ranges[param]['min']
                max_val = self.parameter_ranges[param]['max']
                
                if value < min_val or value > max_val:
                    validation_result['valid'] = False
                    validation_result['errors'].append(
                        f"{param}: Value {value} is outside range [{min_val}, {max_val}]"
                    )
                elif value < min_val * 1.1 or value > max_val * 0.9:
                    validation_result['warnings'].append(
                        f"{param}: Value {value} is near the limit"
                    )
        
        return validation_result 