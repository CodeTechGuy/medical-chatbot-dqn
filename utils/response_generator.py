# def generate_response(detected, next_q, reason, top_diseases):
    
#     intro = ""
    
#     if detected:
#         intro = "I understand you're experiencing: " + ", ".join(
#             [d.replace("_", " ") for d in detected]
#         ) + ".\n\n"
#     else:
#         intro = "Let me ask a few questions to understand your condition better.\n\n"

#     question_block = ""
    
#     if next_q:
#         question_block = f"👉 {next_q}?"

#     reasoning = ""
    
#     if reason:
#         reasoning = f"\n\n🧠 Reason: {reason}"

#     return intro + question_block + reasoning

# #








def generate_basic_response(results):
    return "Possible conditions: " + ", ".join([r["disease"] for r in results])
