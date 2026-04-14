# from sentence_transformers import SentenceTransformer, util

# model = SentenceTransformer('all-MiniLM-L6-v2')

# symptom_cache = {}

# def initialize_embeddings(symptom_list):
#     global symptom_cache
    
#     clean = [s.replace("_", " ") for s in symptom_list]
#     embeddings = model.encode(clean, convert_to_tensor=True)
    
#     symptom_cache["list"] = symptom_list
#     symptom_cache["clean"] = clean
#     symptom_cache["embeddings"] = embeddings


# def extract_symptoms_bert(user_input, threshold=0.5):
#     input_embedding = model.encode(user_input, convert_to_tensor=True)
    
#     similarities = util.cos_sim(input_embedding, symptom_cache["embeddings"])[0]
    
#     detected = []
    
#     for i, score in enumerate(similarities):
#         if score > threshold:
#             detected.append(symptom_cache["list"][i])
    
#     return detected









from transformers import pipeline

clf = pipeline("zero-shot-classification")

def extract_symptoms_bert(text, labels):
    res = clf(text, labels)
    return [l for l, s in zip(res["labels"], res["scores"]) if s > 0.5]
