# import pandas as pd
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# # ✅ Load WITHOUT header
# desc = pd.read_csv(
#     os.path.join(BASE_DIR, "data", "symptom_Description.csv"),
#     header=None
# )

# prec = pd.read_csv(
#     os.path.join(BASE_DIR, "data", "symptom_precaution.csv"),
#     header=None
# )

# # Assign proper column names
# desc.columns = ["disease", "description"]

# prec.columns = ["disease", "p1", "p2", "p3", "p4"]

# # Create dictionaries
# desc_dict = dict(zip(desc["disease"], desc["description"]))

# prec_dict = {}
# for _, row in prec.iterrows():
#     prec_dict[row["disease"]] = [row["p1"], row["p2"], row["p3"], row["p4"]]

# def get_details(disease):
#     return {
#         "description": desc_dict.get(disease, "No description available"),
#         "precautions": prec_dict.get(disease, [])
#     }








import pandas as pd

desc = pd.read_csv("data/symptom_Description.csv", header=None)
prec = pd.read_csv("data/symptom_precaution.csv", header=None)

desc_dict = dict(zip(desc[0], desc[1]))
prec_dict = {row[0]: list(row[1:].dropna()) for _, row in prec.iterrows()}

def get_details(disease):
    return {
        "description": desc_dict.get(disease, ""),
        "precautions": prec_dict.get(disease, [])
    }
