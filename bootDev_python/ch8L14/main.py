def calculate_experience_points(level):
    if level<=1:
        return 0
    value=0
    for i in range(1,level):
        value+=i*5
    return value
