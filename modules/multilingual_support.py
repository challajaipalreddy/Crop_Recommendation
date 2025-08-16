"""
Multilingual Support Module
==========================

Handles translation and localization for 12 Indian languages:
- Hindi, Bengali, Telugu, Tamil, Marathi, Gujarati
- Kannada, Malayalam, Punjabi, Odia, Assamese, English

Features:
- Text translation
- Voice-to-text conversion
- Text-to-speech output
- Localized UI elements
- Cultural adaptation
"""

import json
import os
from typing import Dict, List, Any
from googletrans import Translator
import speech_recognition as sr
from gtts import gTTS
import tempfile
import threading

class MultilingualSupport:
    def __init__(self):
        self.translator = Translator()
        self.recognizer = sr.Recognizer()
        
        # Supported languages with their codes
        self.supported_languages = {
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
        
        # Load localized UI elements
        self.ui_translations = self._load_ui_translations()
        
        # Load agricultural terminology
        self.agri_terms = self._load_agricultural_terms()
    
    def _load_ui_translations(self) -> Dict[str, Dict[str, str]]:
        """Load UI translations for all supported languages"""
        translations = {
            'en': {
                'nitrogen': 'Nitrogen',
                'phosphorus': 'Phosphorus',
                'potassium': 'Potassium',
                'temperature': 'Temperature',
                'humidity': 'Humidity',
                'ph': 'pH Level',
                'rainfall': 'Rainfall',
                'submit': 'Get AI Recommendation',
                'result': 'AI Recommendation',
                'error': 'Error',
                'loading': 'Analyzing...',
                'soil_health': 'Soil Health',
                'crop_rotation': 'Crop Rotation',
                'fertilizer': 'Fertilizer',
                'pest_detection': 'Pest Detection',
                'market_analysis': 'Market Analysis',
                'sustainability': 'Sustainability Score'
            }
        }
        
        # Add translations for other languages (simplified)
        for lang_code in self.supported_languages.keys():
            if lang_code != 'en':
                translations[lang_code] = self._translate_ui_elements(translations['en'], lang_code)
        
        return translations
    
    def _load_agricultural_terms(self) -> Dict[str, Dict[str, str]]:
        """Load agricultural terminology in different languages"""
        return {
            'en': {
                'rice': 'Rice',
                'wheat': 'Wheat',
                'maize': 'Maize',
                'cotton': 'Cotton',
                'sugarcane': 'Sugarcane',
                'potato': 'Potato',
                'tomato': 'Tomato',
                'onion': 'Onion',
                'chilli': 'Chilli',
                'brinjal': 'Brinjal',
                'cabbage': 'Cabbage',
                'cauliflower': 'Cauliflower',
                'peas': 'Peas',
                'beans': 'Beans',
                'cucumber': 'Cucumber',
                'pumpkin': 'Pumpkin',
                'carrot': 'Carrot',
                'radish': 'Radish',
                'spinach': 'Spinach',
                'lettuce': 'Lettuce',
                'coriander': 'Coriander'
            }
        }
    
    def _translate_ui_elements(self, english_elements: Dict[str, str], target_lang: str) -> Dict[str, str]:
        """Translate UI elements to target language"""
        translated = {}
        for key, value in english_elements.items():
            try:
                translation = self.translator.translate(value, dest=target_lang)
                translated[key] = translation.text
            except:
                translated[key] = value  # Fallback to English
        return translated
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text from source language to target language"""
        try:
            if source_lang == target_lang:
                return text
            
            translation = self.translator.translate(text, src=source_lang, dest=target_lang)
            return translation.text
        except Exception as e:
            print(f"Translation error: {e}")
            return text
    
    def speech_to_text(self, audio_data: bytes, language: str = 'en') -> str:
        """Convert speech to text"""
        try:
            # Create temporary audio file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
                temp_file.write(audio_data)
                temp_file_path = temp_file.name
            
            # Convert speech to text
            with sr.AudioFile(temp_file_path) as source:
                audio = self.recognizer.record(source)
                text = self.recognizer.recognize_google(audio, language=language)
            
            # Clean up temporary file
            os.unlink(temp_file_path)
            
            return text
        except Exception as e:
            print(f"Speech to text error: {e}")
            return ""
    
    def text_to_speech(self, text: str, language: str = 'en') -> bytes:
        """Convert text to speech"""
        try:
            tts = gTTS(text=text, lang=language, slow=False)
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
                tts.save(temp_file.name)
                temp_file_path = temp_file.name
            
            # Read audio data
            with open(temp_file_path, 'rb') as audio_file:
                audio_data = audio_file.read()
            
            # Clean up temporary file
            os.unlink(temp_file_path)
            
            return audio_data
        except Exception as e:
            print(f"Text to speech error: {e}")
            return b""
    
    def get_ui_translation(self, key: str, language: str = 'en') -> str:
        """Get UI translation for a specific key and language"""
        return self.ui_translations.get(language, {}).get(key, key)
    
    def get_agricultural_term(self, term: str, language: str = 'en') -> str:
        """Get agricultural term in specified language"""
        return self.agri_terms.get(language, {}).get(term, term)
    
    def generate_summary(self, analysis: Dict[str, Any], language: str = 'en') -> Dict[str, str]:
        """Generate multilingual summary of analysis"""
        summary = {}
        
        try:
            # Translate key analysis components
            if analysis.get('crop_rotation'):
                summary['crop_rotation'] = self.translate_text(
                    "Crop rotation plan generated", 'en', language
                )
            
            if analysis.get('market_analysis'):
                summary['market_analysis'] = self.translate_text(
                    "Market analysis completed", 'en', language
                )
            
            if analysis.get('pest_alerts'):
                summary['pest_alerts'] = self.translate_text(
                    "Pest and disease alerts checked", 'en', language
                )
            
            if analysis.get('fertilizer_plan'):
                summary['fertilizer_plan'] = self.translate_text(
                    "Fertilizer optimization completed", 'en', language
                )
            
            if analysis.get('sustainability_score'):
                summary['sustainability_score'] = self.translate_text(
                    "Sustainability score calculated", 'en', language
                )
            
        except Exception as e:
            print(f"Summary generation error: {e}")
            summary = {"error": "Summary generation failed"}
        
        return summary
    
    def localize_number_format(self, number: float, language: str = 'en') -> str:
        """Localize number format based on language"""
        try:
            if language in ['hi', 'bn', 'te', 'ta', 'mr', 'gu', 'kn', 'ml', 'pa', 'or', 'as']:
                # Indian number system (lakhs, crores)
                if number >= 10000000:  # 1 crore
                    return f"{number/10000000:.2f} crore"
                elif number >= 100000:  # 1 lakh
                    return f"{number/100000:.2f} lakh"
                else:
                    return f"{number:,.2f}"
            else:
                # International format
                return f"{number:,.2f}"
        except:
            return str(number)
    
    def get_cultural_adaptation(self, language: str) -> Dict[str, Any]:
        """Get cultural adaptations for specific language/region"""
        adaptations = {
            'hi': {
                'currency': '₹',
                'measurement': 'hectares',
                'date_format': 'DD/MM/YYYY',
                'greeting': 'नमस्ते (Namaste)'
            },
            'bn': {
                'currency': '₹',
                'measurement': 'hectares',
                'date_format': 'DD/MM/YYYY',
                'greeting': 'নমস্কার (Nomoshkar)'
            },
            'te': {
                'currency': '₹',
                'measurement': 'acres',
                'date_format': 'DD/MM/YYYY',
                'greeting': 'నమస్కారం (Namaskaram)'
            },
            'ta': {
                'currency': '₹',
                'measurement': 'acres',
                'date_format': 'DD/MM/YYYY',
                'greeting': 'வணக்கம் (Vanakkam)'
            }
        }
        
        return adaptations.get(language, {
            'currency': '$',
            'measurement': 'hectares',
            'date_format': 'MM/DD/YYYY',
            'greeting': 'Hello'
        }) 