''' Exercise #1 '''


#########################################
# Question 1 - do not delete this comment
#########################################
def hey_name(name, times):
    #slicing - S[start:end:step]#
    name1 = name[0]
    name2 = name[1:]
    name1 = name1.upper()
    name2 = name2.lower()
    name_fin = "".join([name1 , name2])
    print("Hey " + name_fin + "!"*times)


#########################################
# Question 2 - do not delete this comment
#########################################

def deltoid(AB, AD, ABD, ABC):
    P = 2*(AB+AD)
    AC = ABC - 2*AB
    BD = ABD - AB - AD
    S = 0.5*AC*BD
    return P, AC, BD, S

#########################################
# Question 3 - do not delete this comment
#########################################

def is_divisible(num, divisor):
    num = int(num)
    divisor = int(divisor)
    if divisor == 0:
        print("Division by zero!")
        return 0
    elif num % divisor == 0:
        print("Number" , num , "is divisible by" , divisor)
        ans = num // divisor
        return ans
    else:
        print("Number" , num , "is not divisible by" , divisor)

#########################################
# Question 4 - do not delete this comment
#########################################
def what_triangle(side1, side2, side3):
    side1 = float(side1)
    side2 = float(side2)
    side3 = float(side3)
    if side1 + side2 > side3 and side1 + side3 > side2 and side3 + side2 > side1 :
        if side1 == side2 and side1 == side3:
            print("This is an equilateral triangle")
        elif side1 == side2 or side1 == side3 or side3 == side2:
            print("This is an isosceles triangle")
        else:
            print("This is a scalene triangle")
    else:
        print("This is not a triangle")

#########################################
# Question 5 - do not delete this comment
#########################################
def rotate_words(text, shift, word_len):
    n_o_w = len(text) // (word_len +1)
    targ = shift % n_o_w
    if targ == 0 :
        print("Error, given shift size is 0")
        return text
    else:
        A = text[0:(n_o_w - targ)*(word_len + 1):]
        B = text[(n_o_w - targ)*(word_len + 1): : ]
        fin = "".join([B , A])
        return fin

    
#########################################
# Question 6 - do not delete this comment
#########################################
def check_password(password):
    if len(password) == 0:
        print("Weak password")
    i = 0
    if password[0].isupper() :
        i = i + 1
    if password[-1].isdigit():
        i = i + 1
    if len(password) >= 8 :
        i = i + 1
    if len(password) >= 3 :
        if password[-1] != password[-2] and password[-2] != password[-3] and password[-1] != password[-3]:
            i = i + 1
    if len(password) % 2 == 0:
        if password[len(password) // 2 -1] in "#@?!" or password[len(password) // 2] in "#@?!":
            i = i + 1
    if len(password) % 2 == 1:
        if password[len(password) // 2 ] in "#@?!":
            i = i + 1
    if i <= 5 and i >= 4 :
        print("Strong password")
    elif i <= 3 and i >= 2 :
        print("Mediocre password")
    else:
        print("Weak password")
        



#######################################

if __name__ == '__main__':
    print("q1 tests")
    ## Make sure your code prints the exact strings!
    print("Expected print #1:")
    print("Hey Tom!!!")
    print("Acutal print #1:")
    hey_name('Tom', 3)

    print("Expected print #2:")
    print("Hey Roni!!!!!")
    print("Acutal print #2:")
    hey_name('roNi', 5)
    print("Make sure the expected and acutal prints are identical, including spaces, tabs etc.")

    print("\n")

    print("q2 test")
    ret_value = deltoid(20.0, 15.0, 60.0, 64.0) == (70.0, 24.0, 25.0, 300.0)
    print("Is return value correct?", ret_value)

    print("\n")
    print("q3 tests")
    print("Expected print #1:")
    print("Number 144 is divisible by 12")
    print("Actual print #1:")
    ret_value = is_divisible('144','12') == 12
    print("Is return value #1 correct?", ret_value)

    print("Expected print #2:")
    print("Number -17 is not divisible by 5")
    print("Actual print #2:")
    ret_value = is_divisible('-17', '5') is None
    print("Is return value #2 correct?", ret_value)

    print("\n")

    print("q4 tests")
    print("Expected print #1:")
    print("This is an equilateral triangle")
    print("Actual print #1:")
    what_triangle("5.3", "5.3", "5.3")

    print("Expected print #2:")
    print("This is not a triangle")
    print("Actual print #2:")
    what_triangle("2", "2", "5")

    print("\n")

    print("q5 tests")
    ret_value = rotate_words("cat dog pig ant ", 1, 3) == "ant cat dog pig "
    print("Is return value #1 correct?", ret_value)

    ret_value = rotate_words("cat dog pig ant ", -2, 3) == "pig ant cat dog "
    print("Is return value #2 correct?", ret_value)

    print("Expected print #3:")
    print("Error, given shift size is 0")

    print("Actual print #3:")
    ret_value = rotate_words("cat dog pig ant ", 4, 3) == "cat dog pig ant "
    print("Is return value #3 correct?", ret_value)

    ret_value = rotate_words("cat dog pig ant ", 5, 3) == "ant cat dog pig "
    print("Is return value #4 correct?", ret_value)

    print("Make sure the expected and acutal prints are identical, including spaces, tabs etc.")
    print("\n")

    print("q6 tests")
    print("Expected print #1:")
    print("Weak password")
    print("Actual print #1:")
    check_password("abcd111")

    print("Expected print #2:")
    print("Strong password")
    print("Actual print #2:")
    check_password("Abc!de7")

    print("Expected print #3:")
    print("Mediocre password")
    print("Actual print #3:")
    check_password("dk3#wfog")
    print("Make sure the expected and acutal prints are identical, including spaces, tabs etc.")