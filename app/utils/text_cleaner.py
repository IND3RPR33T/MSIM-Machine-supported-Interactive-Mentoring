import re

class TextCleaner:
    @staticmethod
    def clean_text(text: str) -> str:
        # 1. Remove extra whitespaces
        text = re.sub(r"\s+", " ", text).strip()
        
        # 2. Remove special characters
        text = re.sub(r"[^\w\s\.\,\!\?]", "", text)
        
        return text

text_cleaner = TextCleaner()
