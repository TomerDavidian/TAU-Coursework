''' Exercise #7. Python for Engineers.'''


#########################################
# Question 1 - do not delete this comment
#########################################
def count_words_same_edges(file_name):
    last_slash = max(file_name.rfind('/'), file_name.rfind('\\'))
    if last_slash != -1:
        out_path = file_name[:last_slash + 1] + 'q1_output.txt'
    else:
        out_path = 'q1_output.txt'
    count = 0
    with open(file_name, 'r') as in_file, open(out_path, 'w') as out_file:
        for line in in_file:
            S_line = line.strip('\n').split(' ')
            for word in S_line:
                if len(word) > 0:
                    if word.lower()[0] == word.lower()[-1]:
                        count += 1
            out_file.write(str(count) + '\n')
            count = 0

#########################################
# Question 2a - do not delete this comment
#########################################
def numbers_with_digit_sum(num):
    def get_digit_sum(n):
            current_sum = 0
            for i in str(n):
                current_sum += int(i)
            return current_sum
    file_name = f"q2a_output_{num}.txt"
    with  open(file_name, 'w') as out_file:
        for i in range(1 , num + 1):
            out_file.write(f"{i}. {i} - {get_digit_sum(i)}\n")



#########################################
# Question 2b - do not delete this comment
#########################################
def digit_sum_boom(n):
    file_name = f"q2b_output_digit_sum_boom_{n}.txt"
    def get_digit_sum(N):
            current_sum = 0
            for i in str(N):
                current_sum += int(i)
            return current_sum
    with  open(file_name, 'w') as out_file:
        for i in range(1 , n+1):
            if get_digit_sum(i) % 7 == 0 and '7' in str(i):
                out_file.write(f"boom-boom!\n")
            elif get_digit_sum(i) % 7 == 0:
                out_file.write(f"boom!\n")
            elif '7' in str(i):
                out_file.write(f"digit-boom!\n")
            else:
                out_file.write(f"{i}\n")



#########################################
# Question 3 - do not delete this comment
#########################################
def highlight_frequent_words(in_file, n):
    words_count = {}
    last_dot = in_file.rfind('.')
    out_file_name = f"{in_file[:last_dot]}_highlighted_{n}{in_file[last_dot:]}"
    with open(in_file, 'r') as file:
        lines = file.readlines()
        for line in lines:
            words = line.strip('\n').split(' ')
            for word in words:
                s_word = word.lower()
                if len(s_word) > 0:
                    if s_word in words_count:
                        words_count[s_word] += 1
                    else:
                        words_count[s_word] = 1

    with open(out_file_name, 'w') as out_file:
        for line in lines:
            words = line.strip('\n').split(' ')
            new_line_words = []

            for word in words:
                s_word = word.lower()
                if len(s_word) > 0:
                    if words_count[s_word] >= n:
                        new_line_words.append(word.upper())
                    else:
                        new_line_words.append(word)
                else:
                    new_line_words.append(word)
            
            final_line = ' '.join(new_line_words)
            out_file.write(final_line + '\n')
            
    return out_file_name



#########################################
# Question 4 - do not delete this comment
#########################################

def analyze_student_scores(students_ids, students_scores):
    scores_summary = {}
    
    with open(students_ids, "r") as names_file:
        for row in names_file:
            row_parts = row.strip().split(",")
            id_number = row_parts[0].strip()
            student_name = row_parts[1].strip()
            scores_summary[(id_number, student_name)] = (-1, -1)
            
    with open(students_scores, "r") as grades_file:
        for row in grades_file:
            row_parts = row.strip().split(",")
            id_number = row_parts[0].strip()
            grade = int(row_parts[1])
            
            for key_tuple in scores_summary.keys():
                if key_tuple[0] == id_number:
                    lowest_grade = scores_summary[key_tuple][0]
                    highest_grade = scores_summary[key_tuple][1]
                    
                    if lowest_grade == -1:
                        updated_range = (grade, grade)
                    else:
                        updated_range = (min(lowest_grade, grade), max(grade, highest_grade))
                        
                    scores_summary[key_tuple] = updated_range
                    
    return scores_summary




#########################
# main code - do not delete this comment
# You can add more validation cases below
#########################

if __name__ == "__main__":
    def compare_files(file1, file2):
        # Open both files for reading
        with open(file1, 'r') as f1, open(file2, 'r') as f2:
            # Read lines from both files
            lines1 = f1.readlines()
            lines2 = f2.readlines()

            # Check if the files have the same number of lines
            if len(lines1) != len(lines2):
                print("Files have different number of lines.")
                return

            # Compare line by line
            differences_found = False
            for i in range(len(lines1)):
                if lines1[i] != lines2[i]:
                    differences_found = True
                    print(f"Difference at line {i + 1}:")
                    print(f"File1: {lines1[i]}")
                    print(f"File2: {lines2[i]}")

            # If no differences were found, print that the files are equal
            if not differences_found:
                print("The files are identical.")


    print('==== Q1: Basic tests/output====')
    open("q1_input.txt", 'r')
    count_words_same_edges("q1_input.txt")
    compare_files("q1_output.txt", "q1_output_sol.txt")
    print("TBD: It is recommended to write here more tests of your own")

    print('==== Q2a: Basic tests/output====')
    numbers_with_digit_sum(12)
    compare_files("q2a_output_12.txt", "q2a_output_12_sol.txt")
    print("TBD: It is recommended to write here more tests of your own")

    print('==== Q2b: Basic tests/output====')
    digit_sum_boom(20)
    compare_files("q2b_output_digit_sum_boom_20.txt", "q2b_output_digit_sum_boom_20_sol.txt")
    print("TBD: It is recommended to write here more tests of your own")


    print('==== Q3: Basic tests/output====')
    highlight_frequent_words("story.txt", 2)
    highlight_frequent_words("animals.txt", 3)
    compare_files("story_highlighted_2.txt", "story_highlighted_2_sol.txt")
    compare_files("animals_highlighted_3.txt","animals_highlighted_3_sol.txt")


    print('==== Q4: Basic tests/output====')
    print(analyze_student_scores("students_ids.txt", "students_scores.txt") ==
          {('101', 'John'): (79, 79), ('102', 'Jane'): (50, 94),
           ('103', 'Emily'): (85, 100),('104', 'Yossi'): (82, 88),
           ('105', 'Ruth'): (33, 33), ('106', 'Bob'): (-1, -1)})
# ============================== END OF FILE =================================