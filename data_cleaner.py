
def remove_missing(data):
    cleaned_data = []

    for value in data:
        if value is not None:
            cleaned_data.append(value)

    return cleaned_data



# def remove_duplicates(data):
#     cleaned_data = []

#     for value in data:
#         if value not in cleaned_data:
#             cleaned_data.append(value)

#     return cleaned_data



def calculate_average(data):

    cleaned_data = remove_missing(data)

    if len(cleaned_data) == 0:
        return 0

    average = sum(cleaned_data) / len(cleaned_data)

    return average




def find_maximum(data):

    cleaned_data = remove_missing(data)

    if len(cleaned_data) == 0:
        return None
    
    maximum = cleaned_data[0]
    
    for number in cleaned_data:
        if number > maximum:
            maximum = number
    
    return maximum
    
    # OR

    # if len(data) == 0:
    #     return None

    # maximum = data[0]

    # for number in data:
    #     if number > maximum:
    #         maximum = number

    # return maximum



def find_minimum(data):

    cleaned_data = remove_missing(data)

    if len(cleaned_data) == 0:
        return None
    
    minimum = cleaned_data[0]
    
    for number in cleaned_data:
        if number < minimum:
            minimum = number
    
    return minimum




scores = [85, 90, None, 75, 90, 60, None, 95]

print("Original data:", scores)
print("After removing missing values:", remove_missing(scores))
# print("After removing duplicates:", remove_duplicates(scores))
print("Average:", calculate_average(remove_missing(scores)))
print("Maximum:", find_maximum(scores))
print("Minimum:", find_minimum(scores))