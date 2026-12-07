import re

def clean_text(text):
    text=text.strip()
    text=re.sub(r"\s+"," ",text)
    return text

sample = "   Retrieval\n\nAugmented     Generation   "

result = clean_text(sample)

print(result)