from PIL import Image
import cv2
import numpy as np
import pytesseract
import re
import io
from pdf2image import convert_from_bytes



def extract_text_from_image(content: bytes):
    image = Image.open(io.BytesIO(content))
    return pytesseract.image_to_string(image)



def extract_text_from_pdf(content: bytes):
    pages = convert_from_bytes(content)
    text = ""

    for page in pages:
        text += pytesseract.image_to_string(page) + "\n"

    return text


def preprocess_image(path):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    img = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)[1]
    return Image.fromarray(img)


def extract_income_fields(text: str):

    def find(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    return {
        "employee_name": find(r"employee\s*name[:\-]?\s*([A-Za-z ]+)"),

        # Gross Salary = Total Earnings
        "gross_salary": extract_amount(
            find(r"Total\s+(\d{1,3}(?:,\d{3})*(?:\.\d+)?)")
        ),

        "net_salary": extract_amount(
            find(r"Net\s*Pay\s+(\d{1,3}(?:,\d{3})*(?:\.\d+)?)")
        ),

        "currency": "INR"
    }


def extract_amount(text: str):
    """
    Extracts number like 94,000.00 or 91400
    Returns int or None
    """
    if not text:
        return None
    cleaned = text.replace(",", "")
    match = re.search(r"\d+(\.\d+)?", cleaned)
    return int(float(match.group())) if match else None

def process_document(raw_text: str):
    extracted = extract_income_fields(raw_text)

    return {
        "raw_text": raw_text,
        "extracted_fields": extracted
    }