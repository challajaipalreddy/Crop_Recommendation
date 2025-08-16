"""
🌾 AgriSmart AI - Quick Start Guide
===================================

This script provides a quick demonstration of how to use all the advanced features
of the AgriSmart AI system. Run this to see the system in action!

Author: AgriSmart AI Team
"""

import requests
import json
from datetime import datetime

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"🎯 {title}")
    print("="*60)

def test_basic_prediction():
    """Test the basic crop recommendation"""
    print_header("BASIC CROP RECOMMENDATION")
    
    # Sample soil parameters
    soil_params = {
        'Nitrogen': 45,
        'Phosporus': 35,
        'Potassium': 120,
        'Temperature': 25,
        'Humidity': 75,
        'Ph': 6.5,
        'Rainfall': 200
    }
    
    print("📊 Input Parameters:")
    for param, value in soil_params.items():
        print(f"  {param}: {value}")
    
    try:
        response = requests.post('http://127.0.0.1:5000/predict', data=soil_params)
        if response.status_code == 200:
            print("\n✅ Prediction successful!")
            print("🌾 Recommended crop will be displayed in the web interface")
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("⚠️  Server not running. Start with: python advanced_app.py")

def test_advanced_features():
    """Test all advanced features via API"""
    print_header("ADVANCED FEATURES TESTING")
    
    base_url = "http://127.0.0.1:5000"
    
    # Test data
    test_data = {
        'soil_params': {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5},
        'crop_name': 'rice',
        'environmental_params': {'temperature': 28, 'humidity': 85, 'rainfall': 200},
        'input_features': {'N': 45, 'P': 35, 'K': 120, 'temperature': 25, 
                          'humidity': 75, 'ph': 6.5, 'rainfall': 200}
    }
    
    endpoints = [
        ('Crop Rotation Planning', '/api/rotation_plan', 
         {'current_crop': 'rice', 'soil_params': test_data['soil_params']}),
        ('Market Analysis', '/api/market_analysis', 
         {'soil_params': test_data['soil_params']}),
        ('Pest & Disease Alerts', '/api/pest_alerts', 
         {'crop_name': 'rice', 'environmental_params': test_data['environmental_params']}),
        ('Explainable AI', '/api/xai_explanation', 
         {'input_features': test_data['input_features']}),
        ('Farmer Feedback', '/api/farmer_feedback', 
         {'crop_recommended': 'rice', 'rating': 4, 'feedback': 'Great recommendation!', 'was_helpful': True}),
        ('Feedback Statistics', '/api/feedback_stats', {})
    ]
    
    for feature_name, endpoint, data in endpoints:
        print(f"\n📋 Testing {feature_name}:")
        try:
            if endpoint == '/api/feedback_stats':
                response = requests.get(f"{base_url}{endpoint}")
            else:
                response = requests.post(f"{base_url}{endpoint}", json=data)
            
            if response.status_code == 200:
                result = response.json()
                print(f"  ✅ Success: {result.get('success', 'N/A')}")
                if 'error' in result:
                    print(f"  ❌ Error: {result['error']}")
            else:
                print(f"  ❌ HTTP {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print(f"  ⚠️  Server not running at {base_url}")
        except Exception as e:
            print(f"  ❌ Error: {str(e)}")

def show_usage_instructions():
    """Show usage instructions"""
    print_header("USAGE INSTRUCTIONS")
    
    print("🚀 Getting Started:")
    print("1. Start the advanced application:")
    print("   python advanced_app.py")
    print()
    print("2. Access the web interface:")
    print("   http://127.0.0.1:5000")
    print()
    print("3. Enter your soil parameters and get comprehensive analysis")
    print()
    
    print("📊 Available Features:")
    print("✅ Basic Crop Recommendation")
    print("✅ Crop Rotation Planning (3 seasons)")
    print("✅ Market Analysis with ROI calculations")
    print("✅ Pest & Disease Risk Assessment")
    print("✅ Explainable AI with feature importance")
    print("✅ Time-Aware Sowing Calendar")
    print("✅ Farmer Feedback System")
    print()
    
    print("🔧 API Endpoints:")
    print("POST /predict - Get crop recommendation")
    print("POST /api/rotation_plan - Crop rotation planning")
    print("POST /api/market_analysis - Market analysis")
    print("POST /api/pest_alerts - Pest & disease alerts")
    print("POST /api/xai_explanation - Explainable AI")
    print("POST /api/farmer_feedback - Submit feedback")
    print("GET  /api/feedback_stats - Get feedback statistics")
    print()
    
    print("📁 Project Structure:")
    print("modules/ - Advanced feature modules")
    print("templates/ - Web interface templates")
    print("static/ - Static assets and crop images")
    print("advanced_app.py - Main application")
    print("demo_advanced_features.py - Feature demonstration")
    print("README_ADVANCED.md - Comprehensive documentation")

def show_feature_highlights():
    """Show feature highlights"""
    print_header("FEATURE HIGHLIGHTS")
    
    features = [
        {
            "name": "Crop Rotation Planner",
            "description": "Intelligent multi-season planning with soil health optimization",
            "benefits": ["Prevents soil depletion", "Reduces pest pressure", "Improves fertility"]
        },
        {
            "name": "Market Analysis Engine",
            "description": "Real-time market intelligence with ROI calculations",
            "benefits": ["Price trend analysis", "Yield predictions", "Cost-benefit analysis"]
        },
        {
            "name": "Pest & Disease Alert Engine",
            "description": "Proactive risk assessment with preventive measures",
            "benefits": ["Real-time monitoring", "Early warning system", "Treatment recommendations"]
        },
        {
            "name": "Explainable AI (XAI)",
            "description": "Transparent decision-making with SHAP analysis",
            "benefits": ["Feature importance", "Counterfactual reasoning", "Model interpretability"]
        },
        {
            "name": "Time-Aware Sowing Calendar",
            "description": "Seasonal planning with climate considerations",
            "benefits": ["Optimal sowing dates", "Harvesting timelines", "Climate suitability"]
        },
        {
            "name": "Farmer Feedback Loop",
            "description": "Continuous learning from farmer experiences",
            "benefits": ["Performance tracking", "System improvement", "User satisfaction"]
        }
    ]
    
    for i, feature in enumerate(features, 1):
        print(f"\n{i}. 🌟 {feature['name']}")
        print(f"   📝 {feature['description']}")
        print("   ✅ Benefits:")
        for benefit in feature['benefits']:
            print(f"      - {benefit}")

def main():
    """Main demonstration function"""
    print("🌾 AgriSmart AI - Quick Start Guide")
    print("=" * 60)
    print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    print("\n🎯 Welcome to AgriSmart AI!")
    print("Your advanced crop recommendation system with cutting-edge features.")
    
    # Show feature highlights
    show_feature_highlights()
    
    # Show usage instructions
    show_usage_instructions()
    
    # Test basic prediction
    test_basic_prediction()
    
    # Test advanced features
    test_advanced_features()
    
    print_header("QUICK START COMPLETE")
    print("✅ AgriSmart AI is ready to use!")
    print("\n🎯 Next Steps:")
    print("1. Start the application: python advanced_app.py")
    print("2. Open your browser: http://127.0.0.1:5000")
    print("3. Enter soil parameters and explore all features")
    print("4. Check the comprehensive documentation: README_ADVANCED.md")
    print("5. Run the full demonstration: python demo_advanced_features.py")
    
    print("\n🌟 Key Features Available:")
    print("   - Intelligent crop recommendations")
    print("   - Multi-season rotation planning")
    print("   - Market-based ROI analysis")
    print("   - Real-time pest & disease alerts")
    print("   - Explainable AI with SHAP analysis")
    print("   - Time-aware sowing calendar")
    print("   - Farmer feedback system")
    
    print("\n🚀 Your basic crop recommendation system has been transformed into")
    print("   a comprehensive, industry-ready agricultural technology platform!")

if __name__ == "__main__":
    main() 