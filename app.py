from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)  # Optional for handling CORS

# Load your model and any necessary pre-processing artifacts
model = joblib.load('model.pkl')
vectorizer = joblib.load('vectorizer.pkl')  # Optional, adjust if you have preprocessing

# Preprocessing function (adjust this according to your needs)
def preprocess_data(tweets):
    # Example of preprocessing using a loaded vectorizer
    return vectorizer.transform([tweets])

# Prediction function using the loaded model
def predict_personality(tweets):
    processed_data = preprocess_data(tweets)
    prediction = model.predict(processed_data)
    return prediction[0]  # Adjust as needed

@app.route('/')
def home():
    # Serve the index.html file
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict_personality_api():
    data = request.json
    tweets = data.get('tweets', '')

    # Use your prediction function here
    personality_type = predict_personality(tweets)

    # Map MBTI types to relevant URLs
    mbti_links = {
        "INTJ": "https://www.16personalities.com/intj-personality",
        "INTP": "https://www.16personalities.com/intp-personality",
        "ENTJ": "https://www.16personalities.com/entj-personality",
        "ENTP": "https://www.16personalities.com/entp-personality",
        "INFJ": "https://www.16personalities.com/infj-personality",
        "INFP": "https://www.16personalities.com/infp-personality",
        "ENFJ": "https://www.16personalities.com/enfj-personality",
        "ENFP": "https://www.16personalities.com/enfp-personality",
        "ISTJ": "https://www.16personalities.com/istj-personality",
        "ISFJ": "https://www.16personalities.com/isfj-personality",
        "ESTJ": "https://www.16personalities.com/estj-personality",
        "ESFJ": "https://www.16personalities.com/esfj-personality",
        "ISTP": "https://www.16personalities.com/istp-personality",
        "ISFP": "https://www.16personalities.com/isfp-personality",
        "ESTP": "https://www.16personalities.com/estp-personality",
        "ESFP": "https://www.16personalities.com/esfp-personality",
    }

    # Return the personality type and link
    return jsonify({
        'personality_type': personality_type,
        'details_link': mbti_links.get(personality_type, '#')  # Default to "#" if type not found
    })

if __name__ == '__main__':
    app.run(debug=True)