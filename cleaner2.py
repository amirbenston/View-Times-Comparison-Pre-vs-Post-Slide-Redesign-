def clean_data(data):
# starts a function named clean_data with the parameter (variable) data
    cleaned_data = []
# creates a empty list named cleaned_data
    for e in data:
# starts a for loop where e is each item (line) in data (loops through each line) 
        e = e.strip()
# e.strip() removes leading and trailing spaces and /n
        if e and e != "minutes":
# if e checks if string is non empty after striping and e != "minutes" filters out rows that read minutes
            cleaned_data.append(float(e))

# after passing the for loop changes each item in e to a float and adds it to cleaned_data
    return cleaned_data