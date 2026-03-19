from pdf_extractor import extract_text_from_pdf

pdf_path = "../../data/publishable/sample.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:1000])