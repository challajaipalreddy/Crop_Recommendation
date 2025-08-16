"""
Market-Based Recommendation Module
================================

This module provides market-driven crop recommendations based on:
- Current market prices
- Expected yield predictions
- ROI calculations
- Regional price variations
- Seasonal price trends

Author: AgriSmart AI Team
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import json
import requests
from dataclasses import dataclass

@dataclass
class MarketData:
    """Data class for market information"""
    crop_name: str
    current_price: float  # per kg
    price_unit: str
    region: str
    season: str
    price_trend: str  # increasing, decreasing, stable
    demand_level: str  # high, medium, low
    supply_level: str  # high, medium, low

@dataclass
class YieldPrediction:
    """Data class for yield predictions"""
    crop_name: str
    expected_yield: float  # tons per hectare
    confidence_level: float  # 0-1
    factors: List[str]  # factors affecting yield

class MarketAnalysisEngine:
    """
    Market-Driven Crop Recommendation System
    
    Features:
    - Real-time price analysis
    - ROI calculations
    - Regional price variations
    - Seasonal trend analysis
    - Supply-demand dynamics
    """
    
    def __init__(self):
        self.market_data = self._initialize_market_data()
        self.yield_predictions = self._initialize_yield_predictions()
        self.regional_data = self._initialize_regional_data()
        
    def _initialize_market_data(self) -> Dict[str, MarketData]:
        """Initialize market price database"""
        market_data = {
            'rice': MarketData('Rice', 25.0, '₹/kg', 'All India', 'kharif', 'stable', 'high', 'medium'),
            'maize': MarketData('Maize', 18.0, '₹/kg', 'All India', 'kharif', 'increasing', 'high', 'low'),
            'wheat': MarketData('Wheat', 22.0, '₹/kg', 'All India', 'rabi', 'stable', 'high', 'medium'),
            'lentil': MarketData('Lentil', 65.0, '₹/kg', 'All India', 'rabi', 'increasing', 'medium', 'low'),
            'chickpea': MarketData('Chickpea', 55.0, '₹/kg', 'All India', 'rabi', 'increasing', 'high', 'low'),
            'blackgram': MarketData('Blackgram', 45.0, '₹/kg', 'All India', 'kharif', 'stable', 'medium', 'medium'),
            'mungbean': MarketData('Mungbean', 50.0, '₹/kg', 'All India', 'zaid', 'increasing', 'medium', 'low'),
            'pigeonpea': MarketData('Pigeonpea', 40.0, '₹/kg', 'All India', 'kharif', 'stable', 'medium', 'medium'),
            'kidneybeans': MarketData('Kidneybeans', 60.0, '₹/kg', 'All India', 'rabi', 'increasing', 'high', 'low'),
            'cotton': MarketData('Cotton', 35.0, '₹/kg', 'All India', 'kharif', 'increasing', 'high', 'low'),
            'jute': MarketData('Jute', 15.0, '₹/kg', 'All India', 'kharif', 'stable', 'medium', 'high'),
            'coffee': MarketData('Coffee', 120.0, '₹/kg', 'All India', 'perennial', 'increasing', 'high', 'low'),
            'coconut': MarketData('Coconut', 8.0, '₹/piece', 'All India', 'perennial', 'stable', 'medium', 'medium'),
            'groundnut': MarketData('Groundnut', 45.0, '₹/kg', 'All India', 'kharif', 'increasing', 'high', 'low'),
            'sunflower': MarketData('Sunflower', 35.0, '₹/kg', 'All India', 'rabi', 'stable', 'medium', 'medium'),
            'tomato': MarketData('Tomato', 30.0, '₹/kg', 'All India', 'rabi', 'volatile', 'high', 'medium'),
            'potato': MarketData('Potato', 12.0, '₹/kg', 'All India', 'rabi', 'stable', 'high', 'medium'),
            'onion': MarketData('Onion', 20.0, '₹/kg', 'All India', 'rabi', 'volatile', 'high', 'medium'),
            'mango': MarketData('Mango', 40.0, '₹/kg', 'All India', 'perennial', 'stable', 'high', 'medium'),
            'banana': MarketData('Banana', 25.0, '₹/kg', 'All India', 'perennial', 'stable', 'high', 'high'),
            'papaya': MarketData('Papaya', 15.0, '₹/kg', 'All India', 'perennial', 'stable', 'medium', 'medium'),
        }
        return market_data
    
    def _initialize_yield_predictions(self) -> Dict[str, YieldPrediction]:
        """Initialize yield prediction database"""
        yield_data = {
            'rice': YieldPrediction('Rice', 4.5, 0.85, ['water_availability', 'soil_fertility', 'climate']),
            'maize': YieldPrediction('Maize', 3.2, 0.80, ['soil_fertility', 'rainfall', 'temperature']),
            'wheat': YieldPrediction('Wheat', 3.8, 0.82, ['soil_fertility', 'irrigation', 'temperature']),
            'lentil': YieldPrediction('Lentil', 1.2, 0.75, ['soil_fertility', 'rainfall', 'pest_control']),
            'chickpea': YieldPrediction('Chickpea', 1.5, 0.78, ['soil_fertility', 'rainfall', 'temperature']),
            'blackgram': YieldPrediction('Blackgram', 1.0, 0.72, ['soil_fertility', 'rainfall', 'pest_control']),
            'mungbean': YieldPrediction('Mungbean', 0.8, 0.70, ['soil_fertility', 'rainfall', 'temperature']),
            'pigeonpea': YieldPrediction('Pigeonpea', 1.8, 0.75, ['soil_fertility', 'rainfall', 'pest_control']),
            'kidneybeans': YieldPrediction('Kidneybeans', 1.2, 0.73, ['soil_fertility', 'rainfall', 'temperature']),
            'cotton': YieldPrediction('Cotton', 2.5, 0.78, ['soil_fertility', 'irrigation', 'pest_control']),
            'jute': YieldPrediction('Jute', 3.0, 0.80, ['soil_fertility', 'rainfall', 'temperature']),
            'coffee': YieldPrediction('Coffee', 0.8, 0.85, ['soil_fertility', 'climate', 'management']),
            'coconut': YieldPrediction('Coconut', 120.0, 0.90, ['soil_fertility', 'climate', 'management']),  # pieces per tree
            'groundnut': YieldPrediction('Groundnut', 2.0, 0.75, ['soil_fertility', 'rainfall', 'pest_control']),
            'sunflower': YieldPrediction('Sunflower', 1.5, 0.78, ['soil_fertility', 'rainfall', 'temperature']),
            'tomato': YieldPrediction('Tomato', 25.0, 0.80, ['soil_fertility', 'irrigation', 'pest_control']),
            'potato': YieldPrediction('Potato', 20.0, 0.82, ['soil_fertility', 'irrigation', 'temperature']),
            'onion': YieldPrediction('Onion', 15.0, 0.78, ['soil_fertility', 'irrigation', 'temperature']),
            'mango': YieldPrediction('Mango', 8.0, 0.85, ['soil_fertility', 'climate', 'management']),
            'banana': YieldPrediction('Banana', 30.0, 0.88, ['soil_fertility', 'irrigation', 'management']),
            'papaya': YieldPrediction('Papaya', 40.0, 0.82, ['soil_fertility', 'irrigation', 'management']),
        }
        return yield_data
    
    def _initialize_regional_data(self) -> Dict[str, Dict]:
        """Initialize regional price variations"""
        return {
            'North': {
                'rice': 1.1, 'wheat': 1.05, 'maize': 1.0, 'lentil': 1.15, 'chickpea': 1.1
            },
            'South': {
                'rice': 1.05, 'wheat': 1.1, 'maize': 0.95, 'lentil': 1.0, 'chickpea': 1.05
            },
            'East': {
                'rice': 0.95, 'wheat': 1.0, 'maize': 1.05, 'lentil': 1.1, 'chickpea': 1.0
            },
            'West': {
                'rice': 1.0, 'wheat': 1.05, 'maize': 1.1, 'lentil': 1.05, 'chickpea': 1.1
            }
        }
    
    def calculate_roi(self, 
                     crop_name: str, 
                     soil_params: Dict[str, float],
                     region: str = 'All India',
                     area_hectares: float = 1.0) -> Dict[str, float]:
        """
        Calculate Return on Investment for a crop
        
        Args:
            crop_name: Name of the crop
            soil_params: Soil parameters affecting yield
            region: Geographic region for price adjustment
            area_hectares: Farm area in hectares
            
        Returns:
            Dictionary with ROI calculations
        """
        if crop_name.lower() not in self.market_data:
            return {'error': f'Market data not available for {crop_name}'}
        
        market_info = self.market_data[crop_name.lower()]
        yield_info = self.yield_predictions[crop_name.lower()]
        
        # Adjust yield based on soil parameters
        adjusted_yield = self._adjust_yield_for_soil(yield_info, soil_params)
        
        # Adjust price for region
        regional_price = self._get_regional_price(market_info, region)
        
        # Calculate revenue
        total_yield = adjusted_yield * area_hectares
        revenue = total_yield * regional_price
        
        # Estimate costs (simplified model)
        costs = self._estimate_production_costs(crop_name, area_hectares, soil_params)
        
        # Calculate profit and ROI
        profit = revenue - costs
        roi_percentage = (profit / costs) * 100 if costs > 0 else 0
        
        return {
            'crop_name': crop_name,
            'expected_yield_per_hectare': adjusted_yield,
            'total_yield': total_yield,
            'price_per_unit': regional_price,
            'total_revenue': revenue,
            'total_costs': costs,
            'profit': profit,
            'roi_percentage': roi_percentage,
            'confidence_level': yield_info.confidence_level
        }
    
    def _adjust_yield_for_soil(self, yield_info: YieldPrediction, soil_params: Dict[str, float]) -> float:
        """Adjust yield prediction based on soil parameters"""
        base_yield = yield_info.expected_yield
        adjustment_factor = 1.0
        
        # Nitrogen effect
        if soil_params.get('N', 0) > 80:
            adjustment_factor *= 1.2
        elif soil_params.get('N', 0) > 50:
            adjustment_factor *= 1.1
        elif soil_params.get('N', 0) < 30:
            adjustment_factor *= 0.8
        
        # Phosphorus effect
        if soil_params.get('P', 0) > 60:
            adjustment_factor *= 1.15
        elif soil_params.get('P', 0) > 40:
            adjustment_factor *= 1.05
        elif soil_params.get('P', 0) < 20:
            adjustment_factor *= 0.85
        
        # pH effect
        ph = soil_params.get('pH', 6.5)
        if 6.0 <= ph <= 7.5:
            adjustment_factor *= 1.1
        elif ph < 5.5 or ph > 8.0:
            adjustment_factor *= 0.7
        
        return base_yield * adjustment_factor
    
    def _get_regional_price(self, market_info: MarketData, region: str) -> float:
        """Get region-adjusted price"""
        base_price = market_info.current_price
        
        if region in self.regional_data and market_info.crop_name.lower() in self.regional_data[region]:
            regional_multiplier = self.regional_data[region][market_info.crop_name.lower()]
            return base_price * regional_multiplier
        
        return base_price
    
    def _estimate_production_costs(self, crop_name: str, area_hectares: float, soil_params: Dict[str, float]) -> float:
        """Estimate production costs per hectare"""
        # Base costs per hectare (simplified model)
        base_costs = {
            'rice': 25000, 'maize': 20000, 'wheat': 22000, 'lentil': 15000, 'chickpea': 18000,
            'blackgram': 12000, 'mungbean': 10000, 'pigeonpea': 16000, 'kidneybeans': 14000,
            'cotton': 30000, 'jute': 18000, 'coffee': 50000, 'coconut': 8000, 'groundnut': 20000,
            'sunflower': 18000, 'tomato': 35000, 'potato': 25000, 'onion': 20000,
            'mango': 40000, 'banana': 30000, 'papaya': 25000
        }
        
        base_cost = base_costs.get(crop_name.lower(), 20000)
        
        # Adjust costs based on soil fertility (more fertilizer needed for poor soil)
        if soil_params.get('N', 0) < 30 or soil_params.get('P', 0) < 20:
            base_cost *= 1.3  # 30% more for poor soil
        elif soil_params.get('N', 0) > 80 and soil_params.get('P', 0) > 60:
            base_cost *= 0.9  # 10% less for good soil
        
        return base_cost * area_hectares
    
    def get_market_recommendations(self, 
                                 soil_params: Dict[str, float],
                                 region: str = 'All India',
                                 area_hectares: float = 1.0,
                                 max_crops: int = 5) -> Dict:
        """
        Get market-based crop recommendations
        
        Args:
            soil_params: Soil parameters
            region: Geographic region
            area_hectares: Farm area
            max_crops: Maximum number of recommendations
            
        Returns:
            Dictionary with market recommendations
        """
        roi_results = []
        
        for crop_name in self.market_data.keys():
            roi_data = self.calculate_roi(crop_name, soil_params, region, area_hectares)
            if 'error' not in roi_data:
                roi_results.append(roi_data)
        
        # Sort by ROI and select top recommendations
        roi_results.sort(key=lambda x: x['roi_percentage'], reverse=True)
        top_recommendations = roi_results[:max_crops]
        
        # Add market insights
        market_insights = self._generate_market_insights(top_recommendations)
        
        return {
            'recommendations': top_recommendations,
            'market_insights': market_insights,
            'analysis_date': datetime.now().isoformat(),
            'region': region,
            'area_hectares': area_hectares
        }
    
    def _generate_market_insights(self, recommendations: List[Dict]) -> Dict:
        """Generate market insights and trends"""
        insights = {
            'high_profit_crops': [],
            'stable_crops': [],
            'trending_crops': [],
            'risk_assessment': {},
            'market_trends': []
        }
        
        for rec in recommendations:
            crop_name = rec['crop_name']
            market_info = self.market_data[crop_name.lower()]
            
            # High profit crops
            if rec['roi_percentage'] > 50:
                insights['high_profit_crops'].append({
                    'crop': crop_name,
                    'roi': rec['roi_percentage'],
                    'reason': 'High market demand and good yield potential'
                })
            
            # Stable crops
            if market_info.price_trend == 'stable' and rec['roi_percentage'] > 30:
                insights['stable_crops'].append({
                    'crop': crop_name,
                    'roi': rec['roi_percentage'],
                    'reason': 'Stable prices with consistent returns'
                })
            
            # Trending crops
            if market_info.price_trend == 'increasing':
                insights['trending_crops'].append({
                    'crop': crop_name,
                    'price_trend': market_info.price_trend,
                    'demand': market_info.demand_level,
                    'reason': 'Increasing prices indicate growing demand'
                })
            
            # Risk assessment
            if market_info.price_trend == 'volatile':
                insights['risk_assessment'][crop_name] = 'High price volatility - consider hedging'
            elif market_info.supply_level == 'low':
                insights['risk_assessment'][crop_name] = 'Low supply - good for prices but may face input shortages'
        
        return insights
    
    def get_price_forecast(self, crop_name: str, months_ahead: int = 6) -> Dict:
        """Get price forecast for a crop (simplified model)"""
        if crop_name.lower() not in self.market_data:
            return {'error': f'Forecast not available for {crop_name}'}
        
        market_info = self.market_data[crop_name.lower()]
        current_price = market_info.current_price
        
        # Simple trend-based forecast
        if market_info.price_trend == 'increasing':
            monthly_increase = 0.02  # 2% monthly increase
            forecast_prices = [current_price * (1 + monthly_increase * i) for i in range(months_ahead + 1)]
        elif market_info.price_trend == 'decreasing':
            monthly_decrease = 0.015  # 1.5% monthly decrease
            forecast_prices = [current_price * (1 - monthly_decrease * i) for i in range(months_ahead + 1)]
        else:
            # Stable prices with slight seasonal variation
            forecast_prices = [current_price * (1 + 0.005 * np.sin(i * np.pi / 6)) for i in range(months_ahead + 1)]
        
        return {
            'crop_name': crop_name,
            'current_price': current_price,
            'price_trend': market_info.price_trend,
            'forecast_prices': forecast_prices,
            'confidence': 'medium' if market_info.price_trend == 'stable' else 'low'
        }

# Example usage and testing
if __name__ == "__main__":
    market_engine = MarketAnalysisEngine()
    
    # Test ROI calculation
    soil_params = {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5}
    roi = market_engine.calculate_roi('rice', soil_params)
    print("ROI Calculation:", json.dumps(roi, indent=2))
    
    # Test market recommendations
    recommendations = market_engine.get_market_recommendations(soil_params)
    print("Market Recommendations:", json.dumps(recommendations, indent=2))
    
    # Test price forecast
    forecast = market_engine.get_price_forecast('rice')
    print("Price Forecast:", json.dumps(forecast, indent=2)) 