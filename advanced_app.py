"""
AI-Driven Inclusive Crop Recommendation System
============================================

A comprehensive 1-year capstone project featuring:
- Multilingual Input Support (Regional Indian + English)
- Sign Language Input via Webcam
- IoT Soil & Weather Data Integration
- Pest & Disease Detection via CNN
- Fertilizer Optimization with Cost Estimation
- Offline Mode for Rural Areas
- Visual Dashboard for Farmers
- Farmer-to-Farmer Knowledge Sharing
- Sustainability Scoring

Author: AI/ML Capstone Project Team
"""

from flask import Flask, request, render_template, jsonify, session, redirect, url_for
import numpy as np
import pandas as pd
import pickle
import json
import os
import cv2
import base64
from datetime import datetime, timedelta
from typing import Dict, List, Any
import requests
from PIL import Image
import io
import sqlite3
from googletrans import Translator
import speech_recognition as sr
from gtts import gTTS
import tempfile
import threading
import time

# Import our advanced modules
from modules.crop_rotation import CropRotationPlanner
from modules.market_analysis import MarketAnalysisEngine
from modules.pest_disease_alert import PestDiseaseAlertEngine
from modules.explainable_ai import ExplainableAI
from modules.multilingual_support import MultilingualSupport
from modules.sign_language import SignLanguageProcessor
from modules.iot_integration import IoTDataCollector
from modules.pest_detection import PestDetectionModel
from modules.fertilizer_optimizer import FertilizerOptimizer
from modules.offline_manager import OfflineManager
from modules.dashboard_generator import DashboardGenerator
from modules.knowledge_sharing import KnowledgeSharing
from modules.sustainability_scorer import SustainabilityScorer

# Initialize Flask app
app = Flask(__name__, template_folder='templates')
app.secret_key = 'inclusive_crop_ai_secret_key_2024'

# Initialize all advanced modules
crop_rotation_planner = CropRotationPlanner()
market_engine = MarketAnalysisEngine()
pest_alert_engine = PestDiseaseAlertEngine()
xai_engine = ExplainableAI()
multilingual_support = MultilingualSupport()
sign_processor = SignLanguageProcessor()
iot_collector = IoTDataCollector()
pest_detector = PestDetectionModel()
fertilizer_optimizer = FertilizerOptimizer()
offline_manager = OfflineManager()
dashboard_generator = DashboardGenerator()
knowledge_sharing = KnowledgeSharing()
sustainability_scorer = SustainabilityScorer()

# Load the enhanced model
model = pickle.load(open('model.pkl', 'rb'))
sc = pickle.load(open('standscaler.pkl', 'rb'))
ms = pickle.load(open('minmaxscaler.pkl', 'rb'))

# Define valid ranges for each parameter
PARAMETER_RANGES = {
    'Nitrogen': {'min': 0, 'max': 200, 'unit': 'kg/ha'},
    'Phosporus': {'min': 5, 'max': 145, 'unit': 'kg/ha'},
    'Potassium': {'min': 5, 'max': 205, 'unit': 'kg/ha'},
    'Temperature': {'min': 8.8, 'max': 43.7, 'unit': '°C'},
    'Humidity': {'min': 14.3, 'max': 100, 'unit': '%'},
    'Ph': {'min': 3.5, 'max': 10, 'unit': 'pH'},
    'Rainfall': {'min': 20.2, 'max': 300, 'unit': 'mm'}
}

# Supported languages
SUPPORTED_LANGUAGES = {
    'en': 'English',
    'hi': 'हिंदी (Hindi)',
    'bn': 'বাংলা (Bengali)',
    'te': 'తెలుగు (Telugu)',
    'ta': 'தமிழ் (Tamil)',
    'mr': 'मराठी (Marathi)',
    'gu': 'ગુજરાતી (Gujarati)',
    'kn': 'ಕನ್ನಡ (Kannada)',
    'ml': 'മലയാളം (Malayalam)',
    'pa': 'ਪੰਜਾਬੀ (Punjabi)',
    'or': 'ଓଡ଼ିଆ (Odia)',
    'as': 'অসমীয়া (Assamese)'
}

def validate_inputs(form_data):
    """Validate all input parameters against their defined ranges"""
    errors = []
    
    for param_name, param_info in PARAMETER_RANGES.items():
        try:
            value = float(form_data.get(param_name, ''))
            if value < param_info['min'] or value > param_info['max']:
                errors.append(f"❌ {param_name}: Must be between {param_info['min']} and {param_info['max']} {param_info['unit']}")
        except (ValueError, TypeError):
            errors.append(f"❌ {param_name}: Must be a valid number")
    
    return errors

@app.route('/')
def index():
    """Main page with all inclusive features"""
    return render_template("inclusive_index.html", 
                         parameter_ranges=PARAMETER_RANGES,
                         languages=SUPPORTED_LANGUAGES)

@app.route('/multilingual')
def multilingual_page():
    """Multilingual input page"""
    return render_template("multilingual.html", 
                         parameter_ranges=PARAMETER_RANGES,
                         languages=SUPPORTED_LANGUAGES)

@app.route('/sign_language')
def sign_language_page():
    """Sign language input page"""
    return render_template("sign_language.html", 
                         parameter_ranges=PARAMETER_RANGES)

@app.route('/pest_detection')
def pest_detection_page():
    """Pest and disease detection page"""
    return render_template("pest_detection.html")

@app.route('/fertilizer_optimizer')
def fertilizer_optimizer_page():
    """Fertilizer optimization page"""
    return render_template("fertilizer_optimizer.html")

@app.route('/dashboard')
def dashboard_page():
    """Visual dashboard page"""
    return render_template("dashboard.html")

@app.route('/knowledge_sharing')
def knowledge_sharing_page():
    """Farmer knowledge sharing page"""
    return render_template("knowledge_sharing.html")

@app.route('/offline_mode')
def offline_mode_page():
    """Offline mode page"""
    return render_template("offline_mode.html")

@app.route('/api/translate', methods=['POST'])
def translate_input():
    """Translate input text to English for processing"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        source_lang = data.get('source_lang', 'en')
        
        if source_lang == 'en':
            translated_text = text
        else:
            translated_text = multilingual_support.translate_text(text, source_lang, 'en')
        
        return jsonify({
            'success': True,
            'translated_text': translated_text,
            'source_lang': source_lang
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/sign_language', methods=['POST'])
def process_sign_language():
    """Process sign language input"""
    try:
        data = request.get_json()
        gesture_data = data.get('gesture_data', {})
        
        # Process sign language gestures
        processed_values = sign_processor.process_gestures(gesture_data)
        
        return jsonify({
            'success': True,
            'processed_values': processed_values
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/iot_data', methods=['GET'])
def get_iot_data():
    """Get real-time IoT sensor data"""
    try:
        # Collect IoT data
        soil_data = iot_collector.get_soil_data()
        weather_data = iot_collector.get_weather_data()
        
        return jsonify({
            'success': True,
            'soil_data': soil_data,
            'weather_data': weather_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/pest_detection', methods=['POST'])
def detect_pest():
    """Detect pest/disease from uploaded image"""
    try:
        # Get image data
        image_data = request.files['image']
        image = Image.open(image_data.stream)
        
        # Detect pest/disease
        detection_result = pest_detector.detect_pest(image)
        
        return jsonify({
            'success': True,
            'detection_result': detection_result
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/fertilizer_optimization', methods=['POST'])
def optimize_fertilizer():
    """Optimize fertilizer recommendations"""
    try:
        data = request.get_json()
        soil_params = data.get('soil_params', {})
        crop_name = data.get('crop_name', '')
        
        # Get fertilizer optimization
        fertilizer_plan = fertilizer_optimizer.optimize_fertilizer(soil_params, crop_name)
        
        return jsonify({
            'success': True,
            'fertilizer_plan': fertilizer_plan
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/sustainability_score', methods=['POST'])
def calculate_sustainability():
    """Calculate sustainability score for recommendation"""
    try:
        data = request.get_json()
        crop_params = data.get('crop_params', {})
        soil_params = data.get('soil_params', {})
        
        # Calculate sustainability score
        sustainability_score = sustainability_scorer.calculate_score(crop_params, soil_params)
        
        return jsonify({
            'success': True,
            'sustainability_score': sustainability_score
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/knowledge_share', methods=['POST'])
def share_knowledge():
    """Share farmer knowledge"""
    try:
        data = request.get_json()
        farmer_id = data.get('farmer_id', '')
        message = data.get('message', '')
        language = data.get('language', 'en')
        
        # Share knowledge
        result = knowledge_sharing.share_knowledge(farmer_id, message, language)
        
        return jsonify({
            'success': True,
            'result': result
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/offline_sync', methods=['POST'])
def sync_offline_data():
    """Sync offline data to server"""
    try:
        data = request.get_json()
        offline_data = data.get('offline_data', [])
        
        # Sync offline data
        sync_result = offline_manager.sync_data(offline_data)
        
        return jsonify({
            'success': True,
            'sync_result': sync_result
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/generate_dashboard', methods=['POST'])
def generate_dashboard():
    """Generate visual dashboard"""
    try:
        data = request.get_json()
        farmer_id = data.get('farmer_id', '')
        language = data.get('language', 'en')
        
        # Generate dashboard
        dashboard_data = dashboard_generator.generate_dashboard(farmer_id, language)
        
        return jsonify({
            'success': True,
            'dashboard_data': dashboard_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route("/predict", methods=['POST'])
def predict():
    """Enhanced prediction endpoint with all inclusive features"""
    try:
        # Get language preference
        language = request.form.get('language', 'en')
        
        # Validate inputs first
        validation_errors = validate_inputs(request.form)
        if validation_errors:
            return render_template('inclusive_index.html', 
                                error="\n".join(validation_errors),
                                parameter_ranges=PARAMETER_RANGES,
                                languages=SUPPORTED_LANGUAGES)

        # Get form values
        N = float(request.form['Nitrogen'])
        P = float(request.form['Phosporus'])
        K = float(request.form['Potassium'])
        temp = float(request.form['Temperature'])
        humidity = float(request.form['Humidity'])
        ph = float(request.form['Ph'])
        rainfall = float(request.form['Rainfall'])

        # Prepare input data
        feature_list = [N, P, K, temp, humidity, ph, rainfall]
        single_pred = np.array(feature_list).reshape(1, -1)

        # Scale features
        scaled_features = ms.transform(single_pred)
        final_features = sc.transform(scaled_features)
        prediction = model.predict(final_features)

        crop_dict = {
            1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 
            6: "Papaya", 7: "Orange", 8: "Apple", 9: "Muskmelon", 
            10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
            14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 
            18: "Mothbeans", 19: "Pigeonpeas", 20: "Kidneybeans", 
            21: "Chickpea", 22: "Coffee"
        }

        if prediction[0] in crop_dict:
            crop = crop_dict[prediction[0]]
            crop_name = crop.lower().strip()
            
            # Prepare input features for advanced analysis
            input_features = {
                'N': N, 'P': P, 'K': K, 'temperature': temp, 
                'humidity': humidity, 'ph': ph, 'rainfall': rainfall
            }
            
            # Get comprehensive analysis
            analysis = get_comprehensive_analysis(input_features, crop, language)
            
            return render_template('inclusive_index.html', 
                                result=f"🌾 {crop} is the optimal crop for your soil and climate conditions!",
                                crop_name=crop_name,
                                error=None,
                                parameter_ranges=PARAMETER_RANGES,
                                languages=SUPPORTED_LANGUAGES,
                                analysis=analysis,
                                language=language)
        else:
            error = "🤖 AI Analysis: Could not determine the optimal crop with the provided parameters."
            return render_template('inclusive_index.html', 
                                error=error,
                                parameter_ranges=PARAMETER_RANGES,
                                languages=SUPPORTED_LANGUAGES)

    except Exception as e:
        error = "⚠️ An error occurred during AI analysis. Please verify your input parameters."
        return render_template('inclusive_index.html', 
                            error=error,
                            parameter_ranges=PARAMETER_RANGES,
                            languages=SUPPORTED_LANGUAGES)

def get_comprehensive_analysis(input_features: Dict[str, float], recommended_crop: str, language: str) -> Dict[str, Any]:
    """Get comprehensive analysis with all features"""
    analysis = {
        'crop_rotation': None,
        'market_analysis': None,
        'pest_alerts': None,
        'xai_explanation': None,
        'sowing_calendar': None,
        'fertilizer_plan': None,
        'sustainability_score': None,
        'iot_data': None,
        'multilingual_summary': None
    }
    
    try:
        # 1. Crop Rotation Analysis
        soil_params = {k.lower(): v for k, v in input_features.items()}
        rotation_plan = crop_rotation_planner.generate_rotation_plan(
            recommended_crop, soil_params, seasons=3
        )
        analysis['crop_rotation'] = rotation_plan
        
        # 2. Market Analysis
        market_recommendations = market_engine.get_market_recommendations(
            soil_params, region='All India', area_hectares=1.0
        )
        analysis['market_analysis'] = market_recommendations
        
        # 3. Pest & Disease Alerts
        env_params = {
            'temperature': input_features['temperature'],
            'humidity': input_features['humidity'],
            'rainfall': input_features['rainfall']
        }
        pest_analysis = pest_alert_engine.assess_risk(recommended_crop, env_params)
        analysis['pest_alerts'] = pest_analysis
        
        # 4. Explainable AI
        xai_explanation = xai_engine.explain_prediction(input_features)
        analysis['xai_explanation'] = xai_explanation
        
        # 5. Sowing Calendar
        sowing_calendar = generate_sowing_calendar(recommended_crop, input_features)
        analysis['sowing_calendar'] = sowing_calendar
        
        # 6. Fertilizer Optimization
        fertilizer_plan = fertilizer_optimizer.optimize_fertilizer(soil_params, recommended_crop)
        analysis['fertilizer_plan'] = fertilizer_plan
        
        # 7. Sustainability Score
        sustainability_score = sustainability_scorer.calculate_score(input_features, soil_params)
        analysis['sustainability_score'] = sustainability_score
        
        # 8. IoT Data Integration
        iot_data = iot_collector.get_combined_data()
        analysis['iot_data'] = iot_data
        
        # 9. Multilingual Summary
        multilingual_summary = multilingual_support.generate_summary(analysis, language)
        analysis['multilingual_summary'] = multilingual_summary
        
    except Exception as e:
        print(f"Error in comprehensive analysis: {e}")
    
    return analysis

def generate_sowing_calendar(crop_name: str, input_features: Dict[str, float]) -> Dict[str, Any]:
    """Generate time-aware sowing calendar"""
    calendar_data = {
        'rice': {
            'kharif': {'sowing': 'June-July', 'harvesting': 'October-November'},
            'rabi': {'sowing': 'November-December', 'harvesting': 'March-April'}
        },
        'wheat': {
            'rabi': {'sowing': 'November-December', 'harvesting': 'March-April'}
        },
        'maize': {
            'kharif': {'sowing': 'June-July', 'harvesting': 'September-October'},
            'rabi': {'sowing': 'October-November', 'harvesting': 'February-March'}
        },
        'cotton': {
            'kharif': {'sowing': 'May-June', 'harvesting': 'October-December'}
        },
        'lentil': {
            'rabi': {'sowing': 'October-November', 'harvesting': 'February-March'}
        },
        'chickpea': {
            'rabi': {'sowing': 'October-November', 'harvesting': 'February-March'}
        }
    }
    
    temp = input_features['temperature']
    rainfall = input_features['rainfall']
    
    if temp > 25 and rainfall > 150:
        current_season = 'kharif'
    else:
        current_season = 'rabi'
    
    crop_calendar = calendar_data.get(crop_name.lower(), {})
    season_calendar = crop_calendar.get(current_season, {})
    
    return {
        'crop_name': crop_name,
        'current_season': current_season,
        'sowing_period': season_calendar.get('sowing', 'Varies'),
        'harvesting_period': season_calendar.get('harvesting', 'Varies'),
        'next_sowing': get_next_sowing_date(current_season),
        'climate_suitability': assess_climate_suitability(input_features)
    }

def get_next_sowing_date(current_season: str) -> str:
    """Get next sowing date based on current season"""
    now = datetime.now()
    
    if current_season == 'kharif':
        next_date = datetime(now.year + (1 if now.month >= 6 else 0), 6, 15)
    else:
        next_date = datetime(now.year + (1 if now.month >= 11 else 0), 11, 15)
    
    return next_date.strftime("%B %Y")

def assess_climate_suitability(input_features: Dict[str, float]) -> Dict[str, str]:
    """Assess climate suitability for sowing"""
    temp = input_features['temperature']
    humidity = input_features['humidity']
    rainfall = input_features['rainfall']
    
    suitability = {
        'temperature': 'optimal' if 20 <= temp <= 30 else 'suboptimal',
        'humidity': 'optimal' if 60 <= humidity <= 85 else 'suboptimal',
        'rainfall': 'optimal' if 100 <= rainfall <= 300 else 'suboptimal'
    }
    
    return suitability

if __name__ == "__main__":
    print("🚀 Starting AI-Driven Inclusive Crop Recommendation System...")
    print("📊 Features Available:")
    print("   - Multilingual Input Support (12 Indian Languages)")
    print("   - Sign Language Input via Webcam")
    print("   - IoT Soil & Weather Data Integration")
    print("   - Pest & Disease Detection via CNN")
    print("   - Fertilizer Optimization with Cost Estimation")
    print("   - Offline Mode for Rural Areas")
    print("   - Visual Dashboard for Farmers")
    print("   - Farmer-to-Farmer Knowledge Sharing")
    print("   - Sustainability Scoring")
    print("   - Explainable AI (XAI)")
    print("   - Market Analysis & Crop Rotation")
    print("🌐 Server running at: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000) 