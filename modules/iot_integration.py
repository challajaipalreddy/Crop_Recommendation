"""
IoT Integration Module
=====================

Handles IoT sensor data collection:
- Soil sensors (moisture, pH, N, P, K)
- Weather sensors (temperature, humidity, rainfall)
- Real-time data processing
- Data validation and cleaning
- API integration
"""

import requests
import json
import time
from typing import Dict, List, Any
from datetime import datetime, timedelta
import random

class IoTDataCollector:
    def __init__(self):
        self.api_key = "your_weather_api_key"  # Replace with actual API key
        self.sensor_data = {}
        self.last_update = None
        
        # Sensor configurations
        self.sensor_configs = {
            'soil_moisture': {'unit': '%', 'range': (0, 100)},
            'soil_ph': {'unit': 'pH', 'range': (3.5, 10)},
            'soil_nitrogen': {'unit': 'kg/ha', 'range': (0, 200)},
            'soil_phosphorus': {'unit': 'kg/ha', 'range': (5, 145)},
            'soil_potassium': {'unit': 'kg/ha', 'range': (5, 205)},
            'temperature': {'unit': '°C', 'range': (8.8, 43.7)},
            'humidity': {'unit': '%', 'range': (14.3, 100)},
            'rainfall': {'unit': 'mm', 'range': (20.2, 300)}
        }
    
    def get_soil_data(self) -> Dict[str, Any]:
        """Get real-time soil sensor data"""
        try:
            # Simulate IoT sensor data (replace with actual sensor integration)
            soil_data = {
                'moisture': self._simulate_sensor_reading('soil_moisture'),
                'ph': self._simulate_sensor_reading('soil_ph'),
                'nitrogen': self._simulate_sensor_reading('soil_nitrogen'),
                'phosphorus': self._simulate_sensor_reading('soil_phosphorus'),
                'potassium': self._simulate_sensor_reading('soil_potassium'),
                'timestamp': datetime.now().isoformat(),
                'location': 'Field_001',
                'sensor_status': 'active'
            }
            
            return soil_data
            
        except Exception as e:
            print(f"Soil data collection error: {e}")
            return self._get_fallback_soil_data()
    
    def get_weather_data(self) -> Dict[str, Any]:
        """Get real-time weather data from API"""
        try:
            # Use OpenWeatherMap API (replace with your preferred API)
            city = "Mumbai"  # Default city
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                weather_data = response.json()
                
                return {
                    'temperature': weather_data['main']['temp'],
                    'humidity': weather_data['main']['humidity'],
                    'rainfall': weather_data.get('rain', {}).get('1h', 0),
                    'pressure': weather_data['main']['pressure'],
                    'wind_speed': weather_data['wind']['speed'],
                    'description': weather_data['weather'][0]['description'],
                    'timestamp': datetime.now().isoformat(),
                    'location': city
                }
            else:
                return self._get_fallback_weather_data()
                
        except Exception as e:
            print(f"Weather data collection error: {e}")
            return self._get_fallback_weather_data()
    
    def get_combined_data(self) -> Dict[str, Any]:
        """Get combined soil and weather data"""
        soil_data = self.get_soil_data()
        weather_data = self.get_weather_data()
        
        combined_data = {
            'soil': soil_data,
            'weather': weather_data,
            'timestamp': datetime.now().isoformat(),
            'data_quality': self._assess_data_quality(soil_data, weather_data)
        }
        
        return combined_data
    
    def _simulate_sensor_reading(self, sensor_type: str) -> float:
        """Simulate sensor reading with realistic values"""
        config = self.sensor_configs.get(sensor_type, {'range': (0, 100)})
        min_val, max_val = config['range']
        
        # Add some realistic variation
        base_value = (min_val + max_val) / 2
        variation = random.uniform(-0.1, 0.1) * (max_val - min_val)
        
        return max(min_val, min(max_val, base_value + variation))
    
    def _get_fallback_soil_data(self) -> Dict[str, Any]:
        """Get fallback soil data when sensors are unavailable"""
        return {
            'moisture': 65.0,
            'ph': 6.8,
            'nitrogen': 85.0,
            'phosphorus': 45.0,
            'potassium': 120.0,
            'timestamp': datetime.now().isoformat(),
            'location': 'Field_001',
            'sensor_status': 'fallback'
        }
    
    def _get_fallback_weather_data(self) -> Dict[str, Any]:
        """Get fallback weather data when API is unavailable"""
        return {
            'temperature': 28.5,
            'humidity': 75.0,
            'rainfall': 0.0,
            'pressure': 1013.0,
            'wind_speed': 5.2,
            'description': 'clear sky',
            'timestamp': datetime.now().isoformat(),
            'location': 'Mumbai'
        }
    
    def _assess_data_quality(self, soil_data: Dict, weather_data: Dict) -> str:
        """Assess the quality of collected data"""
        quality_score = 0
        total_checks = 0
        
        # Check soil data quality
        for key, value in soil_data.items():
            if isinstance(value, (int, float)) and key != 'timestamp':
                total_checks += 1
                if value >= 0:  # Basic validity check
                    quality_score += 1
        
        # Check weather data quality
        for key, value in weather_data.items():
            if isinstance(value, (int, float)) and key not in ['timestamp', 'location']:
                total_checks += 1
                if value >= 0:  # Basic validity check
                    quality_score += 1
        
        quality_percentage = (quality_score / total_checks * 100) if total_checks > 0 else 0
        
        if quality_percentage >= 90:
            return 'excellent'
        elif quality_percentage >= 75:
            return 'good'
        elif quality_percentage >= 50:
            return 'fair'
        else:
            return 'poor'
    
    def validate_sensor_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate sensor data against expected ranges"""
        validation_result = {
            'valid': True,
            'warnings': [],
            'errors': []
        }
        
        for sensor_type, value in data.items():
            if sensor_type in self.sensor_configs and isinstance(value, (int, float)):
                min_val, max_val = self.sensor_configs[sensor_type]['range']
                
                if value < min_val or value > max_val:
                    validation_result['valid'] = False
                    validation_result['errors'].append(
                        f"{sensor_type}: {value} is outside range [{min_val}, {max_val}]"
                    )
                elif value < min_val * 1.1 or value > max_val * 0.9:
                    validation_result['warnings'].append(
                        f"{sensor_type}: {value} is near the limit"
                    )
        
        return validation_result
    
    def get_historical_data(self, hours: int = 24) -> List[Dict[str, Any]]:
        """Get historical sensor data for the specified hours"""
        historical_data = []
        
        for i in range(hours):
            timestamp = datetime.now() - timedelta(hours=i)
            data_point = {
                'timestamp': timestamp.isoformat(),
                'soil': self._simulate_sensor_reading('soil_moisture'),
                'temperature': self._simulate_sensor_reading('temperature'),
                'humidity': self._simulate_sensor_reading('humidity')
            }
            historical_data.append(data_point)
        
        return historical_data
    
    def get_sensor_status(self) -> Dict[str, Any]:
        """Get status of all IoT sensors"""
        return {
            'soil_moisture_sensor': 'active',
            'ph_sensor': 'active',
            'nitrogen_sensor': 'active',
            'phosphorus_sensor': 'active',
            'potassium_sensor': 'active',
            'temperature_sensor': 'active',
            'humidity_sensor': 'active',
            'rainfall_sensor': 'active',
            'last_maintenance': '2024-01-15',
            'next_maintenance': '2024-04-15',
            'battery_level': 85,
            'signal_strength': 'strong'
        } 