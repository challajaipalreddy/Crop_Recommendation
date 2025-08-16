"""
Pest & Disease Alert Engine
===========================

This module provides intelligent pest and disease alerts based on:
- Environmental conditions (temperature, humidity, rainfall)
- Crop-specific vulnerabilities
- Seasonal risk factors
- Preventive action recommendations

Author: AgriSmart AI Team
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json

@dataclass
class DiseaseInfo:
    """Data class for disease information"""
    name: str
    crop_affected: str
    symptoms: List[str]
    risk_factors: Dict[str, Tuple[float, float]]  # factor: (min, max)
    severity_levels: Dict[str, str]  # condition: severity
    preventive_measures: List[str]
    treatment_options: List[str]

@dataclass
class PestInfo:
    """Data class for pest information"""
    name: str
    crop_affected: str
    damage_symptoms: List[str]
    risk_factors: Dict[str, Tuple[float, float]]
    severity_levels: Dict[str, str]
    preventive_measures: List[str]
    control_methods: List[str]

class PestDiseaseAlertEngine:
    """
    Intelligent Pest and Disease Alert System
    
    Features:
    - Real-time risk assessment
    - Environmental condition monitoring
    - Crop-specific vulnerability analysis
    - Preventive action recommendations
    - Treatment options
    """
    
    def __init__(self):
        self.disease_database = self._initialize_disease_database()
        self.pest_database = self._initialize_pest_database()
        self.risk_thresholds = self._initialize_risk_thresholds()
        
    def _initialize_disease_database(self) -> Dict[str, DiseaseInfo]:
        """Initialize comprehensive disease database"""
        diseases = {
            # Rice Diseases
            'rice_blast': DiseaseInfo(
                'Rice Blast',
                'rice',
                ['Lesions on leaves', 'Panicle blanking', 'Brown spots'],
                {
                    'temperature': (20, 30),
                    'humidity': (85, 100),
                    'rainfall': (100, 300)
                },
                {
                    'high_humidity_high_temp': 'high',
                    'moderate_humidity_moderate_temp': 'medium',
                    'low_humidity_low_temp': 'low'
                },
                [
                    'Use resistant varieties',
                    'Maintain proper spacing',
                    'Avoid excessive nitrogen',
                    'Remove infected plant debris',
                    'Apply fungicides preventively'
                ],
                [
                    'Systemic fungicides (Tricyclazole)',
                    'Contact fungicides (Mancozeb)',
                    'Biological control agents'
                ]
            ),
            
            'bacterial_blight': DiseaseInfo(
                'Bacterial Blight',
                'rice',
                ['Wilting of leaves', 'Yellow lesions', 'White exudate'],
                {
                    'temperature': (25, 35),
                    'humidity': (70, 95),
                    'rainfall': (50, 200)
                },
                {
                    'high_temp_high_humidity': 'high',
                    'moderate_conditions': 'medium',
                    'low_temp_low_humidity': 'low'
                },
                [
                    'Use certified seeds',
                    'Avoid overhead irrigation',
                    'Maintain field hygiene',
                    'Crop rotation'
                ],
                [
                    'Copper-based bactericides',
                    'Streptomycin sprays',
                    'Remove infected plants'
                ]
            ),
            
            # Wheat Diseases
            'rust_wheat': DiseaseInfo(
                'Wheat Rust',
                'wheat',
                ['Orange/brown pustules', 'Yellow streaks', 'Stunted growth'],
                {
                    'temperature': (15, 25),
                    'humidity': (80, 95),
                    'rainfall': (80, 250)
                },
                {
                    'cool_humid_conditions': 'high',
                    'moderate_conditions': 'medium',
                    'hot_dry_conditions': 'low'
                },
                [
                    'Plant resistant varieties',
                    'Early sowing',
                    'Balanced fertilization',
                    'Field sanitation'
                ],
                [
                    'Triazole fungicides',
                    'Strobilurin fungicides',
                    'Mixed fungicide applications'
                ]
            ),
            
            # Maize Diseases
            'downy_mildew_maize': DiseaseInfo(
                'Downy Mildew',
                'maize',
                ['Yellow streaks', 'White downy growth', 'Stunted plants'],
                {
                    'temperature': (20, 30),
                    'humidity': (85, 100),
                    'rainfall': (150, 400)
                },
                {
                    'high_humidity_warm': 'high',
                    'moderate_conditions': 'medium',
                    'dry_conditions': 'low'
                },
                [
                    'Use resistant hybrids',
                    'Early planting',
                    'Proper drainage',
                    'Crop rotation'
                ],
                [
                    'Metalaxyl fungicides',
                    'Fosetyl-Al applications',
                    'Systemic fungicides'
                ]
            ),
            
            # Cotton Diseases
            'bacterial_blight_cotton': DiseaseInfo(
                'Bacterial Blight',
                'cotton',
                ['Angular leaf spots', 'Boll rot', 'Wilting'],
                {
                    'temperature': (25, 35),
                    'humidity': (70, 90),
                    'rainfall': (100, 300)
                },
                {
                    'warm_humid_conditions': 'high',
                    'moderate_conditions': 'medium',
                    'dry_conditions': 'low'
                },
                [
                    'Use certified seeds',
                    'Avoid overhead irrigation',
                    'Field sanitation',
                    'Crop rotation'
                ],
                [
                    'Copper oxychloride',
                    'Streptomycin',
                    'Remove infected plants'
                ]
            ),
            
            # Vegetable Diseases
            'late_blight_tomato': DiseaseInfo(
                'Late Blight',
                'tomato',
                ['Dark lesions', 'White fungal growth', 'Rapid wilting'],
                {
                    'temperature': (15, 25),
                    'humidity': (90, 100),
                    'rainfall': (200, 500)
                },
                {
                    'cool_very_humid': 'high',
                    'moderate_conditions': 'medium',
                    'warm_dry': 'low'
                },
                [
                    'Resistant varieties',
                    'Proper spacing',
                    'Avoid overhead irrigation',
                    'Regular monitoring'
                ],
                [
                    'Chlorothalonil',
                    'Metalaxyl',
                    'Copper-based fungicides'
                ]
            )
        }
        return diseases
    
    def _initialize_pest_database(self) -> Dict[str, PestInfo]:
        """Initialize comprehensive pest database"""
        pests = {
            # Rice Pests
            'rice_borer': PestInfo(
                'Rice Stem Borer',
                'rice',
                ['Dead hearts', 'White heads', 'Tunneling in stems'],
                {
                    'temperature': (25, 35),
                    'humidity': (70, 90),
                    'rainfall': (100, 300)
                },
                {
                    'high_temp_high_humidity': 'high',
                    'moderate_conditions': 'medium',
                    'cool_dry': 'low'
                },
                [
                    'Early planting',
                    'Use resistant varieties',
                    'Light traps',
                    'Crop rotation'
                ],
                [
                    'Carbofuran granules',
                    'Chlorpyriphos',
                    'Biological control (Trichogramma)'
                ]
            ),
            
            'rice_leaf_folder': PestInfo(
                'Rice Leaf Folder',
                'rice',
                ['Rolled leaves', 'Scraped patches', 'Reduced photosynthesis'],
                {
                    'temperature': (25, 32),
                    'humidity': (75, 95),
                    'rainfall': (150, 400)
                },
                {
                    'warm_humid_conditions': 'high',
                    'moderate_conditions': 'medium',
                    'cool_dry': 'low'
                },
                [
                    'Balanced fertilization',
                    'Early planting',
                    'Light traps',
                    'Field sanitation'
                ],
                [
                    'Quinalphos',
                    'Monocrotophos',
                    'Biological control'
                ]
            ),
            
            # Wheat Pests
            'aphids_wheat': PestInfo(
                'Wheat Aphids',
                'wheat',
                ['Yellowing leaves', 'Stunted growth', 'Honeydew secretion'],
                {
                    'temperature': (15, 25),
                    'humidity': (60, 80),
                    'rainfall': (50, 200)
                },
                {
                    'cool_moderate_humidity': 'high',
                    'moderate_conditions': 'medium',
                    'hot_dry': 'low'
                },
                [
                    'Early sowing',
                    'Balanced fertilization',
                    'Yellow sticky traps',
                    'Crop rotation'
                ],
                [
                    'Imidacloprid',
                    'Dimethoate',
                    'Biological control (Lady beetles)'
                ]
            ),
            
            # Maize Pests
            'fall_armyworm': PestInfo(
                'Fall Armyworm',
                'maize',
                ['Skeletonized leaves', 'Bore holes', 'Frass on plants'],
                {
                    'temperature': (20, 30),
                    'humidity': (70, 90),
                    'rainfall': (100, 300)
                },
                {
                    'warm_humid_conditions': 'high',
                    'moderate_conditions': 'medium',
                    'cool_dry': 'low'
                },
                [
                    'Early planting',
                    'Use resistant hybrids',
                    'Pheromone traps',
                    'Field monitoring'
                ],
                [
                    'Spinosad',
                    'Bacillus thuringiensis',
                    'Neem-based products'
                ]
            ),
            
            # Cotton Pests
            'bollworm_cotton': PestInfo(
                'Cotton Bollworm',
                'cotton',
                ['Damaged squares', 'Bore holes in bolls', 'Frass on plants'],
                {
                    'temperature': (25, 35),
                    'humidity': (65, 85),
                    'rainfall': (100, 300)
                },
                {
                    'warm_humid_conditions': 'high',
                    'moderate_conditions': 'medium',
                    'cool_dry': 'low'
                },
                [
                    'Early planting',
                    'Use Bt cotton',
                    'Pheromone traps',
                    'Crop rotation'
                ],
                [
                    'Emamectin benzoate',
                    'Spinosad',
                    'Biological control'
                ]
            )
        }
        return pests
    
    def _initialize_risk_thresholds(self) -> Dict[str, Dict]:
        """Initialize risk assessment thresholds"""
        return {
            'temperature': {
                'low_risk': (15, 25),
                'medium_risk': (25, 30),
                'high_risk': (30, 35)
            },
            'humidity': {
                'low_risk': (60, 75),
                'medium_risk': (75, 85),
                'high_risk': (85, 100)
            },
            'rainfall': {
                'low_risk': (50, 150),
                'medium_risk': (150, 300),
                'high_risk': (300, 500)
            }
        }
    
    def assess_risk(self, 
                   crop_name: str,
                   environmental_params: Dict[str, float]) -> Dict:
        """
        Assess pest and disease risk for a crop
        
        Args:
            crop_name: Name of the crop
            environmental_params: Temperature, humidity, rainfall
            
        Returns:
            Dictionary with risk assessment and recommendations
        """
        risk_assessment = {
            'crop_name': crop_name,
            'overall_risk': 'low',
            'disease_risks': [],
            'pest_risks': [],
            'preventive_actions': [],
            'monitoring_schedule': [],
            'alert_level': 'green'
        }
        
        # Assess disease risks
        disease_risks = self._assess_disease_risks(crop_name, environmental_params)
        risk_assessment['disease_risks'] = disease_risks
        
        # Assess pest risks
        pest_risks = self._assess_pest_risks(crop_name, environmental_params)
        risk_assessment['pest_risks'] = pest_risks
        
        # Determine overall risk level
        overall_risk = self._calculate_overall_risk(disease_risks, pest_risks)
        risk_assessment['overall_risk'] = overall_risk
        
        # Set alert level
        if overall_risk == 'high':
            risk_assessment['alert_level'] = 'red'
        elif overall_risk == 'medium':
            risk_assessment['alert_level'] = 'yellow'
        else:
            risk_assessment['alert_level'] = 'green'
        
        # Generate preventive actions
        risk_assessment['preventive_actions'] = self._generate_preventive_actions(
            disease_risks, pest_risks
        )
        
        # Generate monitoring schedule
        risk_assessment['monitoring_schedule'] = self._generate_monitoring_schedule(
            overall_risk, disease_risks, pest_risks
        )
        
        return risk_assessment
    
    def _assess_disease_risks(self, crop_name: str, env_params: Dict[str, float]) -> List[Dict]:
        """Assess disease risks for the crop"""
        disease_risks = []
        
        for disease_id, disease_info in self.disease_database.items():
            if disease_info.crop_affected.lower() == crop_name.lower():
                risk_level = self._calculate_disease_risk(disease_info, env_params)
                if risk_level != 'low':
                    disease_risks.append({
                        'disease_name': disease_info.name,
                        'risk_level': risk_level,
                        'symptoms': disease_info.symptoms,
                        'preventive_measures': disease_info.preventive_measures,
                        'treatment_options': disease_info.treatment_options,
                        'triggering_factors': self._identify_triggering_factors(disease_info, env_params)
                    })
        
        return disease_risks
    
    def _assess_pest_risks(self, crop_name: str, env_params: Dict[str, float]) -> List[Dict]:
        """Assess pest risks for the crop"""
        pest_risks = []
        
        for pest_id, pest_info in self.pest_database.items():
            if pest_info.crop_affected.lower() == crop_name.lower():
                risk_level = self._calculate_pest_risk(pest_info, env_params)
                if risk_level != 'low':
                    pest_risks.append({
                        'pest_name': pest_info.name,
                        'risk_level': risk_level,
                        'damage_symptoms': pest_info.damage_symptoms,
                        'preventive_measures': pest_info.preventive_measures,
                        'control_methods': pest_info.control_methods,
                        'triggering_factors': self._identify_triggering_factors(pest_info, env_params)
                    })
        
        return pest_risks
    
    def _calculate_disease_risk(self, disease_info: DiseaseInfo, env_params: Dict[str, float]) -> str:
        """Calculate disease risk level based on environmental conditions"""
        risk_score = 0
        
        for factor, (min_val, max_val) in disease_info.risk_factors.items():
            if factor in env_params:
                value = env_params[factor]
                if min_val <= value <= max_val:
                    risk_score += 2  # High risk
                elif value < min_val * 0.8 or value > max_val * 1.2:
                    risk_score += 0  # Low risk
                else:
                    risk_score += 1  # Medium risk
        
        if risk_score >= 4:
            return 'high'
        elif risk_score >= 2:
            return 'medium'
        else:
            return 'low'
    
    def _calculate_pest_risk(self, pest_info: PestInfo, env_params: Dict[str, float]) -> str:
        """Calculate pest risk level based on environmental conditions"""
        risk_score = 0
        
        for factor, (min_val, max_val) in pest_info.risk_factors.items():
            if factor in env_params:
                value = env_params[factor]
                if min_val <= value <= max_val:
                    risk_score += 2  # High risk
                elif value < min_val * 0.8 or value > max_val * 1.2:
                    risk_score += 0  # Low risk
                else:
                    risk_score += 1  # Medium risk
        
        if risk_score >= 4:
            return 'high'
        elif risk_score >= 2:
            return 'medium'
        else:
            return 'low'
    
    def _identify_triggering_factors(self, info: DiseaseInfo, env_params: Dict[str, float]) -> List[str]:
        """Identify which environmental factors are triggering the risk"""
        triggering_factors = []
        
        for factor, (min_val, max_val) in info.risk_factors.items():
            if factor in env_params:
                value = env_params[factor]
                if min_val <= value <= max_val:
                    triggering_factors.append(f"{factor}: {value} (within risk range {min_val}-{max_val})")
        
        return triggering_factors
    
    def _calculate_overall_risk(self, disease_risks: List[Dict], pest_risks: List[Dict]) -> str:
        """Calculate overall risk level"""
        high_risks = 0
        medium_risks = 0
        
        for risk in disease_risks + pest_risks:
            if risk['risk_level'] == 'high':
                high_risks += 1
            elif risk['risk_level'] == 'medium':
                medium_risks += 1
        
        if high_risks > 0:
            return 'high'
        elif medium_risks > 0:
            return 'medium'
        else:
            return 'low'
    
    def _generate_preventive_actions(self, disease_risks: List[Dict], pest_risks: List[Dict]) -> List[str]:
        """Generate preventive action recommendations"""
        actions = []
        
        # Add disease preventive measures
        for risk in disease_risks:
            actions.extend(risk['preventive_measures'])
        
        # Add pest preventive measures
        for risk in pest_risks:
            actions.extend(risk['preventive_measures'])
        
        # Remove duplicates and add general recommendations
        unique_actions = list(set(actions))
        
        # Add general preventive measures
        general_measures = [
            'Regular field monitoring',
            'Maintain field hygiene',
            'Use certified seeds',
            'Practice crop rotation',
            'Balanced fertilization',
            'Proper irrigation management'
        ]
        
        unique_actions.extend(general_measures)
        return unique_actions
    
    def _generate_monitoring_schedule(self, overall_risk: str, disease_risks: List[Dict], pest_risks: List[Dict]) -> List[str]:
        """Generate monitoring schedule recommendations"""
        schedule = []
        
        if overall_risk == 'high':
            schedule.extend([
                'Daily field inspection',
                'Monitor weather conditions',
                'Check for early symptoms',
                'Record pest/disease incidence',
                'Weekly spray schedule if needed'
            ])
        elif overall_risk == 'medium':
            schedule.extend([
                'Bi-weekly field inspection',
                'Monitor weather forecasts',
                'Check for symptoms weekly',
                'Record observations'
            ])
        else:
            schedule.extend([
                'Weekly field inspection',
                'Monitor weather conditions',
                'Regular observation'
            ])
        
        return schedule
    
    def get_emergency_alerts(self, crop_name: str, env_params: Dict[str, float]) -> List[Dict]:
        """Get emergency alerts for immediate action"""
        alerts = []
        
        risk_assessment = self.assess_risk(crop_name, env_params)
        
        if risk_assessment['alert_level'] == 'red':
            alerts.append({
                'type': 'emergency',
                'message': f"🚨 HIGH RISK ALERT: {crop_name} is at high risk of pest/disease attack",
                'immediate_actions': [
                    'Inspect field immediately',
                    'Apply preventive sprays',
                    'Remove infected plants',
                    'Contact agricultural expert'
                ],
                'priority': 'high'
            })
        
        for risk in risk_assessment['disease_risks'] + risk_assessment['pest_risks']:
            if risk['risk_level'] == 'high':
                alerts.append({
                    'type': 'specific_risk',
                    'message': f"⚠️ High risk of {risk.get('disease_name', risk.get('pest_name'))}",
                    'actions': risk.get('preventive_measures', risk.get('control_methods', [])),
                    'priority': 'medium'
                })
        
        return alerts

# Example usage and testing
if __name__ == "__main__":
    alert_engine = PestDiseaseAlertEngine()
    
    # Test risk assessment
    env_params = {'temperature': 28, 'humidity': 85, 'rainfall': 200}
    risk_assessment = alert_engine.assess_risk('rice', env_params)
    print("Risk Assessment:", json.dumps(risk_assessment, indent=2))
    
    # Test emergency alerts
    alerts = alert_engine.get_emergency_alerts('rice', env_params)
    print("Emergency Alerts:", json.dumps(alerts, indent=2)) 