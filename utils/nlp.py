# import re
# from rapidfuzz import fuzz

# # ------------------ SYNONYMS ------------------

# SYNONYMS = {
#     "headache": ["head pain", "head hurts", "migraine"],
#     "vomiting": ["throwing up", "nausea", "feel like vomiting"],
#     "fatigue": ["tired", "weak", "no energy", "exhausted"],
#     "fever": ["high temperature", "feeling hot", "body hot"],
#     "cough": ["coughing", "dry cough"],
#     "dizziness": ["feeling dizzy", "lightheaded"],
#     "abdominal_pain": ["stomach pain", "belly pain"],
# }

# # ------------------ PREPROCESS ------------------

# def preprocess(text):
#     text = text.lower()
#     text = re.sub(r"[^a-zA-Z ]", " ", text)
#     return text


# # ------------------ MAIN NLP ------------------

# def extract_symptoms(user_input, symptom_list):
#     text = preprocess(user_input)

#     detected = set()

#     # 1️⃣ Direct match
#     for sym in symptom_list:
#         clean = sym.replace("_", " ")
#         if clean in text:
#             detected.add(sym)

#     # 2️⃣ Synonym match
#     for sym, words in SYNONYMS.items():
#         for w in words:
#             if w in text:
#                 if sym in symptom_list:
#                     detected.add(sym)

#     # 3️⃣ Fuzzy matching (handles typos + variations)
#     for sym in symptom_list:
#         clean = sym.replace("_", " ")

#         score = fuzz.partial_ratio(clean, text)
#         if score > 80:
#             detected.add(sym)

#     return list(detected)


# # ------------------ VALIDATION ------------------

# def is_valid_input(user_input, symptom_list):
#     text = preprocess(user_input)

#     if text.strip() in ["yes", "no"]:
#         return True

#     detected = extract_symptoms(text, symptom_list)

#     return len(detected) > 0


# # ------------------ SUGGESTIONS ------------------

# def suggest_symptom(text, symptom_list):
#     text = preprocess(text)
#     suggestions = []

#     for sym in symptom_list:
#         clean = sym.replace("_", " ")
#         score = fuzz.partial_ratio(clean, text)

#         if score > 60:
#             suggestions.append(sym)

#     return suggestions[:3]








def extract_symptoms(text, symptoms):
    text = text.lower()
    return [s for s in symptoms if s.replace("_", " ") in text]

def is_valid_input(text, symptoms):
    return any(s.replace("_", " ") in text for s in symptoms)

def extract_symptoms(text, symptoms):
    text = text.lower()

    found = []

    for sym in symptoms:
        clean = sym.replace("_", " ")

        # 🔥 better matching
        if clean in text:
            found.append(sym)

        elif any(word in text for word in clean.split()):
            found.append(sym)

    return list(set(found))
