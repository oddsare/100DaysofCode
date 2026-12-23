train_ids = [4, 2, 1, 7, 2, 5, 4, 4, 8, 9, 1]




def find_duplicate_ids(train_ids):
    one_of_each_variable = set()
    duplicated_ids = set()
    
    for i in train_ids:
        if i not in one_of_each_variable:
            one_of_each_variable.add(i)
        else:
            duplicated_ids.add(i)
    return list(duplicated_ids)
train_duplicates = find_duplicate_ids(train_ids)

print(train_duplicates)