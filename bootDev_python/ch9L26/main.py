def check_ingredient_match(recipe, ingredients):
    avialable_count=0
    missing=[]
    for ingredient in recipe:
        if ingredient in ingredients:
            avialable_count +=1
        else:
            missing.append(ingredient)
    if len(recipe)>0:
        Percentage=(avialable_count/len(recipe))*100
    else:
        Percentage=0.0
    return Percentage,missing