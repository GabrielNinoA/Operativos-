from datetime import datetime

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def slug(s: str) -> str:
    return s.lower().replace(' ', '_')
