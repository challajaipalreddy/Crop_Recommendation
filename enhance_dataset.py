import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import warnings
warnings.filterwarnings('ignore')

# Load current dataset
print("=== ANALYZING CURRENT DATASET ===")
df = pd.read_csv('Crop_recommendation.csv')

print(f"Total samples: {len(df)}")
print(f"Unique crops: {len(df['label'].unique())}")
print("\nCurrent parameter ranges:")
print(f"N: {df['N'].min()} - {df['N'].max()}")
print(f"P: {df['P'].min()} - {df['P'].max()}")
print(f"K: {df['K'].min()} - {df['K'].max()}")
print(f"Temperature: {df['temperature'].min():.1f} - {df['temperature'].max():.1f}")
print(f"Humidity: {df['humidity'].min():.1f} - {df['humidity'].max():.1f}")
print(f"pH: {df['ph'].min():.1f} - {df['ph'].max():.1f}")
print(f"Rainfall: {df['rainfall'].min():.1f} - {df['rainfall'].max():.1f}")

# Analyze crop-specific ranges
print("\n=== CROP-SPECIFIC RANGES ===")
for crop in sorted(df['label'].unique()):
    crop_data = df[df['label'] == crop]
    print(f"{crop:15}: N({crop_data['N'].min():3.0f}-{crop_data['N'].max():3.0f}), "
          f"T({crop_data['temperature'].min():5.1f}-{crop_data['temperature'].max():5.1f}), "
          f"H({crop_data['humidity'].min():5.1f}-{crop_data['humidity'].max():5.1f})")

# Test current model performance
print("\n=== TESTING CURRENT MODEL ===")
X = df.drop('label', axis=1)
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)

print(f"Current model accuracy: {accuracy_score(y_test, y_pred):.3f}")

# Create enhanced dataset with more diverse parameters
print("\n=== CREATING ENHANCED DATASET ===")

# Define realistic crop-specific parameter ranges based on agricultural knowledge
crop_ranges = {
    'rice': {'N': (50, 120), 'P': (20, 60), 'K': (30, 60), 'temp': (20, 35), 'humidity': (70, 95), 'ph': (5.5, 7.5), 'rainfall': (150, 300)},
    'maize': {'N': (80, 150), 'P': (30, 80), 'K': (40, 80), 'temp': (18, 32), 'humidity': (60, 85), 'ph': (5.8, 7.5), 'rainfall': (100, 250)},
    'wheat': {'N': (60, 120), 'P': (25, 60), 'K': (30, 60), 'temp': (15, 25), 'humidity': (50, 80), 'ph': (6.0, 7.5), 'rainfall': (80, 200)},
    'cotton': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (25, 35), 'humidity': (60, 85), 'ph': (5.5, 8.5), 'rainfall': (100, 250)},
    'sugarcane': {'N': (100, 200), 'P': (40, 80), 'K': (60, 120), 'temp': (25, 35), 'humidity': (70, 90), 'ph': (6.0, 8.0), 'rainfall': (150, 300)},
    'potato': {'N': (80, 150), 'P': (30, 70), 'K': (50, 100), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (5.5, 7.0), 'rainfall': (100, 200)},
    'tomato': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (20, 30), 'humidity': (60, 80), 'ph': (5.5, 7.0), 'rainfall': (80, 150)},
    'onion': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (50, 75), 'ph': (6.0, 7.5), 'rainfall': (60, 120)},
    'chilli': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (25, 35), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'brinjal': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (20, 30), 'humidity': (60, 85), 'ph': (5.5, 7.0), 'rainfall': (80, 150)},
    'cabbage': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'cauliflower': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'peas': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'beans': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (20, 30), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'cucumber': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (20, 30), 'humidity': (70, 90), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'pumpkin': {'N': (60, 120), 'P': (25, 60), 'K': (40, 80), 'temp': (20, 30), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'carrot': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'radish': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'spinach': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'lettuce': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (15, 25), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)},
    'coriander': {'N': (40, 80), 'P': (20, 40), 'K': (30, 60), 'temp': (20, 30), 'humidity': (60, 85), 'ph': (6.0, 7.5), 'rainfall': (80, 150)}
}

# Generate enhanced dataset
enhanced_data = []

for crop, ranges in crop_ranges.items():
    # Generate 150 samples per crop (more than original)
    for _ in range(150):
        sample = {
            'N': np.random.uniform(ranges['N'][0], ranges['N'][1]),
            'P': np.random.uniform(ranges['P'][0], ranges['P'][1]),
            'K': np.random.uniform(ranges['K'][0], ranges['K'][1]),
            'temperature': np.random.uniform(ranges['temp'][0], ranges['temp'][1]),
            'humidity': np.random.uniform(ranges['humidity'][0], ranges['humidity'][1]),
            'ph': np.random.uniform(ranges['ph'][0], ranges['ph'][1]),
            'rainfall': np.random.uniform(ranges['rainfall'][0], ranges['rainfall'][1]),
            'label': crop
        }
        enhanced_data.append(sample)

enhanced_df = pd.DataFrame(enhanced_data)

# Add original dataset
combined_df = pd.concat([df, enhanced_df], ignore_index=True)

print(f"Enhanced dataset size: {len(combined_df)}")
print(f"New unique crops: {len(combined_df['label'].unique())}")
print(f"New crops added: {set(combined_df['label'].unique()) - set(df['label'].unique())}")

# Save enhanced dataset
combined_df.to_csv('Enhanced_Crop_recommendation.csv', index=False)
print("\nEnhanced dataset saved as 'Enhanced_Crop_recommendation.csv'")

# Test enhanced model
print("\n=== TESTING ENHANCED MODEL ===")
X_enhanced = combined_df.drop('label', axis=1)
y_enhanced = combined_df['label']

X_train_enh, X_test_enh, y_train_enh, y_test_enh = train_test_split(
    X_enhanced, y_enhanced, test_size=0.2, random_state=42, stratify=y_enhanced
)

rf_enhanced = RandomForestClassifier(n_estimators=100, random_state=42)
rf_enhanced.fit(X_train_enh, y_train_enh)
y_pred_enhanced = rf_enhanced.predict(X_test_enh)

print(f"Enhanced model accuracy: {accuracy_score(y_test_enhanced, y_pred_enhanced):.3f}")

# Show new parameter ranges
print("\n=== ENHANCED PARAMETER RANGES ===")
print(f"N: {combined_df['N'].min():.1f} - {combined_df['N'].max():.1f}")
print(f"P: {combined_df['P'].min():.1f} - {combined_df['P'].max():.1f}")
print(f"K: {combined_df['K'].min():.1f} - {combined_df['K'].max():.1f}")
print(f"Temperature: {combined_df['temperature'].min():.1f} - {combined_df['temperature'].max():.1f}")
print(f"Humidity: {combined_df['humidity'].min():.1f} - {combined_df['humidity'].max():.1f}")
print(f"pH: {combined_df['ph'].min():.1f} - {combined_df['ph'].max():.1f}")
print(f"Rainfall: {combined_df['rainfall'].min():.1f} - {combined_df['rainfall'].max():.1f}")

print("\n=== CROP DISTRIBUTION ===")
print(combined_df['label'].value_counts()) 