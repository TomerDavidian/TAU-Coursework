''' Exercise #2. Python for Engineers.

20252026 SEMESTER A'''


#########################################
# Question 1 - do not delete this comment
#########################################

def mult_large_digits(n):
    mult = 1
    while n>0:
        if n%10 > 5:
            mult = mult * (n%10)
        n = n // 10
    return mult

#########################################
# Question 2 - do not delete this comment
#########################################

def sum_units_of_elements(lst):
    sum = 0
    for item in lst:
        if type(item) == str:
            sum =sum + len(item)
        else:
            item = (item // 1) % 10
            sum = sum + item
    return sum

#########################################
# Question 3 - do not delete this comment
#########################################

def count_vowels_sequences(s, n):
    count = 0
    has_upper = False
    has_lower = False
    if n < 5 or n > len(s):
        return 0
    else:
        for i in range(len(s) - n + 1):
            slice = s[i : i + n]
            L_slice = slice.lower()
            if 'a' in L_slice and 'e' in L_slice and 'i' in L_slice and 'o' in L_slice and 'u' in L_slice:
                for char in slice:
                    if char in "aeiou":
                        has_lower = True
                    elif char in "AEIOU":
                        has_upper = True
                if has_upper == True and has_lower == True:
                    count = count + 1
        return count
    
#########################################
# Question 4 - do not delete this comment
#########################################

def count_longest_repetition(s, c):
    c = c.lower()
    count = 0
    max = 0
    for char in s:
        if char == c:
            count = count + 1
            if max < count:
                max = count
        else:
                count = 0
    return max


#########################################
# Question 5.a - do not delete this comment
#########################################

def dict_units_of_elements(lst):
    my_dict = {}
    for item in lst:
        if type(item) == str:
            my_dict[item] = len(item)
        else:
            my_dict[item] = (item // 1) % 10
    return my_dict
            

#########################################
# Question 5.b - do not delete this comment
#########################################

def sum_string_values_with_dict(lst):
    my_dict = dict_units_of_elements(lst)
    TotSum = 0
    for key in my_dict:
        if type(key) == str:
            TotSum = TotSum + my_dict[key]
    return TotSum

#########################################
# Question 6.a - do not delete this comment
#########################################
def dict_longest_repetition(s):
    my_dict = {}
    for item in s:
        if item.islower():
            if item not in my_dict:
                my_dict[item] = count_longest_repetition(s, item)
    return my_dict


#########################################
# Question 6.b - do not delete this comment
#########################################
def count_longest_repetition_with_dict(s, c):
    my_dict = dict_longest_repetition(s)
    c = c.lower()
    if c in my_dict:
        return my_dict[c]
    else:
        return 0

#########################################
# Question 6.c - do not delete this comment
#########################################
def find_longest_repetitions_with_dict(d):
    my_max = 0
    max_char = ""
    for item in d:
        if d[item] > my_max:
            my_max = d[item]
            max_char = item
    return max_char

#########################################
# Question 7 - do not delete this comment
#########################################
def mult_mat_by_index(mat):
    new_mat = []
    for i in range(len(mat)):
        new_row = []
        for j in range(len(mat[i])):
            val = mat[i][j] * (i + 2)
            new_row.append(val)
        new_mat.append(new_row)
    return new_mat

#########################################
# Question 8 - do not delete this comment
#########################################
def mat_multiply_by_col_index(mat):
    new_mat = []
    for i in range(len(mat)):
        new_row = []
        for j in range(len(mat[i])):
            val = mat[i][j] * (j + 1)
            new_row.append(val)
        new_mat.append(new_row)
    return new_mat


#########################################
# Question 9.a - do not delete this comment
#########################################
def mat_transpose_sparse(m):
    my_dict = {}
    for obj in m:
        row = obj[0]
        col = obj[1]
        my_dict[(col , row)] = m[obj]
    return my_dict

#########################################
# Question 9.b - do not delete this comment
#########################################

def linear_combination(mats, scalars):
    result_dict = {}
    for i in range(len(mats)):
        curr_mat = mats[i]
        curr_scalar = scalars[i]
        for key in curr_mat:
            calc_val = curr_mat[key] * curr_scalar
            if key in result_dict:
                result_dict[key] = result_dict[key] + calc_val
            else:
                result_dict[key] = calc_val
    final_dict = {}
    for key in result_dict:
        if result_dict[key] != 0:
            final_dict[key] = result_dict[key]
    return final_dict


#########################
# main code - do not delete this comment
# Tests have been added for your convenience.
# You can add more tests below.
#########################

if __name__ == '__main__':  # Do not delete this line!

    print("### Q1 ###")
    print(mult_large_digits(5638) == 48)
    print(mult_large_digits(234) == 1)
    print(mult_large_digits(541111117) == 7)
    print(mult_large_digits(9) == 9)

    print("### Q2 ###")
    print(sum_units_of_elements([13, 26, 4, "hello", 11, 9]) == 28)
    print(sum_units_of_elements([45.5, 60, "3", 74, 48]) == 18)

    print("### Q3 ###")
    print(count_vowels_sequences('aAeIoUbcaeioU', 5) == 2)
    print(count_vowels_sequences('aeiouxxaeIoux', 6) == 2)
    print(count_vowels_sequences('abcfghi', 5) == 0)
    print(count_vowels_sequences('', 5) == 0)
    print(count_vowels_sequences('AopqeituAo', 8) == 3)
    print(count_vowels_sequences('iaeouxx', 5) == 0)

    print("### Q4 ###")
    print(count_longest_repetition('eabbaaaAacccaaddd', 'a') == 3)
    print(count_longest_repetition('cccccc', 'c') == 6)
    print(count_longest_repetition('abcdee', 'z') == 0)
    print(count_longest_repetition('', 'z') == 0)

    print("### Q5.a ###")
    print(dict_units_of_elements([13, 26, 4, "hello", 11, 9]) == {13: 3, 26: 6, 4: 4, 'hello': 5, 11: 1, 9: 9})
    print(dict_units_of_elements([7, 18.9, "abc", 40, "x"]) == {7: 7, 18.9: 8, 'abc': 3, 40: 0, 'x': 1})

    print("### Q5.b ###")
    print(sum_string_values_with_dict([7, 18.9, "abc", 40, "x"]) == 4)
    print(sum_string_values_with_dict([12, 35.7, 48]) == 0)

    print("### Q6.a ###")
    d1 = dict_longest_repetition('eabbaAaaaacccaaddd')
    print(d1 == {'e': 1, 'a': 4, 'b': 2, 'c': 3, 'd': 3})
    d2 = dict_longest_repetition('cccccc')
    print(d2 == {'c': 6})
    d3 = dict_longest_repetition('abcdee')
    print(d3 == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 2})

    print("### Q6.b ###")
    print(count_longest_repetition_with_dict('eabbaAaaaacccaaddd', 'a') == 4)
    print(count_longest_repetition_with_dict('cccccc', 'c') == 6)
    print(count_longest_repetition_with_dict('abcdee', 'z') == 0)

    print("### Q6.c ###")
    print(find_longest_repetitions_with_dict(d1) == 'a')
    print(find_longest_repetitions_with_dict(d2) == 'c')
    print(find_longest_repetitions_with_dict(d3) == 'e')

    print("### Q7 ###")
    mat1 = [[2, 5], [6, 9], [1, 1]]
    mat2 = mult_mat_by_index(mat1)
    print(mat1 == [[2, 5], [6, 9], [1, 1]])
    print(mat2 == [[4, 10], [18, 27], [4, 4]])
    print(mult_mat_by_index([[10, 15], [-3, 6]]) == [[20, 30], [-9, 18]])

    print("### Q8 ###")
    mat = [[1, 2], [3, 4], [5, 6]]
    mat_new = mat_multiply_by_col_index(mat)
    print(mat == [[1, 2], [3, 4], [5, 6]])
    print(mat_new == [[1, 4], [3, 8], [5, 12]])

    mat2 = [[0, 1, 2], [10, 11, 12], [20, 21, 22]]
    mat2_new = mat_multiply_by_col_index(mat2)
    print(mat2 == [[0, 1, 2], [10, 11, 12], [20, 21, 22]])
    print(mat2_new == [[0, 2, 6], [10, 22, 36], [20, 42, 66]])

    print("### Q9.a ###")
    print(mat_transpose_sparse({(2, 9): 2, (3, 4): 4}) == {(9, 2): 2, (4, 3): 4})

    print("### Q9.b ###")
    print(linear_combination([{(1, 3): 2, (2, 7): 1}, {(1, 3): 6}], [0.5, 2]) == {(1, 3): 13, (2, 7): 0.5})
    print(linear_combination([{(1, 3): 2, (2, 7): 1}, {(1, 3): 2}], [1, -1]) == {(2, 7): 1})
    print(linear_combination([{(1, 3): 2, (2, 7): 1}, {(1, 3): 6, (2, 7): 1, (9, 10): 7}, {(2, 7): 0.5, (4, 2): 10}],
                             [1, -2, 3]) == {(1, 3): -10, (2, 7): 0.5, (9, 10): -14, (4, 2): 30})
# ============================== END OF FILE =================================