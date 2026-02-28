def validate_file(filename: str):
    allowed = ["pdf", "doc", "docx"]
    ext = filename.split(".")[-1].lower()
    if ext not in allowed:
        raise ValueError("Invalid file format")
    return ext
