def clean_data(data):
# starts a function named clean_data with the parameter (variable) data
    """
    TODO: Implement your "clean_heartrate_data" function from TLAB #1 & #2
    within this module. Note that this code will be *slightly* different
    from your original function.
    """
    clean_data = []
# creates a empty list named clean_data
    for row in data:
# starts a for loop that loops through each row in data
        if row != "minutes\n":
# checkes if row does not contain the string "minutes\n"
            clean_data.append(float(row.strip()))
# adds rows that pass to the list clean_data converts the strings to floats and .strip removes leading and trailing spaces as well as /n
    return clean_data