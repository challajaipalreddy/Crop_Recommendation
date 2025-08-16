"""
Crop Rotation Planner Module
============================

This module provides intelligent crop rotation planning based on:
- Soil health improvement
- Nitrogen fixation
- Pest and disease prevention
- Market demand patterns

Author: AgriSmart AI Team
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json

@dataclass
class CropInfo:
    """Data class for crop information"""
    name: str
    category: str  # cereal, legume, root, vegetable, fruit
    nitrogen_fixing: bool
    soil_improvement: str  # high, medium, low
    pest_resistance: str   # high, medium, low
    water_requirement: str # high, medium, low
    growing_season: str    # kharif, rabi, zaid
    market_demand: str     # high, medium, low

class CropRotationPlanner:
    """
    Intelligent Crop Rotation Planning System
    
    Features:
    - Multi-season planning (2-3 seasons)
    - Soil health optimization
    - Nitrogen fixation promotion
    - Pest and disease prevention
    - Market demand consideration
    """
    
    def __init__(self):
        self.crop_database = self._initialize_crop_database()
        self.rotation_rules = self._initialize_rotation_rules()
        
    def _initialize_crop_database(self) -> Dict[str, CropInfo]:
        """Initialize comprehensive crop database with rotation-friendly information"""
        crops = {
            # Cereals
            'rice': CropInfo('Rice', 'cereal', False, 'medium', 'medium', 'high', 'kharif', 'high'),
            'maize': CropInfo('Maize', 'cereal', False, 'low', 'medium', 'medium', 'kharif', 'high'),
            'wheat': CropInfo('Wheat', 'cereal', False, 'low', 'medium', 'medium', 'rabi', 'high'),
            
            # Legumes (Nitrogen Fixers)
            'lentil': CropInfo('Lentil', 'legume', True, 'high', 'high', 'low', 'rabi', 'medium'),
            'chickpea': CropInfo('Chickpea', 'legume', True, 'high', 'high', 'low', 'rabi', 'high'),
            'blackgram': CropInfo('Blackgram', 'legume', True, 'high', 'medium', 'medium', 'kharif', 'medium'),
            'mungbean': CropInfo('Mungbean', 'legume', True, 'high', 'medium', 'low', 'zaid', 'medium'),
            'pigeonpea': CropInfo('Pigeonpea', 'legume', True, 'high', 'high', 'low', 'kharif', 'medium'),
            'kidneybeans': CropInfo('Kidneybeans', 'legume', True, 'high', 'medium', 'medium', 'rabi', 'high'),
            
            # Vegetables
            'tomato': CropInfo('Tomato', 'vegetable', False, 'medium', 'low', 'high', 'rabi', 'high'),
            'potato': CropInfo('Potato', 'root', False, 'medium', 'medium', 'high', 'rabi', 'high'),
            'onion': CropInfo('Onion', 'vegetable', False, 'low', 'high', 'medium', 'rabi', 'high'),
            
            # Fruits
            'mango': CropInfo('Mango', 'fruit', False, 'low', 'high', 'medium', 'perennial', 'high'),
            'banana': CropInfo('Banana', 'fruit', False, 'medium', 'medium', 'high', 'perennial', 'high'),
            'papaya': CropInfo('Papaya', 'fruit', False, 'medium', 'low', 'high', 'perennial', 'medium'),
            
            # Commercial Crops
            'cotton': CropInfo('Cotton', 'commercial', False, 'low', 'medium', 'medium', 'kharif', 'high'),
            'jute': CropInfo('Jute', 'commercial', False, 'low', 'high', 'high', 'kharif', 'medium'),
            'coffee': CropInfo('Coffee', 'commercial', False, 'low', 'high', 'medium', 'perennial', 'high'),
            'coconut': CropInfo('Coconut', 'commercial', False, 'low', 'high', 'medium', 'perennial', 'medium'),
            
            # Oilseeds
            'groundnut': CropInfo('Groundnut', 'oilseed', True, 'high', 'medium', 'low', 'kharif', 'high'),
            'sunflower': CropInfo('Sunflower', 'oilseed', False, 'medium', 'high', 'low', 'rabi', 'medium'),
        }
        return crops
    
    def _initialize_rotation_rules(self) -> Dict[str, List[str]]:
        """Initialize crop rotation rules and constraints"""
        return {
            'avoid_monoculture': {
                'max_consecutive': 2,  # Max consecutive seasons of same crop
                'min_rotation_period': 3  # Minimum years before repeating same crop
            },
            'nitrogen_fixation': {
                'legume_frequency': 0.4,  # 40% of crops should be legumes
                'after_cereal': ['legume', 'oilseed']  # What to plant after cereals
            },
            'season_compatibility': {
                'kharif': ['kharif', 'zaid'],
                'rabi': ['rabi', 'zaid'],
                'zaid': ['kharif', 'rabi']
            },
            'soil_health': {
                'after_heavy_feeder': ['legume', 'oilseed'],  # After crops that deplete soil
                'soil_improvers': ['legume', 'oilseed']  # Crops that improve soil
            }
        }
    
    def analyze_soil_health(self, soil_params: Dict[str, float]) -> Dict[str, str]:
        """
        Analyze soil health based on parameters
        
        Args:
            soil_params: Dictionary with N, P, K, pH values
            
        Returns:
            Dictionary with soil health assessment
        """
        health_assessment = {
            'nitrogen_status': 'deficient',
            'phosphorus_status': 'deficient', 
            'potassium_status': 'deficient',
            'overall_health': 'poor',
            'recommendations': []
        }
        
        # Nitrogen analysis
        if soil_params.get('N', 0) > 80:
            health_assessment['nitrogen_status'] = 'excellent'
        elif soil_params.get('N', 0) > 50:
            health_assessment['nitrogen_status'] = 'good'
        elif soil_params.get('N', 0) > 30:
            health_assessment['nitrogen_status'] = 'fair'
        
        # Phosphorus analysis
        if soil_params.get('P', 0) > 60:
            health_assessment['phosphorus_status'] = 'excellent'
        elif soil_params.get('P', 0) > 40:
            health_assessment['phosphorus_status'] = 'good'
        elif soil_params.get('P', 0) > 20:
            health_assessment['phosphorus_status'] = 'fair'
        
        # Potassium analysis
        if soil_params.get('K', 0) > 150:
            health_assessment['potassium_status'] = 'excellent'
        elif soil_params.get('K', 0) > 100:
            health_assessment['potassium_status'] = 'good'
        elif soil_params.get('K', 0) > 50:
            health_assessment['potassium_status'] = 'fair'
        
        # Overall health assessment
        good_count = sum([
            health_assessment['nitrogen_status'] in ['good', 'excellent'],
            health_assessment['phosphorus_status'] in ['good', 'excellent'],
            health_assessment['potassium_status'] in ['good', 'excellent']
        ])
        
        if good_count >= 2:
            health_assessment['overall_health'] = 'good'
        elif good_count >= 1:
            health_assessment['overall_health'] = 'fair'
        
        # Generate recommendations
        if health_assessment['nitrogen_status'] == 'deficient':
            health_assessment['recommendations'].append('Plant nitrogen-fixing legumes')
        if health_assessment['phosphorus_status'] == 'deficient':
            health_assessment['recommendations'].append('Add phosphorus-rich fertilizers')
        if health_assessment['potassium_status'] == 'deficient':
            health_assessment['recommendations'].append('Add potassium-rich fertilizers')
        
        return health_assessment
    
    def generate_rotation_plan(self, 
                              current_crop: str,
                              soil_params: Dict[str, float],
                              seasons: int = 3,
                              market_preference: str = 'balanced') -> Dict:
        """
        Generate intelligent crop rotation plan
        
        Args:
            current_crop: Currently planted crop
            soil_params: Soil parameters (N, P, K, pH)
            seasons: Number of seasons to plan (2-3)
            market_preference: 'balanced', 'high_profit', 'soil_health'
            
        Returns:
            Dictionary with rotation plan and explanations
        """
        soil_health = self.analyze_soil_health(soil_params)
        current_crop_info = self.crop_database.get(current_crop.lower())
        
        rotation_plan = {
            'current_season': current_crop,
            'soil_health': soil_health,
            'seasons': [],
            'explanations': [],
            'expected_benefits': []
        }
        
        # Generate rotation for next seasons
        for season in range(1, seasons + 1):
            season_plan = self._plan_next_season(
                current_crop_info, 
                soil_health, 
                season, 
                market_preference
            )
            rotation_plan['seasons'].append(season_plan)
            
            # Update for next iteration
            current_crop_info = self.crop_database.get(season_plan['recommended_crop'].lower())
        
        return rotation_plan
    
    def _plan_next_season(self, 
                          previous_crop: CropInfo,
                          soil_health: Dict,
                          season_num: int,
                          market_preference: str) -> Dict:
        """Plan the next season's crop based on previous crop and soil health"""
        
        # Get candidate crops based on rotation rules
        candidates = self._get_candidate_crops(previous_crop, soil_health)
        
        # Score candidates based on multiple factors
        scored_candidates = []
        for crop_name, crop_info in candidates.items():
            score = self._calculate_crop_score(
                crop_info, soil_health, season_num, market_preference
            )
            scored_candidates.append((crop_name, crop_info, score))
        
        # Sort by score and select best
        scored_candidates.sort(key=lambda x: x[2], reverse=True)
        best_crop_name, best_crop_info, best_score = scored_candidates[0]
        
        # Generate explanation
        explanation = self._generate_rotation_explanation(
            previous_crop, best_crop_info, soil_health, season_num
        )
        
        return {
            'season': season_num,
            'recommended_crop': best_crop_name,
            'crop_info': best_crop_info,
            'score': best_score,
            'explanation': explanation,
            'expected_soil_improvement': self._predict_soil_improvement(best_crop_info)
        }
    
    def _get_candidate_crops(self, 
                            previous_crop: CropInfo, 
                            soil_health: Dict) -> Dict[str, CropInfo]:
        """Get candidate crops based on rotation rules"""
        candidates = {}
        
        for crop_name, crop_info in self.crop_database.items():
            # Skip if it's the same as previous crop (avoid monoculture)
            if crop_name == previous_crop.name.lower():
                continue
            
            # Check season compatibility
            if previous_crop.growing_season in self.rotation_rules['season_compatibility']:
                compatible_seasons = self.rotation_rules['season_compatibility'][previous_crop.growing_season]
                if crop_info.growing_season not in compatible_seasons:
                    continue
            
            # Prefer soil improvers if soil health is poor
            if soil_health['overall_health'] == 'poor':
                if crop_info.soil_improvement in ['high', 'medium']:
                    candidates[crop_name] = crop_info
            else:
                candidates[crop_name] = crop_info
        
        return candidates
    
    def _calculate_crop_score(self, 
                             crop_info: CropInfo,
                             soil_health: Dict,
                             season_num: int,
                             market_preference: str) -> float:
        """Calculate comprehensive score for crop selection"""
        score = 0.0
        
        # Soil health improvement score
        if soil_health['overall_health'] == 'poor':
            if crop_info.nitrogen_fixing:
                score += 30
            if crop_info.soil_improvement == 'high':
                score += 25
            elif crop_info.soil_improvement == 'medium':
                score += 15
        
        # Nitrogen fixation priority
        if crop_info.nitrogen_fixing and soil_health['nitrogen_status'] == 'deficient':
            score += 20
        
        # Market demand score
        if market_preference == 'high_profit':
            if crop_info.market_demand == 'high':
                score += 25
            elif crop_info.market_demand == 'medium':
                score += 15
        else:
            if crop_info.market_demand == 'high':
                score += 15
            elif crop_info.market_demand == 'medium':
                score += 10
        
        # Pest resistance score
        if crop_info.pest_resistance == 'high':
            score += 10
        elif crop_info.pest_resistance == 'medium':
            score += 5
        
        # Water efficiency score
        if crop_info.water_requirement == 'low':
            score += 10
        elif crop_info.water_requirement == 'medium':
            score += 5
        
        return score
    
    def _generate_rotation_explanation(self,
                                     previous_crop: CropInfo,
                                     recommended_crop: CropInfo,
                                     soil_health: Dict,
                                     season_num: int) -> str:
        """Generate human-readable explanation for crop rotation"""
        
        explanations = []
        
        # Nitrogen fixation explanation
        if recommended_crop.nitrogen_fixing and soil_health['nitrogen_status'] == 'deficient':
            explanations.append(f"{recommended_crop.name} is a nitrogen-fixing legume that will improve soil nitrogen levels")
        
        # Soil improvement explanation
        if recommended_crop.soil_improvement == 'high':
            explanations.append(f"{recommended_crop.name} will significantly improve soil health and structure")
        elif recommended_crop.soil_improvement == 'medium':
            explanations.append(f"{recommended_crop.name} will moderately improve soil health")
        
        # Pest and disease prevention
        if previous_crop.category == 'cereal' and recommended_crop.category == 'legume':
            explanations.append("This rotation breaks pest and disease cycles common in cereal monoculture")
        
        # Market demand
        if recommended_crop.market_demand == 'high':
            explanations.append(f"{recommended_crop.name} has high market demand, ensuring good returns")
        
        # Water efficiency
        if recommended_crop.water_requirement == 'low':
            explanations.append(f"{recommended_crop.name} is water-efficient, suitable for your climate")
        
        return " | ".join(explanations)
    
    def _predict_soil_improvement(self, crop_info: CropInfo) -> Dict[str, str]:
        """Predict soil improvement from the recommended crop"""
        improvements = {
            'nitrogen': 'none',
            'organic_matter': 'none',
            'soil_structure': 'none'
        }
        
        if crop_info.nitrogen_fixing:
            improvements['nitrogen'] = 'high'
        
        if crop_info.soil_improvement == 'high':
            improvements['organic_matter'] = 'high'
            improvements['soil_structure'] = 'high'
        elif crop_info.soil_improvement == 'medium':
            improvements['organic_matter'] = 'medium'
            improvements['soil_structure'] = 'medium'
        
        return improvements

# Example usage and testing
if __name__ == "__main__":
    planner = CropRotationPlanner()
    
    # Test soil health analysis
    soil_params = {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5}
    health = planner.analyze_soil_health(soil_params)
    print("Soil Health Analysis:", health)
    
    # Test rotation planning
    rotation = planner.generate_rotation_plan('rice', soil_params, seasons=3)
    print("Rotation Plan:", json.dumps(rotation, indent=2, default=str)) 