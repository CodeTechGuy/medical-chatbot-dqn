# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
# from reportlab.lib.styles import getSampleStyleSheet

# def generate_report(results, filename="medical_report.pdf"):
    
#     doc = SimpleDocTemplate(filename)
#     styles = getSampleStyleSheet()

#     content = []

#     content.append(Paragraph("Medical Report", styles["Title"]))
#     content.append(Spacer(1, 20))

#     for r in results:
#         content.append(Paragraph(f"Disease: {r['disease']}", styles["Heading2"]))
#         content.append(Paragraph(f"Confidence: {round(r['prob']*100,2)}%", styles["Normal"]))
#         content.append(Paragraph(r["description"], styles["Normal"]))

#         content.append(Paragraph("Precautions:", styles["Heading3"]))
#         for p in r["precautions"]:
#             content.append(Paragraph(f"- {p}", styles["Normal"]))

#         content.append(Spacer(1, 20))

#     doc.build(content)

#     return filename








from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(results):
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []

    for r in results:
        content.append(Paragraph(r["disease"], styles["Heading2"]))
        content.append(Paragraph(r["description"], styles["Normal"]))

    doc.build(content)
    return "report.pdf"
