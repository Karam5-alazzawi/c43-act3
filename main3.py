def test(lst):
    result = {}
    for item in lst:
        result[item[0]] = item[1:]
    return result

students = [[1, 'Karam', 9], [2, 'Ali', 2], [3, 'Ibrahim', 11], [3, 'Abbas', 7]]

print(test(students))