def capitalize_words(text):
    """ทำให้ตัวอักษรแรกของแต่ละคำเป็นตัวพิมพ์ใหญ่"""
    return " ".join(word.capitalize() for word in text.split())
