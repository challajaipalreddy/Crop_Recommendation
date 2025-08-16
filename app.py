from flask import Flask, request, render_template
import numpy as np
import pandas
import sklearn
import pickle

# importing model
model = pickle.load(open('model.pkl', 'rb'))
sc = pickle.load(open('standscaler.pkl', 'rb'))
ms = pickle.load(open('minmaxscaler.pkl', 'rb'))

# creating flask app
app = Flask(__name__, template_folder='templates')

# Define valid ranges for each parameter
PARAMETER_RANGES = {
    'Nitrogen': {'min': 0, 'max': 140, 'unit': 'kg/ha'},
    'Phosporus': {'min': 5, 'max': 145, 'unit': 'kg/ha'},
    'Potassium': {'min': 5, 'max': 205, 'unit': 'kg/ha'},
    'Temperature': {'min': 8.8, 'max': 43.7, 'unit': '°C'},
    'Humidity': {'min': 14.3, 'max': 100, 'unit': '%'},
    'Ph': {'min': 3.5, 'max': 10, 'unit': 'pH'},
    'Rainfall': {'min': 20.2, 'max': 300, 'unit': 'mm'}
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
    return render_template("index.html", parameter_ranges=PARAMETER_RANGES)

@app.route('/sign')
def sign_page():
    return render_template('sign.html', parameter_ranges=PARAMETER_RANGES)

@app.route("/predict", methods=['POST'])
def predict():
    try:
        # Validate inputs first
        validation_errors = validate_inputs(request.form)
        if validation_errors:
            return render_template('index.html', 
                                error="\n".join(validation_errors),
                                parameter_ranges=PARAMETER_RANGES)

        # Get form values
        N = request.form['Nitrogen']
        P = request.form['Phosporus']
        K = request.form['Potassium']
        temp = request.form['Temperature']
        humidity = request.form['Humidity']
        ph = request.form['Ph']
        rainfall = request.form['Rainfall']

        # Convert to list and reshape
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
            result = f"🌾 {crop} is the optimal crop for your soil and climate conditions!"
            crop_name = crop.lower().strip()
            return render_template('index.html', 
                                result=result, 
                                crop_name=crop_name,
                                error=None,
                                parameter_ranges=PARAMETER_RANGES)
        else:
            error = "🤖 AI Analysis: Could not determine the optimal crop with the provided parameters."
            return render_template('index.html', 
                                error=error,
                                parameter_ranges=PARAMETER_RANGES)

    except Exception as e:
        error = "⚠️ An error occurred during AI analysis. Please verify your input parameters."
        return render_template('index.html', 
                            error=error,
                            parameter_ranges=PARAMETER_RANGES)

if __name__ == "__main__":
    app.run(debug=True)