import re
import requests
from bs4 import BeautifulSoup

def find_email_from_website(url: str) -> str:
    """Website URL se email address scan karke nikalta hai."""
    if not url:
        return "No Website"
    
    # URL format fix karein
    if not url.startswith("http"):
        url = "https://" + url

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, timeout=5, headers=headers)
        
        # Regular Expression se email format match karna
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', response.text)
        
        if emails:
            # Common junk/image files waili emails ko filter karna
            valid_emails = [e for e in emails if not e.endswith(('.png', '.jpg', '.jpeg', '.svg'))]
            return valid_emails[0] if valid_emails else "No Email Found"
        return "No Email Found"
    except Exception:
        return "Failed to Scrape"