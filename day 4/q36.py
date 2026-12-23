# Write a function that flattens a nested list of any depth. 
# Example: [1,[2,[3]]] -> [1,2,3]

def flatten(nested_list):
    flat_list = []
    for item in nested_list:
        if isinstance(item, list):
            flat_list.extend(flatten(item))
        else:
            flat_list.append(item)
    return flat_list

print(flatten([1, [2, [3]]]))  
