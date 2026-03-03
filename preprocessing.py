import re

def normalize_line_breaks(text):
    return text.replace('\r', '\n')

def remove_extra_spaces(text):
    return re.sub(r'[ \t]+', ' ', text)

def remove_extra_blank_lines(text):
    return re.sub(r'\n{2,}', '\n\n', text)

def fix_broken_urls(text):
    return re.sub(r'\n(?=https?:\/\/)', '', text)

def normalize_case(text):
    return text.lower()

def remove_special_characters(text):
    return re.sub(r'[^\w\s\.\-\@\:\|\/]', '', text)

def preprocess_text(text):
    text = normalize_line_breaks(text)
    text = remove_extra_spaces(text)
    text = remove_extra_blank_lines(text)
    text = fix_broken_urls(text)
    text = remove_special_characters(text)
    text = normalize_case(text)
    return text.strip()
