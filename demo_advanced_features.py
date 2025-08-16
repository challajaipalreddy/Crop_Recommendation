"""
Advanced AgriSmart AI - Feature Demonstration
============================================

This script demonstrates all the advanced features of the AgriSmart AI system:
- Crop Rotation Planning
- Market-Based Recommendations  
- Pest & Disease Alert Engine
- Explainable AI (XAI)
- Time-Aware Sowing Calendar
- Farmer Feedback Loop

Author: AgriSmart AI Team
"""

import json
import requests
from datetime import datetime
from modules.crop_rotation import CropRotationPlanner
from modules.market_analysis import MarketAnalysisEngine
from modules.pest_disease_alert import PestDiseaseAlertEngine
from modules.explainable_ai import ExplainableAI

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"🎯 {title}")
    print("="*60)

def print_section(title):
    """Print a formatted section"""
    print(f"\n📋 {title}")
    print("-" * 40)

def demo_crop_rotation():
    """Demonstrate crop rotation planning"""
    print_header("CROP ROTATION PLANNER")
    
    planner = CropRotationPlanner()
    
    # Test soil parameters
    soil_params = {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5}
    
    print_section("Soil Health Analysis")
    health = planner.analyze_soil_health(soil_params)
    print(f"Overall Health: {health['overall_health'].upper()}")
    print(f"Nitrogen Status: {health['nitrogen_status']}")
    print(f"Phosphorus Status: {health['phosphorus_status']}")
    print(f"Potassium Status: {health['potassium_status']}")
    
    print_section("3-Season Rotation Plan")
    rotation = planner.generate_rotation_plan('rice', soil_params, seasons=3)
    
    print(f"Current Crop: {rotation['current_season']}")
    print(f"Soil Health: {rotation['soil_health']['overall_health']}")
    
    for i, season in enumerate(rotation['seasons'], 1):
        print(f"\nSeason {i}:")
        print(f"  Recommended Crop: {season['recommended_crop']}")
        print(f"  Score: {season['score']:.2f}")
        print(f"  Explanation: {season['explanation']}")
        
        improvements = season['expected_soil_improvement']
        print(f"  Soil Improvements:")
        for factor, level in improvements.items():
            if level != 'none':
                print(f"    - {factor}: {level}")

def demo_market_analysis():
    """Demonstrate market-based recommendations"""
    print_header("MARKET-BASED RECOMMENDATION ENGINE")
    
    market_engine = MarketAnalysisEngine()
    
    # Test soil parameters
    soil_params = {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5}
    
    print_section("ROI Analysis for Top Crops")
    market_recs = market_engine.get_market_recommendations(soil_params)
    
    for i, rec in enumerate(market_recs['recommendations'][:5], 1):
        print(f"\n{i}. {rec['crop_name']}")
        print(f"   Expected Yield: {rec['expected_yield_per_hectare']:.2f} tons/ha")
        print(f"   Price per Unit: ₹{rec['price_per_unit']:.2f}")
        print(f"   Total Revenue: ₹{rec['total_revenue']:,.2f}")
        print(f"   Total Costs: ₹{rec['total_costs']:,.2f}")
        print(f"   Profit: ₹{rec['profit']:,.2f}")
        print(f"   ROI: {rec['roi_percentage']:.1f}%")
        print(f"   Confidence: {rec['confidence_level']:.1%}")
    
    print_section("Market Insights")
    insights = market_recs['market_insights']
    
    if insights['high_profit_crops']:
        print("High Profit Crops:")
        for crop in insights['high_profit_crops']:
            print(f"  - {crop['crop']}: {crop['roi']:.1f}% ROI")
    
    if insights['trending_crops']:
        print("\nTrending Crops:")
        for crop in insights['trending_crops']:
            print(f"  - {crop['crop']}: {crop['price_trend']} prices")
    
    if insights['risk_assessment']:
        print("\nRisk Assessment:")
        for crop, risk in insights['risk_assessment'].items():
            print(f"  - {crop}: {risk}")

def demo_pest_alerts():
    """Demonstrate pest and disease alert system"""
    print_header("PEST & DISEASE ALERT ENGINE")
    
    alert_engine = PestDiseaseAlertEngine()
    
    # Test environmental conditions
    env_params = {'temperature': 28, 'humidity': 85, 'rainfall': 200}
    
    print_section("Risk Assessment for Rice")
    risk_assessment = alert_engine.assess_risk('rice', env_params)
    
    print(f"Overall Risk: {risk_assessment['overall_risk'].upper()}")
    print(f"Alert Level: {risk_assessment['alert_level'].upper()}")
    
    if risk_assessment['disease_risks']:
        print("\nDisease Risks:")
        for disease in risk_assessment['disease_risks']:
            print(f"  - {disease['disease_name']} ({disease['risk_level']})")
            print(f"    Symptoms: {', '.join(disease['symptoms'])}")
            print(f"    Preventive: {', '.join(disease['preventive_measures'][:2])}")
    
    if risk_assessment['pest_risks']:
        print("\nPest Risks:")
        for pest in risk_assessment['pest_risks']:
            print(f"  - {pest['pest_name']} ({pest['risk_level']})")
            print(f"    Damage: {', '.join(pest['damage_symptoms'])}")
            print(f"    Control: {', '.join(pest['control_methods'][:2])}")
    
    print_section("Emergency Alerts")
    emergency_alerts = alert_engine.get_emergency_alerts('rice', env_params)
    
    for alert in emergency_alerts:
        print(f"\n{alert['message']}")
        print(f"Priority: {alert['priority']}")
        print("Immediate Actions:")
        for action in alert.get('immediate_actions', alert.get('actions', [])):
            print(f"  - {action}")

def demo_explainable_ai():
    """Demonstrate explainable AI features"""
    print_header("EXPLAINABLE AI (XAI)")
    
    xai_engine = ExplainableAI()
    
    # Test input features
    input_features = {'N': 45, 'P': 35, 'K': 120, 'temperature': 25, 
                     'humidity': 75, 'ph': 6.5, 'rainfall': 200}
    
    print_section("Prediction Explanation")
    explanation = xai_engine.explain_prediction(input_features)
    
    print(f"Predicted Crop: {explanation['predicted_crop']}")
    print(f"Confidence: {explanation['prediction_confidence']:.1%}")
    
    print_section("Feature Importance (Top 5)")
    for i, feature in enumerate(explanation['feature_importance'][:5], 1):
        print(f"{i}. {feature['feature_name']}: {feature['importance_score']:.3f}")
        print(f"   Impact: {feature['impact_level']}")
        print(f"   Direction: {feature['direction']}")
        print(f"   Description: {feature['description']}")
    
    print_section("Counterfactual Explanations")
    for cf in explanation['counterfactual_explanations'][:3]:
        print(f"\n{cf['feature_name']}:")
        print(f"  Current: {cf['original_value']:.1f}")
        print(f"  Suggested: {cf['suggested_value']:.1f}")
        print(f"  Improvement: {cf['expected_improvement']}")
        print(f"  Confidence: {cf['confidence']:.1%}")
    
    print_section("Decision Factors")
    factors = explanation['decision_factors']
    print(f"Primary Factors: {', '.join(factors['primary_factors'])}")
    print(f"Most Influential: {factors['most_influential']}")
    print(f"Positive Factors: {', '.join(factors['positive_factors'])}")
    print(f"Negative Factors: {', '.join(factors['negative_factors'])}")
    
    print_section("Model Interpretation")
    interpretation = explanation['model_interpretation']
    print(interpretation['summary'])
    print(f"Primary Reason: {interpretation['primary_reason']}")
    for reason in interpretation['secondary_reasons']:
        print(f"  {reason}")
    print(f"Confidence: {interpretation['confidence_explanation']}")

def demo_sowing_calendar():
    """Demonstrate time-aware sowing calendar"""
    print_header("TIME-AWARE SOWING CALENDAR")
    
    # Test different crops and conditions
    test_cases = [
        {'crop': 'rice', 'temp': 28, 'rainfall': 200},
        {'crop': 'wheat', 'temp': 20, 'rainfall': 100},
        {'crop': 'maize', 'temp': 25, 'rainfall': 150}
    ]
    
    for case in test_cases:
        print_section(f"Calendar for {case['crop'].title()}")
        
        input_features = {
            'temperature': case['temp'],
            'rainfall': case['rainfall'],
            'humidity': 75
        }
        
        # Simplified calendar generation
        temp = case['temp']
        rainfall = case['rainfall']
        
        if temp > 25 and rainfall > 150:
            current_season = 'kharif'
        else:
            current_season = 'rabi'
        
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
            }
        }
        
        crop_calendar = calendar_data.get(case['crop'], {})
        season_calendar = crop_calendar.get(current_season, {})
        
        print(f"Current Season: {current_season}")
        print(f"Sowing Period: {season_calendar.get('sowing', 'Varies')}")
        print(f"Harvesting Period: {season_calendar.get('harvesting', 'Varies')}")
        
        # Climate suitability
        suitability = {
            'temperature': 'optimal' if 20 <= temp <= 30 else 'suboptimal',
            'rainfall': 'optimal' if 100 <= rainfall <= 300 else 'suboptimal'
        }
        
        print(f"Climate Suitability:")
        for factor, status in suitability.items():
            print(f"  - {factor}: {status}")

def demo_farmer_feedback():
    """Demonstrate farmer feedback system"""
    print_header("FARMER FEEDBACK LOOP")
    
    print_section("Sample Feedback Submission")
    
    # Simulate feedback submission
    feedback_data = {
        'crop_recommended': 'rice',
        'rating': 4,
        'feedback': 'Great recommendation! The crop performed well.',
        'soil_params': {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5},
        'was_helpful': True
    }
    
    print("Feedback Data:")
    for key, value in feedback_data.items():
        if key != 'soil_params':
            print(f"  {key}: {value}")
        else:
            print(f"  {key}: {json.dumps(value, indent=4)}")
    
    print_section("Feedback Statistics")
    print("Sample Statistics (simulated):")
    stats = {
        'total_feedback': 150,
        'helpful_feedback': 135,
        'helpful_percentage': 90.0,
        'average_rating': 4.2
    }
    
    for key, value in stats.items():
        if key == 'helpful_percentage':
            print(f"  {key}: {value:.1f}%")
        elif key == 'average_rating':
            print(f"  {key}: {value:.1f}/5")
        else:
            print(f"  {key}: {value}")

def demo_api_endpoints():
    """Demonstrate API endpoints"""
    print_header("API ENDPOINTS DEMONSTRATION")
    
    base_url = "http://127.0.0.1:5000"
    
    print_section("Testing API Endpoints")
    
    # Test data
    test_data = {
        'soil_params': {'N': 45, 'P': 35, 'K': 120, 'pH': 6.5},
        'crop_name': 'rice',
        'environmental_params': {'temperature': 28, 'humidity': 85, 'rainfall': 200},
        'input_features': {'N': 45, 'P': 35, 'K': 120, 'temperature': 25, 
                          'humidity': 75, 'ph': 6.5, 'rainfall': 200}
    }
    
    endpoints = [
        ('/api/rotation_plan', {'current_crop': 'rice', 'soil_params': test_data['soil_params']}),
        ('/api/market_analysis', {'soil_params': test_data['soil_params']}),
        ('/api/pest_alerts', {'crop_name': 'rice', 'environmental_params': test_data['environmental_params']}),
        ('/api/xai_explanation', {'input_features': test_data['input_features']}),
        ('/api/farmer_feedback', {'crop_recommended': 'rice', 'rating': 4, 'feedback': 'Great!', 'was_helpful': True}),
        ('/api/feedback_stats', {})
    ]
    
    for endpoint, data in endpoints:
        print(f"\nTesting {endpoint}:")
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

def main():
    """Run all demonstrations"""
    print("🚀 AgriSmart AI - Advanced Features Demonstration")
    print("=" * 60)
    print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    try:
        # Run all demonstrations
        demo_crop_rotation()
        demo_market_analysis()
        demo_pest_alerts()
        demo_explainable_ai()
        demo_sowing_calendar()
        demo_farmer_feedback()
        demo_api_endpoints()
        
        print_header("DEMONSTRATION COMPLETE")
        print("✅ All advanced features demonstrated successfully!")
        print("\n🎯 Key Features Showcased:")
        print("  - Crop Rotation Planning with soil health optimization")
        print("  - Market-based ROI analysis and recommendations")
        print("  - Real-time pest and disease risk assessment")
        print("  - Explainable AI with SHAP analysis")
        print("  - Time-aware sowing calendar")
        print("  - Farmer feedback loop system")
        print("  - RESTful API endpoints")
        
        print("\n🌐 Next Steps:")
        print("  1. Start the advanced Flask app: python advanced_app.py")
        print("  2. Access the web interface: http://127.0.0.1:5000")
        print("  3. Test the API endpoints with real data")
        print("  4. Explore the modular architecture")
        
    except Exception as e:
        print(f"\n❌ Error during demonstration: {str(e)}")
        print("Please ensure all dependencies are installed and models are available.")

if __name__ == "__main__":
    main() 