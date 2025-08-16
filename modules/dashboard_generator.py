"""
Dashboard Generator Module
=========================

Generates visual dashboards:
- Soil health visualization
- Crop performance metrics
- Weather trends
- Financial analysis
- PDF export functionality
"""

import json
import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, List, Any
from datetime import datetime, timedelta
import io
import base64

class DashboardGenerator:
    def __init__(self):
        self.chart_colors = {
            'primary': '#2E8B57',
            'secondary': '#4682B4',
            'success': '#32CD32',
            'warning': '#FFD700',
            'danger': '#DC143C',
            'info': '#87CEEB'
        }
    
    def generate_dashboard(self, farmer_id: str, language: str = 'en') -> Dict[str, Any]:
        """Generate comprehensive dashboard for farmer"""
        try:
            # Generate different dashboard components
            soil_health_chart = self._generate_soil_health_chart()
            crop_performance_chart = self._generate_crop_performance_chart()
            weather_trends_chart = self._generate_weather_trends_chart()
            financial_summary = self._generate_financial_summary()
            
            dashboard_data = {
                'farmer_id': farmer_id,
                'language': language,
                'generated_at': datetime.now().isoformat(),
                'charts': {
                    'soil_health': soil_health_chart,
                    'crop_performance': crop_performance_chart,
                    'weather_trends': weather_trends_chart
                },
                'summary': financial_summary,
                'recommendations': self._generate_recommendations(),
                'export_options': self._get_export_options()
            }
            
            return dashboard_data
            
        except Exception as e:
            print(f"Dashboard generation error: {e}")
            return self._get_error_dashboard()
    
    def _generate_soil_health_chart(self) -> Dict[str, Any]:
        """Generate soil health visualization"""
        try:
            # Sample soil data
            soil_parameters = ['Nitrogen', 'Phosphorus', 'Potassium', 'pH', 'Organic Matter']
            current_values = [85, 45, 120, 6.8, 2.5]
            optimal_values = [100, 50, 100, 6.5, 3.0]
            
            # Create radar chart
            fig, ax = plt.subplots(figsize=(8, 6), subplot_kw=dict(projection='polar'))
            
            angles = np.linspace(0, 2 * np.pi, len(soil_parameters), endpoint=False).tolist()
            angles += angles[:1]  # Complete the circle
            
            current_values += current_values[:1]
            optimal_values += optimal_values[:1]
            
            ax.plot(angles, current_values, 'o-', linewidth=2, label='Current', color=self.chart_colors['primary'])
            ax.fill(angles, current_values, alpha=0.25, color=self.chart_colors['primary'])
            ax.plot(angles, optimal_values, 'o-', linewidth=2, label='Optimal', color=self.chart_colors['secondary'])
            
            ax.set_xticks(angles[:-1])
            ax.set_xticklabels(soil_parameters)
            ax.set_ylim(0, max(max(current_values), max(optimal_values)) * 1.2)
            ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
            ax.set_title('Soil Health Analysis', pad=20)
            
            # Convert to base64
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=300)
            img_buffer.seek(0)
            img_str = base64.b64encode(img_buffer.getvalue()).decode()
            plt.close()
            
            return {
                'type': 'radar_chart',
                'data': {
                    'parameters': soil_parameters,
                    'current_values': current_values[:-1],
                    'optimal_values': optimal_values[:-1]
                },
                'image_base64': img_str,
                'title': 'Soil Health Analysis',
                'description': 'Comparison of current soil parameters with optimal levels'
            }
            
        except Exception as e:
            print(f"Soil health chart error: {e}")
            return {'error': 'Failed to generate soil health chart'}
    
    def _generate_crop_performance_chart(self) -> Dict[str, Any]:
        """Generate crop performance visualization"""
        try:
            # Sample crop data
            crops = ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane']
            yields = [4.2, 3.8, 5.1, 2.3, 85.0]  # tons/hectare
            profits = [45000, 38000, 51000, 35000, 120000]  # INR/hectare
            
            # Create bar chart
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            
            # Yield chart
            bars1 = ax1.bar(crops, yields, color=self.chart_colors['success'])
            ax1.set_title('Crop Yields (tons/hectare)')
            ax1.set_ylabel('Yield')
            ax1.tick_params(axis='x', rotation=45)
            
            # Add value labels on bars
            for bar in bars1:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                        f'{height}', ha='center', va='bottom')
            
            # Profit chart
            bars2 = ax2.bar(crops, profits, color=self.chart_colors['primary'])
            ax2.set_title('Profit per Hectare (INR)')
            ax2.set_ylabel('Profit (₹)')
            ax2.tick_params(axis='x', rotation=45)
            
            # Add value labels on bars
            for bar in bars2:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height + 1000,
                        f'{height:,}', ha='center', va='bottom')
            
            plt.tight_layout()
            
            # Convert to base64
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=300)
            img_buffer.seek(0)
            img_str = base64.b64encode(img_buffer.getvalue()).decode()
            plt.close()
            
            return {
                'type': 'bar_chart',
                'data': {
                    'crops': crops,
                    'yields': yields,
                    'profits': profits
                },
                'image_base64': img_str,
                'title': 'Crop Performance Analysis',
                'description': 'Yield and profit comparison across different crops'
            }
            
        except Exception as e:
            print(f"Crop performance chart error: {e}")
            return {'error': 'Failed to generate crop performance chart'}
    
    def _generate_weather_trends_chart(self) -> Dict[str, Any]:
        """Generate weather trends visualization"""
        try:
            # Sample weather data (last 30 days)
            dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(30, 0, -1)]
            temperatures = [25 + np.random.normal(0, 3) for _ in range(30)]
            rainfall = [np.random.exponential(5) for _ in range(30)]
            humidity = [60 + np.random.normal(0, 10) for _ in range(30)]
            
            # Create line chart
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
            
            # Temperature and humidity
            ax1.plot(dates, temperatures, 'o-', color=self.chart_colors['danger'], label='Temperature (°C)')
            ax1.set_ylabel('Temperature (°C)')
            ax1_twin = ax1.twinx()
            ax1_twin.plot(dates, humidity, 's-', color=self.chart_colors['info'], label='Humidity (%)')
            ax1_twin.set_ylabel('Humidity (%)')
            
            # Combine legends
            lines1, labels1 = ax1.get_legend_handles_labels()
            lines2, labels2 = ax1_twin.get_legend_handles_labels()
            ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
            
            ax1.set_title('Temperature and Humidity Trends')
            
            # Rainfall
            ax2.bar(dates, rainfall, color=self.chart_colors['secondary'], alpha=0.7)
            ax2.set_title('Daily Rainfall')
            ax2.set_ylabel('Rainfall (mm)')
            ax2.tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            
            # Convert to base64
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=300)
            img_buffer.seek(0)
            img_str = base64.b64encode(img_buffer.getvalue()).decode()
            plt.close()
            
            return {
                'type': 'line_chart',
                'data': {
                    'dates': dates,
                    'temperatures': temperatures,
                    'rainfall': rainfall,
                    'humidity': humidity
                },
                'image_base64': img_str,
                'title': 'Weather Trends (Last 30 Days)',
                'description': 'Temperature, humidity, and rainfall patterns'
            }
            
        except Exception as e:
            print(f"Weather trends chart error: {e}")
            return {'error': 'Failed to generate weather trends chart'}
    
    def _generate_financial_summary(self) -> Dict[str, Any]:
        """Generate financial summary"""
        return {
            'total_revenue': 450000,  # INR
            'total_cost': 280000,     # INR
            'net_profit': 170000,     # INR
            'profit_margin': 37.8,    # %
            'cost_breakdown': {
                'seeds': 25000,
                'fertilizers': 45000,
                'pesticides': 15000,
                'labor': 80000,
                'irrigation': 20000,
                'machinery': 35000,
                'other': 60000
            },
            'revenue_breakdown': {
                'rice': 120000,
                'wheat': 95000,
                'maize': 135000,
                'cotton': 80000,
                'sugarcane': 20000
            },
            'currency': 'INR'
        }
    
    def _generate_recommendations(self) -> List[Dict[str, Any]]:
        """Generate actionable recommendations"""
        return [
            {
                'category': 'Soil Health',
                'priority': 'high',
                'title': 'Improve Nitrogen Levels',
                'description': 'Current nitrogen levels are below optimal. Consider applying urea fertilizer.',
                'action': 'Apply 50kg urea per hectare',
                'estimated_cost': 750,
                'expected_benefit': '15-20% yield increase'
            },
            {
                'category': 'Crop Management',
                'priority': 'medium',
                'title': 'Optimize Irrigation',
                'description': 'Implement drip irrigation for water-intensive crops.',
                'action': 'Install drip irrigation system',
                'estimated_cost': 25000,
                'expected_benefit': '30% water savings'
            },
            {
                'category': 'Pest Management',
                'priority': 'low',
                'title': 'Monitor Pest Activity',
                'description': 'Regular monitoring recommended for early pest detection.',
                'action': 'Weekly field inspection',
                'estimated_cost': 0,
                'expected_benefit': 'Prevent crop damage'
            }
        ]
    
    def _get_export_options(self) -> Dict[str, Any]:
        """Get available export options"""
        return {
            'pdf': {
                'available': True,
                'format': 'A4',
                'orientation': 'portrait',
                'includes_charts': True
            },
            'excel': {
                'available': True,
                'format': 'xlsx',
                'includes_charts': False
            },
            'csv': {
                'available': True,
                'format': 'csv',
                'includes_charts': False
            }
        }
    
    def _get_error_dashboard(self) -> Dict[str, Any]:
        """Get error dashboard when generation fails"""
        return {
            'error': 'Dashboard generation failed',
            'farmer_id': 'unknown',
            'language': 'en',
            'generated_at': datetime.now().isoformat(),
            'charts': {},
            'summary': {},
            'recommendations': [],
            'export_options': {}
        }
    
    def export_to_pdf(self, dashboard_data: Dict[str, Any]) -> bytes:
        """Export dashboard to PDF"""
        try:
            # This would use a library like reportlab or weasyprint
            # For now, return a placeholder
            return b"PDF export functionality would be implemented here"
            
        except Exception as e:
            print(f"PDF export error: {e}")
            return b""
    
    def export_to_excel(self, dashboard_data: Dict[str, Any]) -> bytes:
        """Export dashboard to Excel"""
        try:
            # This would use openpyxl or xlsxwriter
            # For now, return a placeholder
            return b"Excel export functionality would be implemented here"
            
        except Exception as e:
            print(f"Excel export error: {e}")
            return b"" 