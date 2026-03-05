from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load model
with open('model/bangalore_home_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('model/model_columns.pkl', 'rb') as f:
    columns = pickle.load(f)

def predict_price(location, sqft, bhk):
    x = np.zeros(len(columns))
    x[0] = sqft
    x[1] = bhk

    loc_col = "location_" + location
    if loc_col in columns:
        x[columns.index(loc_col)] = 1

    x_df = pd.DataFrame([x], columns=columns)
    return model.predict(x_df)[0]  # lakhs

@app.route('/')
def home():
    locations = [col.replace("location_", "") for col in columns[2:]]
    return render_template('index.html', locations=locations)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        location = request.form['location']
        sqft = float(request.form['sqft'])
        bhk = int(request.form['bhk'])

        price_lakhs = predict_price(location, sqft, bhk)

        if price_lakhs >= 100:
            price_text = f"₹ {round(price_lakhs/100, 2)} Crores"
        else:
            price_text = f"₹ {round(price_lakhs, 2)} Lakhs"

        return jsonify({'price': price_text})

    except Exception as e:
        print("ERROR:", e)   # 👈 THIS LINE IS IMPORTANT
        return jsonify({'price': 'Prediction failed'}), 500

if __name__ == '__main__':
    app.run(debug=True)
