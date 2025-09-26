# Project A: Grade Management System (Computer Science)

"""

Features:
    - student should be able to input course code and score, then we calculate student GPA and store
    - student should be able to view GPA
    - update student score in a course
- Department
    - Student
        - Name
        - reg_no
        - Level
        - GPA
            - course 
                - title
                - code
                - unit load
                - score (over 100)
                - grade
"""

# dictionary | Class | List

# Department - many student
# A student - many course => GPA

department = {
    "name": "Computer Science",
    "courses": [
        { "title": "Computer Hardware", "code": "COS141", "unit_load": 3},
        { "title": "Introduction to Computer", "code": "COS101", "unit_load": 2},
        { "title": "Cybersecurity", "code": "CYB308", "unit_load": 3},
        { "title": "Data structure", "code": "COS232", "unit_load": 2}
    ],
    "students": {
        "24163": {
            "name": "Felicia",
            "level": 300,
            "GPA": 0,
            "courses": []
        },
        "24411": {
            "name": "John",
            "level": 300,
            "GPA": 0,
            "courses": []
        }
    }
}

"""
    Ask student for reg_no
    Find that student
    Ask that student scores for each course
    Compute the student GPA
    Store student GPA
    store student course
"""

"""
    - Submit scores
    - View GPA
    - View course score
    - Exit
"""

instructions = {
    "1": "Submit scores",
    "2": "View GPA",
    "3": "View course score",
    "4": "Exit"
}

"""
    (1)
    Submit scores
    # - get student reg_no
    # - get department course
    # - ask teacher to input a particular course score
    - compute GPA
    - save that course detail, including score and grade to the student courses

    (2)
"""
grades = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1,
    "F": 0
}

def get_total_unit_load():
    total = 0;
    for course in department["courses"]:
        total += course["unit_load"]

    return total

def score_grade(score):
    if score > 69 and score <= 100:
        return "A"
    elif score > 59 and score < 70:
        return "B"
    elif score > 50 and score < 60:
        return "C"
    elif score > 45 and score < 50:
        return "D"
    elif score > 40 and score < 45:
        return "E"
    elif score >= 0 and score < 40:
        return "F"
    
def calculate_gpa(total_grade, total_unit_load):
    return total_grade / total_unit_load

def submit_scores(reg_no):
    total = 0
    total_unit_load = get_total_unit_load()
    for course in department["courses"]:
        score = int(input(f"Enter score for {course["code"]}: "))

        while score < 0 or score > 100:
            score = int(input(f"{score} is invalid, Enter correct score for {course["code"]}: "))

        grade = score_grade(score)

        total = total + grades[grade] * course["unit_load"]
        department["students"][reg_no]["courses"].append({
            "title": course["title"],
            "code": course["code"],
            "unit_load": course["unit_load"],
            "score": score,
            "grade": grade
        })
    
    student_gpa = calculate_gpa(total, total_unit_load)

    department["students"][reg_no]["GPA"] = student_gpa
    """
        60 - B(4) * 3 = 12
        55 - C(3) * 2 = 6
    """
    print(f"You got {score_grade(score)} for {course["code"]}")


while True: # keep running until break
    print("Welcome to Computer Science Grade Management System")

    for key in instructions.keys():
        print(f"{key}. {instructions[key]}")
    
    command = input("What would you love to do: ")

    if command == "1":
        reg_no = input("Enter student registration number: ")
        submit_scores(reg_no)
        print(department)
    elif command == "4":
        break
