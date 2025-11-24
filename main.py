def maximum(max_by, lst):
    sorted_dictionary = []
    for item in range(0, len(lst)):
        initial_max = lst[0]
        for i in range(0, len(lst)):
            if lst[i][max_by] > initial_max[max_by]:
                initial_max = lst[i]
        sorted_dictionary.append(initial_max)
        lst.remove(initial_max)
    return sorted_dictionary

print(maximum('b', [
  {"a": 1, "b": 3},
  {"a": 2300, "b": 2},
  {"a": 200, "b": 4},
  {"a": 4, "b": 12}
]))
