import easyocr

reader = easyocr.Reader(["en"])

def run_ocr(image_path):
    result = reader.readtext(image_path, detail=0)
    return {"text": " ".join(result)}
