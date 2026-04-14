# from flask import Flask, request, jsonify, render_template, send_file
# import numpy as np
# import pandas as pd
# import os
# import torch

# # ------------------ IMPORTS ------------------
# from utils.preprocessing import load_data
# from utils.helpers import get_details
# from utils.nlp import extract_symptoms, is_valid_input
# # Optional BERT
# from utils.bert_nlp import extract_symptoms_bert

# from models.dqn import DQN

# from sklearn.preprocessing import LabelEncoder
# from sklearn.ensemble import RandomForestClassifier, VotingClassifier
# from sklearn.naive_bayes import GaussianNB
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.feature_selection import mutual_info_classif

# from utils.report_generator import generate_report

# # ------------------ INIT ------------------
# app = Flask(__name__)
# print("🚀 Starting MedAI...")

# # ------------------ LOAD DATA ------------------
# X, y = load_data()

# # ------------------ MODEL ------------------
# model = DQN(X.shape[1], X.shape[1])

# model_path = "saved_models/dqn_model.pth"
# if os.path.exists(model_path):
#     try:
#         model.load_state_dict(torch.load(model_path))
#         print("✅ DQN Loaded")
#     except:
#         print("⚠️ DQN load failed")

# model.eval()

# # ------------------ STATE ------------------
# state = np.zeros(X.shape[1])
# asked = set()
# chat_started = False

# # ------------------ ENSEMBLE ------------------
# le = LabelEncoder()
# y_enc = le.fit_transform(y)

# dt = DecisionTreeClassifier()
# rf = RandomForestClassifier(n_estimators=100)
# nb = GaussianNB()

# ensemble = VotingClassifier(
#     estimators=[('dt', dt), ('rf', rf), ('nb', nb)],
#     voting='soft'
# )

# ensemble.fit(X, y_enc)
# print("✅ Ensemble ready")

# # ------------------ SEVERITY ------------------
# severity_df = pd.read_csv("data/Symptom_severity.csv", header=None)
# severity_map = dict(zip(severity_df[0], severity_df[1]))

# # ------------------ HELPERS ------------------

# def format_symptom(sym):
#     return sym.replace("_", " ").capitalize()


# def next_question():
#     global state, asked

#     remaining = [i for i in range(len(X.columns)) if i not in asked]

#     if not remaining:
#         return None, ""

#     probs = ensemble.predict_proba(pd.DataFrame([state], columns=X.columns))[0]
#     top_idx = probs.argsort()[-3:][::-1]
#     top_diseases = [le.inverse_transform([i])[0] for i in top_idx]

#     df = X.copy()
#     df["prognosis"] = y
#     df = df[df["prognosis"].isin(top_diseases)]

#     X_f = df.drop(columns=["prognosis"])
#     y_f = df["prognosis"]

#     try:
#         mi = mutual_info_classif(X_f, y_f, discrete_features=True)
#         mi_scores = dict(zip(X.columns, mi))
#     except:
#         mi_scores = {col: 0 for col in X.columns}

#     best_score = -1
#     best_symptom = None

#     for i in remaining:
#         sym = X.columns[i]

#         info = mi_scores.get(sym, 0)
#         severity = severity_map.get(sym, 1)

#         score = 0.7 * info + 0.3 * severity

#         if score > best_score:
#             best_score = score
#             best_symptom = sym

#     reason = f"To differentiate between {', '.join(top_diseases)}"

#     return format_symptom(best_symptom), reason


# def generate_explanations(state_vector, top_indices):
#     active_symptoms = [
#         X.columns[i] for i, val in enumerate(state_vector) if val == 1
#     ]

#     explanations = active_symptoms[:3]  # top contributing

#     return explanations


# def generate_why_not(top_indices):
#     why_not = []

#     for idx in top_indices[1:]:
#         why_not.append([
#             "Lower symptom match",
#             "Missing key indicators"
#         ])

#     return why_not


# # ------------------ ROUTES ------------------

# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/start")
# def start():
#     global state, asked, chat_started

#     state = np.zeros(X.shape[1])
#     asked = set()
#     chat_started = False

#     return jsonify({
#         "message": "👋 Type 'Hi' to begin diagnosis"
#     })


# @app.route("/answer", methods=["POST"])
# def answer():
#     global state, asked, chat_started

#     data = request.json
#     user_input = data.get("text", "").lower()
#     symptom = data.get("symptom")
#     value = data.get("value")

#     # ------------------ START ------------------
#     if not chat_started:
#         if "hi" in user_input:
#             chat_started = True
#             return jsonify({
#                 "message": "Tell me your symptoms (e.g. headache, fever)"
#             })
#         else:
#             return jsonify({
#                 "message": "Please type 'Hi' to start"
#             })

#     # ------------------ VALIDATION ------------------
#     if symptom is None:
#         if not is_valid_input(user_input, list(X.columns)):
#             return jsonify({
#                 "message": "❌ Couldn't understand. Try: 'I have fever and headache'"
#             })

#     # ------------------ INPUT ------------------
#     if symptom is not None:
#         idx = list(X.columns).index(symptom.replace(" ", "_"))
#         state[idx] = value
#         asked.add(idx)
#     else:
#         detected = extract_symptoms(user_input, list(X.columns))

#         for sym in detected:
#             idx = list(X.columns).index(sym)
#             state[idx] = 1
#             asked.add(idx)

#     # ------------------ PREDICTION ------------------
#     probs = ensemble.predict_proba(pd.DataFrame([state], columns=X.columns))[0]
#     top = probs.argsort()[-3:][::-1]

#     results = []

#     explanations = generate_explanations(state, top)
#     why_not = generate_why_not(top)

#     for i, idx in enumerate(top):
#         disease = le.inverse_transform([idx])[0]
#         details = get_details(disease)

#         results.append({
#             "disease": disease,
#             "prob": float(probs[idx]),
#             "description": details["description"],
#             "precautions": details["precautions"],
#             "explanation": explanations,
#             "why_not": why_not[i-1] if i > 0 and (i-1) < len(why_not) else []
#         })

#     # ------------------ STOP CONDITION ------------------
#     if len(asked) >= 5 and probs[top[0]] > 0.85 or len(asked) >= 12:
#         return jsonify({
#             "done": True,
#             "result": results
#         })

#     # ------------------ NEXT QUESTION ------------------
#     next_q, reason = next_question()

#     return jsonify({
#         "message": "",
#         "next": next_q,
#         "reason": reason,
#         "done": False
#     })


# @app.route("/download_report", methods=["POST"])
# def download_report():
#     data = request.json
#     results = data["results"]

#     file_path = generate_report(results)

#     return send_file(file_path, as_attachment=True)


# # ------------------ RUN ------------------
# if __name__ == "__main__":
#     print("🌐 Running at http://127.0.0.1:5000")
#     app.run(debug=True)






from flask import Flask, request, jsonify, render_template, send_file
import numpy as np
import pandas as pd
import os

from utils.preprocessing import load_data
from utils.nlp import extract_symptoms, is_valid_input
from utils.helpers import get_details
from utils.gemini_ai import generate_response
from utils.report_generator import generate_report

from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

phase = "input"   # input → questioning → done
# ---------------- LOAD ----------------
X, y = load_data()

le = LabelEncoder()
y_enc = le.fit_transform(y)

model = RandomForestClassifier()
model.fit(X, y_enc)

state = np.zeros(X.shape[1])
asked = set()
chat_started = False

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start")
def start():
    global state, asked, chat_started, phase

    state = np.zeros(X.shape[1])
    asked = set()
    chat_started = False
    phase = "input"

    return jsonify({
        "message": "👋 Type 'Hi' to start diagnosis"
    })

@app.route("/answer", methods=["POST"])
def answer():
    global state, asked, chat_started, phase

    data = request.json
    text = data.get("text", "").lower()

    # ---------------- START ----------------
    if not chat_started:
        if "hi" in text:
            chat_started = True
            return jsonify({
                "message": "Tell me your symptoms (e.g. headache, fever)"
            })
        return jsonify({"message": "Please type 'Hi' to begin"})

    # ---------------- PHASE 1: INPUT ----------------
    if phase == "input":

        symptoms = extract_symptoms(text, list(X.columns))

        if not symptoms:
            return jsonify({
                "message": "❌ I couldn't detect symptoms. Try: 'I have fever and cough'"
            })

        for sym in symptoms:
            idx = list(X.columns).index(sym)
            state[idx] = 1
            asked.add(idx)

        phase = "questioning"

        next_q = next_question()

        return jsonify({
            "message": "Got it. Let me ask a few questions.",
            "next": next_q
        })

    # ---------------- PHASE 2: QUESTIONING ----------------
    if phase == "questioning":

        # YES / NO handling
        if "yes" in text:
            idx = list(X.columns).index(current_question.replace(" ", "_"))
            state[idx] = 1
            asked.add(idx)

        elif "no" in text:
            idx = list(X.columns).index(current_question.replace(" ", "_"))
            state[idx] = 0
            asked.add(idx)

        # ---------------- STOP CONDITION ----------------
        probs = ensemble.predict_proba(
            pd.DataFrame([state], columns=X.columns)
        )[0]

        top = probs.argsort()[-3:][::-1]

        if (len(asked) >= 5 and probs[top[0]] > 0.85) or len(asked) >= 12:
            phase = "done"

        if phase == "done":

            results = []

            for i in top:
                disease = le.inverse_transform([i])[0]
                details = get_details(disease)

                results.append({
                    "disease": disease,
                    "prob": float(probs[i]),
                    "description": details["description"],
                    "precautions": details["precautions"]
                })

            # 🔥 Gemini explanation
            ai_text = generate_response(text, results)

            return jsonify({
                "done": True,
                "result": results,
                "ai_response": ai_text
            })

        # ---------------- CONTINUE QUESTIONS ----------------
        next_q = next_question()

        return jsonify({
            "done": False,
            "next": next_q
        })

@app.route("/download_report", methods=["POST"])
def download():
    file = generate_report(request.json["results"])
    return send_file(file, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)