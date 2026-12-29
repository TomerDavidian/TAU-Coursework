''' Exercise #4. Python for Engineers.'''

#########################################
# Question 1.a - do not delete this comment
#########################################
def double_step_series(n):
    if n == 0:
        return 1
    if n == 1:
        return 1
    
    return 2 * double_step_series(n - 1) + double_step_series(n - 2)
#########################################
# Question 1.b - do not delete this comment
#########################################
def weighted_series(n, weights):
    k = len(weights)
    if n < k :
        return 1
    tot_sum = 0
    for i in range(k):
        c_weight = weights[i]
        step = i + 1
        tot_sum += c_weight * weighted_series(n - step , weights)
    return tot_sum
#########################################
# Question 2.a - do not delete this comment
#########################################
def climb_combinations(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    return climb_combinations(n - 1) + climb_combinations(n - 2)
#########################################
# Question 2.b - do not delete this comment
#########################################
def tamar_climb_combinations(n, steps):
    if n == 0:
        return 1
    if n < 0:
        return 0
    total_combinations = 0
    for step in steps:
        total_combinations += tamar_climb_combinations(n - step, steps)
        
    return total_combinations
#########################################
# Question 3.a - do not delete this comment
#########################################
def mirror_dist(input_str):
    if len(input_str) <= 1:
        return 0
    current_diff = abs(ord(input_str[0]) - ord(input_str[-1]))

    return current_diff + mirror_dist(input_str[1:-1])
#########################################
# Question 3.b do not delete this comment
#########################################
def mirror_dist_efficient(input_str, index=0):
    if index >= len(input_str) // 2:
        return 0
    left_char = input_str[index]
    right_char = input_str[-(index + 1)]
    current_diff = abs(ord(left_char) - ord(right_char))
    return current_diff + mirror_dist_efficient(input_str, index + 1)

#########################################
# Question 4.a - do not delete this comment
#########################################
def count_products(src_lst, dest, index=0):
    if index == len(src_lst):
        if dest == 1:
            return 1
        else:
            return 0
            
    total_ways = 0
    current_num = src_lst[index]
    
    for count in range(8):
        power_val = current_num ** count
        if dest % power_val == 0:
            new_dest = dest // power_val
            total_ways += count_products(src_lst, new_dest, index + 1)
            
    return total_ways

#########################################
# Question 4.b - do not delete this comment
#########################################
def count_construct(target, word_bank):
    # Base Case: היעד הורכב במלואו
    if target == "":
        return 1
        
    total_ways = 0
    for word in word_bank:
        if target.startswith(word):
            new_target = target[len(word):]
            total_ways += count_construct(new_target, word_bank)
    return total_ways
#########################################
# Question 5 - do not delete this comment
#########################################
def gcd(a, b):
    r = a % b
    if r == 0:
        return b
    return gcd(b, r)

##################################################################################
# For Testing:
##################################################################################
class CountedString(str):
    # Global variable to track the count of string objects
    created_count = 0

    def __init__(self, value):
        self.value = value

    def __getitem__(self, index):
        # Check if a slice operation is being performed
        if isinstance(index, slice):
            CountedString.created_count += 1

        return CountedString(self.value[index])

#########################
# main code - do not delete this comment
# You can add more validation cases below
#########################
if __name__ == "__main__":
    # Question 1.a tests - you can and should add more
    print("Question 1.a tests")
    print(double_step_series(0) == 1)
    print(double_step_series(4) == 17)
    print(double_step_series(6) == 99)

    #Question 1.b tests - you can and should add more
    print("Question 1.b tests")
    print(weighted_series(0, [3, 2]) == 1)
    print(weighted_series(1, [3, 2]) == 1)
    print(weighted_series(2, [3, 2]) == 5)
    print(weighted_series(3, [3, 2]) == 17)
    print(weighted_series(4, [3, 2]) == 61)
    print(weighted_series(4, [2, 1]) == 17)
    print(weighted_series(5, [1, 1, 1]) == 9)
    print(weighted_series(3, [5, 4, 3, 2]) == 1)

    #Question 2.a tests - you can and should add more
    print("Question 2.a tests")
    print(climb_combinations(1) == 1)
    print(climb_combinations(5) == 8)
    print(climb_combinations(6) == 13)

    # Question 2.b tests - you can and should add more
    print("Question 2.b tests")
    print(tamar_climb_combinations(6, [2,3]) == 2)
    print(tamar_climb_combinations(3, [2]) == 0)
    print(tamar_climb_combinations(10, [5,2]) == 2)
    print(tamar_climb_combinations(5, [5, 2, 1]) == 9)
    print(tamar_climb_combinations(6, [7,12]) == 0)
    print(tamar_climb_combinations(5, [1, 1, 2, 2]) == 120)

    #Question 3a tests - you can and should add more
    print("Question 3a tests")
    print(mirror_dist("a") == 0)
    print(mirror_dist("cba") == 2)
    print(mirror_dist("DbCba") == 29)
    print(mirror_dist("abcbA") == 32)
    print(mirror_dist("cba") == 2)
    print(mirror_dist("acsabdrZ") == 38)
    print(mirror_dist("DDDDaaaa") == 116)

    #Question 3b tests - you can and should add more
    print("Question 3b tests")
    print(mirror_dist_efficient("a") == 0)
    print(mirror_dist_efficient("aba") == 0)
    print(mirror_dist_efficient("aa") == 0)
    print(mirror_dist_efficient("AZ") == 25)
    print(mirror_dist_efficient("cba") == 2)
    CountedString.created_count = 0
    print(mirror_dist_efficient(CountedString("acsabdrZ")) == 38)
    print(CountedString.created_count == 0)
    CountedString.created_count = 0
    print(mirror_dist_efficient(CountedString("DDDDaaaa")) == 116)
    print(CountedString.created_count == 0)

    # Question 4.a tests - you can and should add more
    print("Question 4.a tests")
    print(count_products([6, -2, 2, -3, 4, 3], 12) == 5)
    print(count_products([2, -3, 4], 6) == 0)
    print(count_products([2, 2], 16) == 5)

    # Question 4.b tests - you can and should add more
    print("Question 4.b tests")
    print(count_construct('purple', ["purp", "p", "ur", "le", "purpl"]) == 2)
    print(count_construct('purple', ["purp", "p", "ur", "le", "purpl", "le"]) == 4)
    print(count_construct('abcdef', ["ab", "abc", "cd", "def", "abcd"]) == 1)
    print(count_construct('aaaaaaaaaaaaaaaaaaaaaaaz', ["a", "aa", "aaa", "aaaa", "aaaaa"]) == 0)
    print(count_construct('123', ["1", "23", "123"]) == 2)


    #Question 5 - you can and should add more
    print("Question 5 tests")
    print(gcd(98, 56) == 14)
    print(gcd(42, 56) == 14)
    print(gcd(3, 6) == 3)
    print(gcd(-3, 6) == 3)
    print(gcd(0,3) == 3)
    print(gcd(1,3) == 1)

# ============================== END OF FILE =================================
