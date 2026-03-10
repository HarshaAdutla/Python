print("This is My_Module....")

test_str = "String From My_Module"

def find_index(to_search_in, target):
    for i, value in enumerate(to_search_in):
        if value == target:
            return 1
    return -1