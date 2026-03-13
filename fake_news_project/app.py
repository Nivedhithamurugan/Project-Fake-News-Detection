from flask import Flask, render_template, request, redirect, session, jsonify
import pickle        
import os   

app = Flask(__name__)
app.secret_key = "secret123"          

def load_model_and_vectorizer():
    """Load model and vectorizer from disk. Called at prediction time so updated models are picked up without restarting the server."""
    model_path = os.path.join(os.path.dirname(__file__), "model.pkl")    
    vec_path = os.path.join(os.path.dirname(__file__), "vectorizer.pkl")  
    try:
        model = pickle.load(open(model_path, "rb"))  
        vectorizer = pickle.load(open(vec_path, "rb"))  
        return model, vectorizer
    except Exception:
        # if loading fails, return None, None
        return None, None

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":   
        session["user"] = request.form["username"]    
        return redirect("/dashboard")
    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html")   

# ---------------- PREDICTION ----------------
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect("/")
    # Only support pasted text input now
    raw_text = (request.form.get("news") or "").strip()    
    if not raw_text:
        return render_template("result.html", result="No content provided", confidence=0)

    content = raw_text.lower()

    # Load model and vectorizer (fresh)
    model, vectorizer = load_model_and_vectorizer()  
    if model is None or vectorizer is None:
        return render_template("result.html", result="Model not available", confidence=0)

    # Vectorize input
    news_vec = vectorizer.transform([content])

    # Prediction
    prediction = model.predict(news_vec)[0]      

    # Confidence (display only)
    try:
        prob = model.predict_proba(news_vec)[0]  
        confidence = round(max(prob) * 100, 2)
    except Exception:    
        confidence = 0.0

    # Final decision (NO threshold override)   
    if prediction == 1:
        result = "REAL NEWS ✅"   
    else:
        result = "FAKE NEWS ❌"

    return render_template(  
        "result.html",   
        result=result,
        confidence=confidence
    )


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """JSON API endpoint. Accepts only JSON with `text` field.
    Example: {"text": "..."}  
    Returns JSON: {label: "REAL|FAKE", confidence: 0-100, text: provided_text}
    """
    data = request.get_json(force=True, silent=True) or {}
    text = (data.get('text') or '').strip()

    if not text:
        return jsonify({'error': 'no content provided', 'label': None, 'confidence': 0}), 400

    content = text   

    # Use locally trained sklearn model 
    model, vectorizer = load_model_and_vectorizer()
    if model is None or vectorizer is None:
        return jsonify({'error': 'model not available', 'label': None, 'confidence': 0}), 500

    content_norm = content.lower()
    vec = vectorizer.transform([content_norm])
    pred = model.predict(vec)[0]
    try:
        prob = model.predict_proba(vec)[0]
        confidence = round(max(prob) * 100, 2)
    except Exception:
        confidence = 0.0

    label = 'REAL' if pred == 1 else 'FAKE'
    return jsonify({'label': label, 'confidence': confidence, 'text': content})

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/") 

if __name__ == "__main__":
    app.run(debug=True)