import re

def extract_info(text):
    """
    Analyzes raw text to find specific patterns like Aadhaar, PAN, Dates, etc.
    Returns a dictionary of found data.
    """
    data = {}

    # 1. Aadhaar Card (12 digits, often with spaces: 1234 5678 9012)
    # Regex explains: Look for 4 digits, space/hyphen, 4 digits, space/hyphen, 4 digits
    aadhaar_pattern = r'\b\d{4}\s?\d{4}\s?\d{4}\b'
    aadhaar_match = re.search(aadhaar_pattern, text)
    if aadhaar_match:
        data['aadhaar'] = aadhaar_match.group(0).replace(' ', '')

    # 2. PAN Card (5 letters, 4 digits, 1 letter: ABCDE1234F)
    pan_pattern = r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b'
    pan_match = re.search(pan_pattern, text)
    if pan_match:
        data['pan_number'] = pan_match.group(0)

    # 3. Emails
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_match = re.search(email_pattern, text)
    if email_match:
        data['email'] = email_match.group(0)

    # 4. Dates (DD/MM/YYYY or DD-MM-YYYY)
    date_pattern = r'\b\d{2}[/-]\d{2}[/-]\d{4}\b'
    date_matches = re.findall(date_pattern, text)
    if date_matches:
        data['dates_found'] = date_matches

    return data