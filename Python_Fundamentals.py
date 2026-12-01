
students = [
    {"name": "Lara",  "age": 23, "track": "AI",   "hours_studied": 40, "scores": [85, 90, 78]},
    {"name": "Omar",  "age": 31, "track": "Data", "hours_studied": 12, "scores": [60, 55, 70]},
    {"name": "Rim",   "age": 27, "track": "AI",   "hours_studied": 55, "scores": [95, 88, 92]},
    {"name": "Karim", "age": 19, "track": "Web",  "hours_studied": 8,  "scores": [50, 65, 40]},
    {"name": "Nour",  "age": 25, "track": "AI",   "hours_studied": 30, "scores": [75, 80, 85]},
    {"name": "Sami",  "age": 35, "track": "Data", "hours_studied": 48, "scores": [88, 91, 79]},
]

def exploring_the_data(students):
    if not students:
        print("No students found.")
        return 0
    
    # 1. Print the name of the first student and the name of the last student
    print(f"The first student name is: {students[0]['name']}, and the last student name is: {students[-1]['name']}")
    # 2. Print Rim's scores.
    for student in students:
        if student['name']== "Rim":
            print(f"Rim's scores are: {student['scores']}")
            break
    # 3. Loop through all students and print one line per student.
    for student in students:
        print(f"{student['name']} is {student['age']} years old and studies {student['track']}")    
        
def filtering(students):
    # 1. Use a loop to build a new list containing only the students in the  AI track. Print how many there are
    ai_student = []
    for student in students:
        if student['track']=='AI':
            ai_student.append(student['name'])
    print(ai_student)        
    print(len(ai_student))
    
    # 2.  Now do the same thing with a list comprehension
    ai_student = [student['name'] for student in students if student['track'] == 'AI']
    print("Students with AI track using list comprehenson: ",ai_student)
    
    # 3. Build a list of the **names** of all students who studied more than 30 hours 
    students_over30_names = [student['name'] for student in students if student['hours_studied'] > 30]
    print("Students who studied more than 30 hours: ",students_over30_names)
    
    # 4. Build a list of students who are older than 24 AND in the AI track
    ai_students_over24 = [student['name'] for student in students if student['age'] > 24 and student['track'] =='AI']
    print("Students who older than 24 years old and in the AI track: ",ai_students_over24)
    
                    
def aggregating(students):
    if not students:
        print("No students found.")
        return 0
    # 1. Calculate the average age of all students
    sum_Age = 0
    for student in students:
        sum_Age += student['age']
    print(f"The average scores for all students:{round(sum_Age/len(students), 2)} %") 
      
    # 2. calculate the total hours studied across the whole cohort
    total_hours = 0
    for student in students:
            total_hours += student['hours_studied']
    print(f"The total hours studied: {total_hours} hours")
    
    # 3. Find the student who studied the most hours. Print their name and hours
    max_student = max(students, key=lambda s: s['hours_studied'])
    print(f"Student who studied the most hours is: {max_student['name']}, studied for {max_student['hours_studied']} hours")
    
    # 4. For each student, their final grade is the average of their `scores`. Print each student's name and their final grade, rounded to 1 decimal.
    for student in students:
        print(f"name is: {student['name']}, average score is: {round(sum(student['scores'])/len(student['scores']),1)}")
            

def transforming(students):
    # 1. Write a list comprehension that produces a new list of dictionaries, each with only two keys: `name` and
    name_scores = [{'name': student['name'], 'scores': student['scores']} for student in students]   
    print(name_scores)  
    
    # 2. Build a dictionary that maps each track to the number of students in it
    dict_track = {}
    for student in students:
        track = student["track"] 
        if track in dict_track:
            dict_track[track] += 1
        else:
            dict_track[track] = 1
    print(dict_track)  
    
    # 3. Create a set of all the unique tracks in the dataset. Explain in a comment why a set is the right tool here instead of a list.
    set_track = set()
    for student in students:
        set_track.add(student['track'])
    print(set_track)          
    """
    we use sets insted of lists becuase sets don't duplicate values
    """

# Part5
def filter_by_track(students, track):
    return [student for student in students if student['track']==track]

# print(filter_by_track(students, 'AI'))
# print(filter_by_track(students, 'Data'))

def average_score(student):
    scores = student.get('scores', [])
    if not scores:
        return 0
    return sum(scores) / len(scores)
    
    
def top_student(students):
    
    if not students:
        return "", 0
    
    max_average = 0
    max_student = ""
    best_student = max(students, key=lambda student: student['scores'])
    max_average = round(average_score(best_student), 2)
    max_student = best_student["name"]
    return max_student, max_average

def summary(students):
    if not students:
        return {
            "total_students": 0,
            "average_age": 0,
            "track": set(),
        }
        
    new_dict = dict()
    new_dict["total_students"] = len(students)
    new_dict["average_age"] = round(sum([student['age'] for student in students]) / len(students),2)
    new_dict["track"] = set(student['track']  for student in students)
    return new_dict

# print(summary(students))


# Bonus — Mini Data Pipeline
def report(students, min_hours):
    if not students:
        return []
    
    stud = [student for student in students if student['hours_studied']>= min_hours]
    students_scores = []
    for i in stud:
        students_scores.append({'name': i['name'], 'average_score' : round(average_score(i), 2)})
    return students_scores    



# test exploring The data function
print("Test Part 1")
exploring_the_data(students)
print(50*"-")    

# test filtering function
print("Test Part 2")
filtering(students)
print(50*"-")    

# test aggregating function
print("Test Part 3")
aggregating(students)
print(50*"-")    
   
# test transforming function
print("Test Part 4")
transforming(students)   
print(50*"-")    

print("Test Part 5")
# test filter_by_track function
print("Students who study AI: ",filter_by_track(students, 'AI'))
print(10*"-")
print("Students who study Data: ",filter_by_track(students, 'Data'))
print(50*"-")    

# test average score
print("The average score for random student: ",round(average_score(students[0]), 2)) 
print(50*"-")    

# test top_student function
print("The Student who has the highest average score: ",top_student(students))
print(50*"-")    

# test summary function
print(summary(students))
print(50*"-") 
   
# test report function
print("The students: ", report(students, 35))     
print(50*"-")    
     
            
    