from flask import Flask, render_template, request, jsonify
from services.campaign_service import generate_campaign
from services.pitch_service import generate_pitch
from services.lead_scoring_service import score_lead

app = Flask(__name__)

# ---------- PAGE ROUTES (HTML) ----------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/campaign-page')
def campaign_page():
    return render_template('campaign.html')

@app.route('/pitch-page')
def pitch_page():
    return render_template('pitch.html')

@app.route('/lead-page')
def lead_page():
    return render_template('lead_scoring.html')

# ---------- API ROUTES (POST) ----------

@app.route('/campaign', methods=['POST'])
def campaign():
    data = request.json
    return jsonify(generate_campaign(data))

@app.route('/pitch', methods=['POST'])
def pitch():
    data = request.json
    return jsonify(generate_pitch(data))

@app.route('/lead-score', methods=['POST'])
def lead_score():
    data = request.json
    return jsonify(score_lead(data))

# ---------- RUN ----------

if __name__ == '__main__':
    # Use host=0.0.0.0 if you want it reachable on your LAN
    app.run(debug=True)
