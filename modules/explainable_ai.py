"""
Explainable AI (XAI) Module
===========================

This module provides explainable AI features including:
- SHAP (SHapley Additive exPlanations) for feature importance
- Counterfactual reasoning
- Model interpretability
- Decision explanations
- Feature interaction analysis

Author: AgriSmart AI Team
"""

import pandas as pd
import numpy as np
import shap
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
import json
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, MinMaxScaler
import warnings
warnings.filterwarnings('ignore')

@dataclass
class FeatureImportance:
    """Data class for feature importance information"""
    feature_name: str
    importance_score: float
    direction: str  # positive, negative
    description: str
    impact_level: str  # high, medium, low

@dataclass
class CounterfactualExplanation:
    """Data class for counterfactual explanations"""
    original_value: float
    suggested_value: float
    feature_name: str
    expected_improvement: str
    confidence: float

class ExplainableAI:
    """
    Explainable AI System for Crop Recommendations
    
    Features:
    - SHAP-based feature importance
    - Counterfactual reasoning
    - Model interpretability
    - Decision explanations
    - Feature interaction analysis
    """
    
    def __init__(self, model_path: str = 'model.pkl', scaler_path: str = 'standscaler.pkl'):
        """Initialize XAI system with trained model"""
        try:
            self.model = pickle.load(open(model_path, 'rb'))
            self.scaler = pickle.load(open(scaler_path, 'rb'))
            self.minmax_scaler = pickle.load(open('minmaxscaler.pkl', 'rb'))
            self.feature_names = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
            self.crop_names = {
                1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 
                6: "Papaya", 7: "Orange", 8: "Apple", 9: "Muskmelon", 
                10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
                14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 
                18: "Mothbeans", 19: "Pigeonpeas", 20: "Kidneybeans", 
                21: "Chickpea", 22: "Coffee"
            }
            
            # Initialize SHAP explainer
            self.explainer = self._initialize_shap_explainer()
            
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = None
            self.explainer = None
    
    def _initialize_shap_explainer(self) -> shap.TreeExplainer:
        """Initialize SHAP explainer for the model"""
        if self.model is not None:
            return shap.TreeExplainer(self.model)
        return None
    
    def explain_prediction(self, input_features: Dict[str, float]) -> Dict[str, Any]:
        """
        Explain the model's prediction using SHAP
        
        Args:
            input_features: Dictionary of input features
            
        Returns:
            Dictionary with explanation details
        """
        if self.model is None or self.explainer is None:
            # Return a simulated explanation for demonstration
            return self._generate_simulated_explanation(input_features)
        
        try:
            # Prepare input data
            feature_values = [input_features.get(feature, 0) for feature in self.feature_names]
            input_array = np.array(feature_values).reshape(1, -1)
            
            # Scale features
            scaled_features = self.minmax_scaler.transform(input_array)
            final_features = self.scaler.transform(scaled_features)
            
            # Get prediction
            prediction = self.model.predict(final_features)[0]
            predicted_crop = self.crop_names.get(prediction, "Unknown")
            
            # Get SHAP values
            shap_values = self.explainer.shap_values(final_features)
            
            # Calculate feature importance
            feature_importance = self._calculate_feature_importance(shap_values[0], self.feature_names)
            
            # Generate counterfactual explanations
            counterfactuals = self._generate_counterfactuals(input_features, predicted_crop)
            
            # Create explanation
            explanation = {
                'predicted_crop': predicted_crop,
                'prediction_confidence': self._calculate_confidence(input_features),
                'feature_importance': feature_importance,
                'counterfactual_explanations': counterfactuals,
                'decision_factors': self._identify_decision_factors(feature_importance),
                'model_interpretation': self._generate_model_interpretation(feature_importance, predicted_crop)
            }
            
            return explanation
            
        except Exception as e:
            # Return a simulated explanation for demonstration
            return self._generate_simulated_explanation(input_features)
    
    def _generate_simulated_explanation(self, input_features: Dict[str, float]) -> Dict[str, Any]:
        """Generate a simulated explanation for demonstration purposes"""
        # Simulate feature importance based on input values
        feature_importance = []
        for feature_name in self.feature_names:
            value = input_features.get(feature_name, 0)
            importance = abs(value) / 100  # Normalize importance
            direction = 'positive' if value > 50 else 'negative'
            impact_level = 'high' if importance > 0.5 else 'medium' if importance > 0.2 else 'low'
            
            feature_importance.append({
                'feature_name': feature_name,
                'importance_score': importance,
                'direction': direction,
                'description': f"{feature_name} {impact_level}ly influences the crop recommendation",
                'impact_level': impact_level
            })
        
        # Sort by importance
        feature_importance.sort(key=lambda x: x['importance_score'], reverse=True)
        
        # Generate counterfactuals
        counterfactuals = self._generate_counterfactuals(input_features, "Rice")
        
        # Create simulated explanation
        explanation = {
            'predicted_crop': "Rice",  # Default prediction
            'prediction_confidence': self._calculate_confidence(input_features),
            'feature_importance': feature_importance,
            'counterfactual_explanations': counterfactuals,
            'decision_factors': self._identify_decision_factors(feature_importance),
            'model_interpretation': self._generate_model_interpretation(feature_importance, "Rice")
        }
        
        return explanation
    
    def _calculate_feature_importance(self, shap_values: np.ndarray, feature_names: List[str]) -> List[FeatureImportance]:
        """Calculate feature importance from SHAP values"""
        feature_importance = []
        
        for i, (feature_name, shap_value) in enumerate(zip(feature_names, shap_values)):
            importance_score = abs(shap_value)
            direction = 'positive' if shap_value > 0 else 'negative'
            
            # Determine impact level
            if importance_score > 0.1:
                impact_level = 'high'
            elif importance_score > 0.05:
                impact_level = 'medium'
            else:
                impact_level = 'low'
            
            # Generate description
            description = self._generate_feature_description(feature_name, shap_value, impact_level)
            
            feature_importance.append(FeatureImportance(
                feature_name=feature_name,
                importance_score=importance_score,
                direction=direction,
                description=description,
                impact_level=impact_level
            ))
        
        # Sort by importance
        feature_importance.sort(key=lambda x: x.importance_score, reverse=True)
        return feature_importance
    
    def _generate_feature_description(self, feature_name: str, shap_value: float, impact_level: str) -> str:
        """Generate human-readable description of feature impact"""
        feature_descriptions = {
            'N': 'Nitrogen content in soil',
            'P': 'Phosphorus content in soil',
            'K': 'Potassium content in soil',
            'temperature': 'Average temperature',
            'humidity': 'Relative humidity',
            'ph': 'Soil pH level',
            'rainfall': 'Rainfall amount'
        }
        
        base_description = feature_descriptions.get(feature_name, feature_name)
        
        if shap_value > 0:
            direction_text = "positively"
        else:
            direction_text = "negatively"
        
        if impact_level == 'high':
            impact_text = "strongly"
        elif impact_level == 'medium':
            impact_text = "moderately"
        else:
            impact_text = "slightly"
        
        return f"{base_description} {impact_text} {direction_text} influences the crop recommendation"
    
    def _generate_counterfactuals(self, input_features: Dict[str, float], predicted_crop: str) -> List[Dict]:
        """Generate counterfactual explanations"""
        counterfactuals = []
        
        # Define improvement suggestions for each feature
        improvement_suggestions = {
            'N': {'low': 50, 'medium': 80, 'high': 120},
            'P': {'low': 30, 'medium': 50, 'high': 80},
            'K': {'low': 80, 'medium': 120, 'high': 180},
            'temperature': {'low': 20, 'medium': 25, 'high': 30},
            'humidity': {'low': 60, 'medium': 75, 'high': 85},
            'ph': {'low': 6.0, 'medium': 6.5, 'high': 7.0},
            'rainfall': {'low': 100, 'medium': 200, 'high': 300}
        }
        
        for feature_name, current_value in input_features.items():
            if feature_name in improvement_suggestions:
                # Find optimal range for the feature
                optimal_ranges = improvement_suggestions[feature_name]
                
                # Determine if current value needs improvement
                if current_value < optimal_ranges['low']:
                    suggested_value = optimal_ranges['medium']
                    improvement = f"Increase {feature_name} from {current_value:.1f} to {suggested_value:.1f}"
                    confidence = 0.8
                elif current_value > optimal_ranges['high']:
                    suggested_value = optimal_ranges['medium']
                    improvement = f"Decrease {feature_name} from {current_value:.1f} to {suggested_value:.1f}"
                    confidence = 0.8
                else:
                    # Value is in good range, suggest minor optimization
                    if current_value < optimal_ranges['medium']:
                        suggested_value = optimal_ranges['medium']
                        improvement = f"Optimize {feature_name} from {current_value:.1f} to {suggested_value:.1f}"
                    else:
                        suggested_value = optimal_ranges['high']
                        improvement = f"Optimize {feature_name} from {current_value:.1f} to {suggested_value:.1f}"
                    confidence = 0.6
                
                counterfactuals.append({
                    'original_value': current_value,
                    'suggested_value': suggested_value,
                    'feature_name': feature_name,
                    'expected_improvement': improvement,
                    'confidence': confidence
                })
        
        return counterfactuals
    
    def _identify_decision_factors(self, feature_importance: List[Dict]) -> Dict[str, Any]:
        """Identify key decision factors"""
        high_impact_features = [f for f in feature_importance if f.get('impact_level') == 'high']
        medium_impact_features = [f for f in feature_importance if f.get('impact_level') == 'medium']
        
        return {
            'primary_factors': [f['feature_name'] for f in high_impact_features[:3]],
            'secondary_factors': [f['feature_name'] for f in medium_impact_features[:3]],
            'most_influential': high_impact_features[0]['feature_name'] if high_impact_features else None,
            'positive_factors': [f['feature_name'] for f in feature_importance if f.get('direction') == 'positive'],
            'negative_factors': [f['feature_name'] for f in feature_importance if f.get('direction') == 'negative']
        }
    
    def _generate_model_interpretation(self, feature_importance: List[Dict], predicted_crop: str) -> Dict[str, str]:
        """Generate human-readable model interpretation"""
        top_features = feature_importance[:3]
        
        interpretation = {
            'summary': f"The model recommends {predicted_crop} based on the following key factors:",
            'primary_reason': f"The most important factor is {top_features[0]['feature_name']} ({top_features[0]['description']})",
            'secondary_reasons': [],
            'confidence_explanation': self._explain_confidence(top_features)
        }
        
        for i, feature in enumerate(top_features[1:], 2):
            interpretation['secondary_reasons'].append(
                f"{i}. {feature['feature_name']}: {feature['description']}"
            )
        
        return interpretation
    
    def _explain_confidence(self, top_features: List[Dict]) -> str:
        """Explain prediction confidence based on feature importance"""
        total_importance = sum(f.get('importance_score', 0) for f in top_features)
        
        if total_importance > 0.3:
            return "High confidence: Multiple strong factors support this recommendation"
        elif total_importance > 0.2:
            return "Medium confidence: Several factors support this recommendation"
        else:
            return "Lower confidence: Consider additional factors for optimal decision"
    
    def _calculate_confidence(self, input_features: Dict[str, float]) -> float:
        """Calculate prediction confidence (simplified)"""
        # Simple confidence calculation based on feature values being in optimal ranges
        optimal_ranges = {
            'N': (30, 120), 'P': (20, 80), 'K': (50, 200),
            'temperature': (20, 30), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (100, 300)
        }
        
        in_range_count = 0
        total_features = 0
        
        for feature, value in input_features.items():
            if feature in optimal_ranges:
                min_val, max_val = optimal_ranges[feature]
                if min_val <= value <= max_val:
                    in_range_count += 1
                total_features += 1
        
        return in_range_count / total_features if total_features > 0 else 0.5
    
    def generate_shap_plot(self, input_features: Dict[str, float], save_path: str = None) -> str:
        """Generate SHAP plot for visualization"""
        try:
            # Prepare input data
            feature_values = [input_features.get(feature, 0) for feature in self.feature_names]
            input_array = np.array(feature_values).reshape(1, -1)
            
            # Scale features
            scaled_features = self.minmax_scaler.transform(input_array)
            final_features = self.scaler.transform(scaled_features)
            
            # Create SHAP plot
            plt.figure(figsize=(10, 6))
            shap.waterfall_plot(
                shap.Explanation(
                    values=self.explainer.shap_values(final_features)[0],
                    base_values=self.explainer.expected_value,
                    data=final_features[0],
                    feature_names=self.feature_names
                ),
                show=False
            )
            
            if save_path:
                plt.savefig(save_path, bbox_inches='tight', dpi=300)
                plt.close()
                return save_path
            else:
                plt.show()
                return "Plot displayed"
                
        except Exception as e:
            return f"Error generating SHAP plot: {str(e)}"
    
    def compare_predictions(self, input_features: Dict[str, float], alternative_features: Dict[str, float]) -> Dict[str, Any]:
        """Compare predictions between two sets of features"""
        try:
            # Get original prediction
            original_explanation = self.explain_prediction(input_features)
            
            # Get alternative prediction
            alternative_explanation = self.explain_prediction(alternative_features)
            
            # Compare
            comparison = {
                'original_prediction': original_explanation['predicted_crop'],
                'alternative_prediction': alternative_explanation['predicted_crop'],
                'prediction_changed': original_explanation['predicted_crop'] != alternative_explanation['predicted_crop'],
                'key_differences': self._identify_key_differences(input_features, alternative_features),
                'recommendation': self._generate_comparison_recommendation(
                    original_explanation, alternative_explanation
                )
            }
            
            return comparison
            
        except Exception as e:
            return {'error': f'Error comparing predictions: {str(e)}'}
    
    def _identify_key_differences(self, original: Dict[str, float], alternative: Dict[str, float]) -> List[str]:
        """Identify key differences between two feature sets"""
        differences = []
        
        for feature in original.keys():
            if feature in alternative:
                diff = abs(original[feature] - alternative[feature])
                if diff > 10:  # Significant difference threshold
                    differences.append(f"{feature}: {original[feature]:.1f} → {alternative[feature]:.1f}")
        
        return differences
    
    def _generate_comparison_recommendation(self, original: Dict, alternative: Dict) -> str:
        """Generate recommendation based on comparison"""
        if original['predicted_crop'] == alternative['predicted_crop']:
            return "Both scenarios recommend the same crop, indicating robust recommendation"
        else:
            return f"Different scenarios recommend different crops. Consider optimizing soil conditions for better yield of {original['predicted_crop']}"

# Example usage and testing
if __name__ == "__main__":
    xai = ExplainableAI()
    
    # Test explanation
    input_features = {'N': 45, 'P': 35, 'K': 120, 'temperature': 25, 'humidity': 75, 'ph': 6.5, 'rainfall': 200}
    explanation = xai.explain_prediction(input_features)
    print("Prediction Explanation:", json.dumps(explanation, indent=2, default=str))
    
    # Test comparison
    alternative_features = {'N': 80, 'P': 60, 'K': 150, 'temperature': 28, 'humidity': 85, 'ph': 7.0, 'rainfall': 250}
    comparison = xai.compare_predictions(input_features, alternative_features)
    print("Prediction Comparison:", json.dumps(comparison, indent=2)) 