import os
import re

from pdfminer.high_level import extract_text as pdf_extract_text
from PyPDF2 import PdfReader

EMAIL_REGEX = r'[\w\.-]+@[\w\.-]+\.\w+'
PHONE_REGEX = r'(\+?\d[\d\s\-]{8,15}\d)'


# ---------------- PDF TEXT ---------------- #

def extract_text_from_pdf(pdf_path):
    """
    Extract text from PDF
    """
    return pdf_extract_text(pdf_path)


def extract_text(file_path, extension=None):
    """
    Wrapper function
    """
    if extension is None:
        extension = os.path.splitext(file_path)[1]

    if extension.lower() == ".pdf":
        return extract_text_from_pdf(file_path)

    return ""


# ---------------- EMAIL ---------------- #

def extract_email(text):
    match = re.search(EMAIL_REGEX, text)
    if match:
        return match.group(0)
    return None


# ---------------- MOBILE ---------------- #

def extract_mobile_number(text, custom_regex=None):
    pattern = custom_regex if custom_regex else PHONE_REGEX
    match = re.search(pattern, text)
    if match:
        return match.group(0).strip()
    return None


# ---------------- NAME ---------------- #

def extract_name(nlp_text, matcher=None):
    """
    Extract person name using spaCy entity.
    """
    try:
        for ent in nlp_text.ents:
            if ent.label_ == "PERSON":
                return ent.text
    except:
        pass

    text = str(nlp_text)

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    if lines:
        return lines[0]

    return None


# ---------------- PAGE COUNT ---------------- #

def get_number_of_pages(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        return len(reader.pages)
    except:
        return 0


# ---------------- SKILLS ---------------- #

def extract_skills(nlp_text, noun_chunks=None, skills_file=None):

    default_skills = [
        "python",
        "java",
        "c",
        "c++",
        "javascript",
        "html",
        "css",
        "react",
        "node",
        "node js",
        "express",
        "mongodb",
        "mysql",
        "sql",
        "django",
        "flask",
        "streamlit",
        "machine learning",
        "deep learning",
        "tensorflow",
        "keras",
        "pytorch",
        "pandas",
        "numpy",
        "matplotlib",
        "git",
        "github",
        "docker",
        "aws",
        "azure",
        "linux"
    ]

    text = str(nlp_text).lower()

    skills = []

    for skill in default_skills:
        if skill.lower() in text:
            skills.append(skill.title())

    return sorted(list(set(skills)))


# ---------------- DUMMY FUNCTIONS ---------------- #

def extract_entity_sections_grad(text):
    return {}


def extract_entities_wih_custom_model(custom_nlp):
    return {}