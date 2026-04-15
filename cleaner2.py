def clean_data(data):
    cleaned_data = []
    for e in data:
        e = e.strip()
        if e and e != "minutes":
            cleaned_data.append(float(e))
    return cleaned_data