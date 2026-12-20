# Given a dictionary of names mapped to ages, print the name of the oldest person. 
# Example: Input: {Ali:20, Ravi:31, Maya:25} -> Ravi

person ={"ali" : 20,"Ravi" :31,"Maya":25}

old_person = max(person.values())

print(old_person)