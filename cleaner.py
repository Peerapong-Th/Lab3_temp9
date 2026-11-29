def clean_text(text):
    """ลบช่องว่างหัว-ท้าย และยุบช่องว่างตรงกลางให้เหลือ 1 ช่อง"""
    return " ".join(text.split())
