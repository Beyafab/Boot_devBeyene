
#method 1

# def merge(dict1, dict2):
#     dict_m={}
#     for k,v in dict1.items():
#         dict_m[k]=v
#     for k,v in dict2.items():
#         dict_m[k]=v
#     return dict_m

#method 2

# def merge(dict1,dict2):
#     dict_m=dict1.copy()
#     dict_m.update(dict2)
#     return dict_m

#method 3

def merge(dict1,dict2):
    return {**dict1,**dict2}
