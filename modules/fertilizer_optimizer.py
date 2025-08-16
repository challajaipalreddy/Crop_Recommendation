"""
Fertilizer Optimization Module
=============================

Optimizes fertilizer recommendations:
- Soil-based recommendations
- Cost estimation
- Vendor locations
- Application timing
- Environmental impact
"""

import json
import math
from typing import Dict, List, Any
from datetime import datetime, timedelta

class FertilizerOptimizer:
    def __init__(self):
        # Fertilizer types and their properties
        self.fertilizers = {
            'urea': {
                'nitrogen': 46,  # % N
                'phosphorus': 0,
                'potassium': 0,
                'price_per_kg': 15.0,
                'application_rate': 100,  # kg/ha
                'environmental_impact': 'medium'
            },
            'dap': {
                'nitrogen': 18,
                'phosphorus': 46,
                'potassium': 0,
                'price_per_kg': 25.0,
                'application_rate': 120,
                'environmental_impact': 'medium'
            },
            'npk_20_20_20': {
                'nitrogen': 20,
                'phosphorus': 20,
                'potassium': 20,
                'price_per_kg': 35.0,
                'application_rate': 150,
                'environmental_impact': 'low'
            },
            'potash': {
                'nitrogen': 0,
                'phosphorus': 0,
                'potassium': 60,
                'price_per_kg': 20.0,
                'application_rate': 50,
                'environmental_impact': 'low'
            },
            'organic_manure': {
                'nitrogen': 2,
                'phosphorus': 1,
                'potassium': 1,
                'price_per_kg': 5.0,
                'application_rate': 5000,
                'environmental_impact': 'very_low'
            }
        }
        
        # Vendor locations (simplified)
        self.vendors = {
            'agri_mart_1': {
                'name': 'AgriMart Center',
                'location': 'Mumbai Central',
                'coordinates': (19.0760, 72.8777),
                'phone': '+91-22-12345678',
                'rating': 4.5,
                'delivery': True
            },
            'krishi_seva_2': {
                'name': 'Krishi Seva Kendra',
                'location': 'Pune Station',
                'coordinates': (18.5204, 73.8567),
                'phone': '+91-20-87654321',
                'rating': 4.2,
                'delivery': True
            },
            'organic_store_3': {
                'name': 'Organic Farming Store',
                'location': 'Nashik Road',
                'coordinates': (19.9975, 73.7898),
                'phone': '+91-253-98765432',
                'rating': 4.8,
                'delivery': False
            }
        }
    
    def optimize_fertilizer(self, soil_params: Dict[str, float], crop_name: str) -> Dict[str, Any]:
        """Optimize fertilizer recommendations based on soil parameters and crop"""
        try:
            # Calculate nutrient requirements
            requirements = self._calculate_nutrient_requirements(soil_params, crop_name)
            
            # Generate fertilizer combinations
            combinations = self._generate_fertilizer_combinations(requirements)
            
            # Rank combinations by cost and efficiency
            ranked_combinations = self._rank_combinations(combinations)
            
            # Get best recommendation
            best_combination = ranked_combinations[0] if ranked_combinations else None
            
            # Calculate costs and environmental impact
            cost_analysis = self._calculate_costs(best_combination)
            environmental_impact = self._assess_environmental_impact(best_combination)
            
            # Get vendor recommendations
            vendor_recommendations = self._get_vendor_recommendations(best_combination)
            
            return {
                'soil_analysis': soil_params,
                'crop_requirements': requirements,
                'recommended_fertilizers': best_combination,
                'cost_analysis': cost_analysis,
                'environmental_impact': environmental_impact,
                'vendor_recommendations': vendor_recommendations,
                'application_schedule': self._generate_application_schedule(crop_name),
                'alternative_options': ranked_combinations[1:3] if len(ranked_combinations) > 1 else []
            }
            
        except Exception as e:
            print(f"Fertilizer optimization error: {e}")
            return self._get_default_recommendation()
    
    def _calculate_nutrient_requirements(self, soil_params: Dict[str, float], crop_name: str) -> Dict[str, float]:
        """Calculate nutrient requirements based on soil deficiency and crop needs"""
        # Get current soil levels
        current_n = soil_params.get('nitrogen', 0)
        current_p = soil_params.get('phosphorus', 0)
        current_k = soil_params.get('potassium', 0)
        
        # Define optimal levels for different crops
        crop_requirements = {
            'rice': {'N': 120, 'P': 60, 'K': 60},
            'wheat': {'N': 100, 'P': 50, 'K': 50},
            'maize': {'N': 150, 'P': 75, 'K': 75},
            'cotton': {'N': 100, 'P': 50, 'K': 50},
            'sugarcane': {'N': 200, 'P': 100, 'K': 100},
            'potato': {'N': 120, 'P': 60, 'K': 80},
            'tomato': {'N': 100, 'P': 50, 'K': 60}
        }
        
        # Get crop requirements
        crop_needs = crop_requirements.get(crop_name.lower(), {'N': 100, 'P': 50, 'K': 50})
        
        # Calculate deficiencies
        required_n = max(0, crop_needs['N'] - current_n)
        required_p = max(0, crop_needs['P'] - current_p)
        required_k = max(0, crop_needs['K'] - current_k)
        
        return {
            'nitrogen': required_n,
            'phosphorus': required_p,
            'potassium': required_k,
            'total_requirement': required_n + required_p + required_k
        }
    
    def _generate_fertilizer_combinations(self, requirements: Dict[str, float]) -> List[Dict[str, Any]]:
        """Generate possible fertilizer combinations to meet requirements"""
        combinations = []
        
        # Calculate required amounts for each fertilizer type
        for fert_name, fert_props in self.fertilizers.items():
            if requirements['nitrogen'] > 0 and fert_props['nitrogen'] > 0:
                # Calculate amount needed
                amount_needed = requirements['nitrogen'] / (fert_props['nitrogen'] / 100)
                cost = amount_needed * fert_props['price_per_kg']
                
                combinations.append({
                    'fertilizer': fert_name,
                    'amount_kg': amount_needed,
                    'cost': cost,
                    'nitrogen_provided': requirements['nitrogen'],
                    'phosphorus_provided': 0,
                    'potassium_provided': 0,
                    'efficiency': self._calculate_efficiency(amount_needed, requirements)
                })
        
        # Generate mixed combinations
        mixed_combinations = self._generate_mixed_combinations(requirements)
        combinations.extend(mixed_combinations)
        
        return combinations
    
    def _generate_mixed_combinations(self, requirements: Dict[str, float]) -> List[Dict[str, Any]]:
        """Generate mixed fertilizer combinations"""
        mixed_combinations = []
        
        # Example: Urea + DAP combination
        if requirements['nitrogen'] > 0 and requirements['phosphorus'] > 0:
            # Calculate urea for nitrogen
            urea_amount = requirements['nitrogen'] / (self.fertilizers['urea']['nitrogen'] / 100)
            urea_cost = urea_amount * self.fertilizers['urea']['price_per_kg']
            
            # Calculate DAP for phosphorus
            dap_amount = requirements['phosphorus'] / (self.fertilizers['dap']['phosphorus'] / 100)
            dap_cost = dap_amount * self.fertilizers['dap']['price_per_kg']
            
            mixed_combinations.append({
                'fertilizer': 'urea_dap_mix',
                'components': {
                    'urea': {'amount': urea_amount, 'cost': urea_cost},
                    'dap': {'amount': dap_amount, 'cost': dap_cost}
                },
                'total_cost': urea_cost + dap_cost,
                'nitrogen_provided': requirements['nitrogen'],
                'phosphorus_provided': requirements['phosphorus'],
                'potassium_provided': 0,
                'efficiency': self._calculate_efficiency(urea_amount + dap_amount, requirements)
            })
        
        return mixed_combinations
    
    def _calculate_efficiency(self, total_amount: float, requirements: Dict[str, float]) -> float:
        """Calculate efficiency of fertilizer combination"""
        total_requirement = requirements['total_requirement']
        if total_requirement == 0:
            return 1.0
        
        # Efficiency based on how well it meets requirements
        efficiency = min(1.0, total_requirement / total_amount)
        return efficiency
    
    def _rank_combinations(self, combinations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Rank fertilizer combinations by cost and efficiency"""
        for combo in combinations:
            # Calculate score based on cost and efficiency
            cost_score = 1.0 / (1.0 + combo['cost'] / 1000)  # Normalize cost
            efficiency_score = combo['efficiency']
            
            # Combined score (weighted)
            combo['score'] = 0.6 * cost_score + 0.4 * efficiency_score
        
        # Sort by score
        return sorted(combinations, key=lambda x: x['score'], reverse=True)
    
    def _calculate_costs(self, combination: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate detailed cost analysis"""
        if not combination:
            return {'total_cost': 0, 'cost_per_hectare': 0, 'breakdown': {}}
        
        total_cost = combination.get('total_cost', 0)
        area_hectares = 1.0  # Default area
        
        return {
            'total_cost': total_cost,
            'cost_per_hectare': total_cost / area_hectares,
            'breakdown': combination.get('components', {}),
            'area_hectares': area_hectares,
            'currency': 'INR'
        }
    
    def _assess_environmental_impact(self, combination: Dict[str, Any]) -> Dict[str, Any]:
        """Assess environmental impact of fertilizer combination"""
        if not combination:
            return {'impact': 'unknown', 'score': 0, 'recommendations': []}
        
        impact_scores = {
            'very_low': 1,
            'low': 2,
            'medium': 3,
            'high': 4
        }
        
        # Calculate average impact
        fertilizers_used = combination.get('components', {combination.get('fertilizer', '')]})
        total_impact = 0
        total_weight = 0
        
        for fert_name, fert_data in fertilizers_used.items():
            if isinstance(fert_data, dict) and 'amount' in fert_data:
                amount = fert_data['amount']
                impact = impact_scores.get(self.fertilizers.get(fert_name, {}).get('environmental_impact', 'medium'), 3)
                total_impact += impact * amount
                total_weight += amount
        
        avg_impact = total_impact / total_weight if total_weight > 0 else 3
        
        # Determine impact level
        if avg_impact <= 1.5:
            impact_level = 'very_low'
            recommendations = ['Excellent environmental choice']
        elif avg_impact <= 2.5:
            impact_level = 'low'
            recommendations = ['Good environmental choice']
        elif avg_impact <= 3.5:
            impact_level = 'medium'
            recommendations = ['Consider organic alternatives']
        else:
            impact_level = 'high'
            recommendations = ['Consider organic alternatives', 'Use with caution']
        
        return {
            'impact': impact_level,
            'score': avg_impact,
            'recommendations': recommendations
        }
    
    def _get_vendor_recommendations(self, combination: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get vendor recommendations based on fertilizer needs"""
        if not combination:
            return []
        
        # Rank vendors by rating and delivery availability
        ranked_vendors = []
        for vendor_id, vendor_info in self.vendors.items():
            score = vendor_info['rating']
            if vendor_info['delivery']:
                score += 0.5  # Bonus for delivery
            
            ranked_vendors.append({
                'id': vendor_id,
                'name': vendor_info['name'],
                'location': vendor_info['location'],
                'phone': vendor_info['phone'],
                'rating': vendor_info['rating'],
                'delivery': vendor_info['delivery'],
                'score': score
            })
        
        # Sort by score
        ranked_vendors.sort(key=lambda x: x['score'], reverse=True)
        
        return ranked_vendors[:3]  # Top 3 vendors
    
    def _generate_application_schedule(self, crop_name: str) -> Dict[str, Any]:
        """Generate fertilizer application schedule"""
        schedules = {
            'rice': {
                'basal': 'Apply 50% N, 100% P, 100% K at transplanting',
                'top_dress_1': 'Apply 25% N at 21 days after transplanting',
                'top_dress_2': 'Apply 25% N at panicle initiation'
            },
            'wheat': {
                'basal': 'Apply 50% N, 100% P, 100% K at sowing',
                'top_dress_1': 'Apply 25% N at crown root initiation',
                'top_dress_2': 'Apply 25% N at flowering'
            },
            'maize': {
                'basal': 'Apply 50% N, 100% P, 100% K at sowing',
                'top_dress_1': 'Apply 25% N at knee-high stage',
                'top_dress_2': 'Apply 25% N at tasseling'
            }
        }
        
        return schedules.get(crop_name.lower(), {
            'basal': 'Apply 50% N, 100% P, 100% K at sowing/transplanting',
            'top_dress_1': 'Apply 25% N at vegetative stage',
            'top_dress_2': 'Apply 25% N at reproductive stage'
        })
    
    def _get_default_recommendation(self) -> Dict[str, Any]:
        """Get default recommendation when optimization fails"""
        return {
            'soil_analysis': {},
            'crop_requirements': {'nitrogen': 100, 'phosphorus': 50, 'potassium': 50},
            'recommended_fertilizers': {
                'fertilizer': 'npk_20_20_20',
                'amount_kg': 150,
                'cost': 5250
            },
            'cost_analysis': {
                'total_cost': 5250,
                'cost_per_hectare': 5250,
                'currency': 'INR'
            },
            'environmental_impact': {
                'impact': 'low',
                'score': 2.0,
                'recommendations': ['Good environmental choice']
            },
            'vendor_recommendations': [],
            'application_schedule': {},
            'alternative_options': []
        } 