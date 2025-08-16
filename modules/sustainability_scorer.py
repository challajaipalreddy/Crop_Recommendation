"""
Sustainability Scorer Module
===========================

Assesses environmental impact:
- Water usage analysis
- Soil impact assessment
- Climate footprint calculation
- Sustainability scoring
- Green recommendations
"""

import math
from typing import Dict, List, Any
from datetime import datetime

class SustainabilityScorer:
    def __init__(self):
        # Sustainability factors and weights
        self.factors = {
            'water_usage': {
                'weight': 0.25,
                'high_impact': 1000,  # liters per kg
                'medium_impact': 500,
                'low_impact': 200
            },
            'soil_impact': {
                'weight': 0.20,
                'high_impact': 0.8,   # soil degradation score
                'medium_impact': 0.5,
                'low_impact': 0.2
            },
            'carbon_footprint': {
                'weight': 0.25,
                'high_impact': 2.5,   # kg CO2 per kg
                'medium_impact': 1.5,
                'low_impact': 0.5
            },
            'pesticide_use': {
                'weight': 0.15,
                'high_impact': 0.8,   # pesticide intensity
                'medium_impact': 0.4,
                'low_impact': 0.1
            },
            'biodiversity': {
                'weight': 0.15,
                'high_impact': 0.9,   # biodiversity impact
                'medium_impact': 0.6,
                'low_impact': 0.2
            }
        }
        
        # Crop-specific sustainability data
        self.crop_sustainability = {
            'rice': {
                'water_usage': 2500,  # liters per kg
                'soil_impact': 0.6,
                'carbon_footprint': 2.7,
                'pesticide_use': 0.5,
                'biodiversity': 0.7,
                'organic_potential': 'high'
            },
            'wheat': {
                'water_usage': 1300,
                'soil_impact': 0.4,
                'carbon_footprint': 1.2,
                'pesticide_use': 0.3,
                'biodiversity': 0.5,
                'organic_potential': 'high'
            },
            'maize': {
                'water_usage': 900,
                'soil_impact': 0.3,
                'carbon_footprint': 0.9,
                'pesticide_use': 0.4,
                'biodiversity': 0.4,
                'organic_potential': 'medium'
            },
            'cotton': {
                'water_usage': 10000,
                'soil_impact': 0.8,
                'carbon_footprint': 3.2,
                'pesticide_use': 0.9,
                'biodiversity': 0.8,
                'organic_potential': 'low'
            },
            'sugarcane': {
                'water_usage': 1500,
                'soil_impact': 0.7,
                'carbon_footprint': 1.8,
                'pesticide_use': 0.6,
                'biodiversity': 0.6,
                'organic_potential': 'medium'
            },
            'potato': {
                'water_usage': 287,
                'soil_impact': 0.5,
                'carbon_footprint': 0.2,
                'pesticide_use': 0.7,
                'biodiversity': 0.3,
                'organic_potential': 'high'
            },
            'tomato': {
                'water_usage': 214,
                'soil_impact': 0.4,
                'carbon_footprint': 0.3,
                'pesticide_use': 0.8,
                'biodiversity': 0.4,
                'organic_potential': 'high'
            },
            'onion': {
                'water_usage': 276,
                'soil_impact': 0.3,
                'carbon_footprint': 0.2,
                'pesticide_use': 0.4,
                'biodiversity': 0.3,
                'organic_potential': 'high'
            },
            'chilli': {
                'water_usage': 500,
                'soil_impact': 0.5,
                'carbon_footprint': 0.4,
                'pesticide_use': 0.9,
                'biodiversity': 0.5,
                'organic_potential': 'medium'
            },
            'brinjal': {
                'water_usage': 600,
                'soil_impact': 0.4,
                'carbon_footprint': 0.3,
                'pesticide_use': 0.8,
                'biodiversity': 0.4,
                'organic_potential': 'high'
            }
        }
    
    def calculate_score(self, crop_params: Dict[str, Any], soil_params: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate comprehensive sustainability score"""
        try:
            crop_name = crop_params.get('crop_name', 'rice').lower()
            
            # Get crop sustainability data
            crop_data = self.crop_sustainability.get(crop_name, self.crop_sustainability['rice'])
            
            # Calculate individual factor scores
            factor_scores = {}
            total_score = 0
            
            for factor_name, factor_config in self.factors.items():
                factor_value = crop_data.get(factor_name, 0)
                factor_score = self._calculate_factor_score(factor_value, factor_config)
                factor_scores[factor_name] = {
                    'value': factor_value,
                    'score': factor_score,
                    'impact_level': self._get_impact_level(factor_value, factor_config)
                }
                total_score += factor_score * factor_config['weight']
            
            # Calculate overall sustainability score (0-100)
            sustainability_score = min(100, max(0, total_score * 100))
            
            # Generate recommendations
            recommendations = self._generate_sustainability_recommendations(crop_data, factor_scores)
            
            # Calculate environmental impact
            environmental_impact = self._calculate_environmental_impact(crop_data, soil_params)
            
            return {
                'overall_score': round(sustainability_score, 1),
                'rating': self._get_sustainability_rating(sustainability_score),
                'factor_scores': factor_scores,
                'recommendations': recommendations,
                'environmental_impact': environmental_impact,
                'crop_data': crop_data,
                'calculation_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"Sustainability calculation error: {e}")
            return self._get_error_result()
    
    def _calculate_factor_score(self, value: float, factor_config: Dict[str, Any]) -> float:
        """Calculate score for a specific sustainability factor"""
        high_impact = factor_config['high_impact']
        medium_impact = factor_config['medium_impact']
        low_impact = factor_config['low_impact']
        
        if value <= low_impact:
            return 1.0  # Excellent
        elif value <= medium_impact:
            return 0.7  # Good
        elif value <= high_impact:
            return 0.4  # Fair
        else:
            return 0.1  # Poor
    
    def _get_impact_level(self, value: float, factor_config: Dict[str, Any]) -> str:
        """Get impact level for a factor"""
        high_impact = factor_config['high_impact']
        medium_impact = factor_config['medium_impact']
        low_impact = factor_config['low_impact']
        
        if value <= low_impact:
            return 'low'
        elif value <= medium_impact:
            return 'medium'
        elif value <= high_impact:
            return 'high'
        else:
            return 'very_high'
    
    def _get_sustainability_rating(self, score: float) -> str:
        """Get sustainability rating based on score"""
        if score >= 80:
            return 'Excellent'
        elif score >= 60:
            return 'Good'
        elif score >= 40:
            return 'Fair'
        elif score >= 20:
            return 'Poor'
        else:
            return 'Very Poor'
    
    def _generate_sustainability_recommendations(self, crop_data: Dict[str, Any], 
                                             factor_scores: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate sustainability recommendations"""
        recommendations = []
        
        # Water usage recommendations
        if factor_scores['water_usage']['impact_level'] in ['high', 'very_high']:
            recommendations.append({
                'category': 'Water Conservation',
                'priority': 'high',
                'title': 'Implement Drip Irrigation',
                'description': 'Drip irrigation can reduce water usage by 30-50%',
                'impact': '30-50% water savings',
                'cost_estimate': '₹25,000-50,000 per hectare'
            })
        
        # Soil impact recommendations
        if factor_scores['soil_impact']['impact_level'] in ['high', 'very_high']:
            recommendations.append({
                'category': 'Soil Health',
                'priority': 'high',
                'title': 'Practice Crop Rotation',
                'description': 'Crop rotation helps maintain soil fertility',
                'impact': 'Improved soil health',
                'cost_estimate': 'Minimal cost'
            })
        
        # Carbon footprint recommendations
        if factor_scores['carbon_footprint']['impact_level'] in ['high', 'very_high']:
            recommendations.append({
                'category': 'Carbon Reduction',
                'priority': 'medium',
                'title': 'Use Organic Fertilizers',
                'description': 'Organic fertilizers have lower carbon footprint',
                'impact': 'Reduced carbon emissions',
                'cost_estimate': '₹5,000-10,000 per hectare'
            })
        
        # Pesticide use recommendations
        if factor_scores['pesticide_use']['impact_level'] in ['high', 'very_high']:
            recommendations.append({
                'category': 'Pest Management',
                'priority': 'high',
                'title': 'Integrated Pest Management',
                'description': 'IPM reduces pesticide use through natural methods',
                'impact': '50-70% pesticide reduction',
                'cost_estimate': '₹3,000-8,000 per hectare'
            })
        
        # Biodiversity recommendations
        if factor_scores['biodiversity']['impact_level'] in ['high', 'very_high']:
            recommendations.append({
                'category': 'Biodiversity',
                'priority': 'medium',
                'title': 'Plant Border Crops',
                'description': 'Border crops attract beneficial insects',
                'impact': 'Increased biodiversity',
                'cost_estimate': '₹1,000-3,000 per hectare'
            })
        
        # Organic farming recommendation
        if crop_data.get('organic_potential') == 'high':
            recommendations.append({
                'category': 'Organic Farming',
                'priority': 'medium',
                'title': 'Consider Organic Certification',
                'description': 'This crop is well-suited for organic farming',
                'impact': 'Higher market value, better sustainability',
                'cost_estimate': '₹10,000-20,000 certification cost'
            })
        
        return recommendations
    
    def _calculate_environmental_impact(self, crop_data: Dict[str, Any], 
                                      soil_params: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate detailed environmental impact"""
        area_hectares = soil_params.get('area_hectares', 1.0)
        expected_yield = soil_params.get('expected_yield', 3.0)  # tons per hectare
        
        # Calculate total water usage
        total_water = crop_data['water_usage'] * expected_yield * area_hectares * 1000  # liters
        
        # Calculate carbon emissions
        total_carbon = crop_data['carbon_footprint'] * expected_yield * area_hectares  # kg CO2
        
        # Calculate pesticide load
        pesticide_intensity = crop_data['pesticide_use'] * area_hectares  # relative units
        
        return {
            'total_water_usage_liters': round(total_water, 0),
            'total_carbon_emissions_kg': round(total_carbon, 1),
            'pesticide_intensity': round(pesticide_intensity, 2),
            'soil_impact_score': round(crop_data['soil_impact'], 2),
            'biodiversity_impact': round(crop_data['biodiversity'], 2),
            'area_hectares': area_hectares,
            'expected_yield_tons': expected_yield
        }
    
    def compare_crops_sustainability(self, crop_names: List[str]) -> Dict[str, Any]:
        """Compare sustainability of multiple crops"""
        comparison_data = {}
        
        for crop_name in crop_names:
            crop_data = self.crop_sustainability.get(crop_name.lower(), {})
            if crop_data:
                # Calculate sustainability score for this crop
                factor_scores = {}
                total_score = 0
                
                for factor_name, factor_config in self.factors.items():
                    factor_value = crop_data.get(factor_name, 0)
                    factor_score = self._calculate_factor_score(factor_value, factor_config)
                    factor_scores[factor_name] = factor_score
                    total_score += factor_score * factor_config['weight']
                
                sustainability_score = min(100, max(0, total_score * 100))
                
                comparison_data[crop_name] = {
                    'sustainability_score': round(sustainability_score, 1),
                    'rating': self._get_sustainability_rating(sustainability_score),
                    'factor_scores': factor_scores,
                    'crop_data': crop_data
                }
        
        # Rank crops by sustainability
        ranked_crops = sorted(comparison_data.items(), 
                            key=lambda x: x[1]['sustainability_score'], 
                            reverse=True)
        
        return {
            'comparison_data': comparison_data,
            'ranked_crops': [crop[0] for crop in ranked_crops],
            'best_sustainable_crop': ranked_crops[0][0] if ranked_crops else None,
            'worst_sustainable_crop': ranked_crops[-1][0] if ranked_crops else None
        }
    
    def get_sustainability_tips(self, crop_name: str) -> List[str]:
        """Get sustainability tips for specific crop"""
        crop_name_lower = crop_name.lower()
        tips = []
        
        if crop_name_lower in self.crop_sustainability:
            crop_data = self.crop_sustainability[crop_name_lower]
            
            # Water usage tips
            if crop_data['water_usage'] > 1000:
                tips.append("Use mulching to reduce water evaporation")
                tips.append("Implement rainwater harvesting")
            
            # Soil impact tips
            if crop_data['soil_impact'] > 0.5:
                tips.append("Practice minimum tillage")
                tips.append("Add organic matter to soil")
            
            # Pesticide use tips
            if crop_data['pesticide_use'] > 0.5:
                tips.append("Use neem-based pesticides")
                tips.append("Introduce beneficial insects")
            
            # General tips
            tips.append("Rotate crops to break pest cycles")
            tips.append("Use local seed varieties")
            tips.append("Monitor soil health regularly")
        
        return tips
    
    def _get_error_result(self) -> Dict[str, Any]:
        """Get error result when calculation fails"""
        return {
            'overall_score': 0,
            'rating': 'Unknown',
            'factor_scores': {},
            'recommendations': [],
            'environmental_impact': {},
            'error': 'Sustainability calculation failed'
        } 