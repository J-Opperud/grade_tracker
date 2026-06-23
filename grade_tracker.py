

import csv


# ============================================================
# FUNCTION 1: Load data from CSV
# ============================================================
#reusable function  can be used with any csv filepath a place holder
def load_students(filepath: str) -> list[dict]:
    """ Append each student record to build full dataset"""
    students = [] # empty list 
    
    
    with open(filepath, "r", newline="") as file:#place holder "r" reading str. newline deals with any off spacing or misprinting
        
        reader = csv.DictReader(file)
        
        for row in reader:
            students.append(row) #places data in empty list 
           
    return students# returning the full appended lists when called


# ============================================================
# FUNCTION 2: Calculate average, handling missing values
# ============================================================
#raw data > clean data > Calculation 
def calculate_average(grades: list) -> float | None:
    """ raw data > clean data > Calculation average  """
    valid_grades = []# empty list to place all calcuable grade in.
    
    for grade in grades: 
        try: 
            valid_grades.append(float(grade)) #modifies our list with good values and turns them from str > float  
        except ValueError:# skips over the blanks
            continue
    
    if not valid_grades:
            return None
    
    average = sum(valid_grades) / len(valid_grades)
    
    return round(average, 1) # turning our avg. into decemal in the return value for clean output


# ============================================================
# FUNCTION 3: Assign letter grade
# ============================================================

def get_letter_grade(average: float | None) -> str:
    """converts  average to letter grade"""
    if average is None: # specifically handles  missing input 
        return "N/A" 
    if average >= 90:# highest to lowest logic
        return "A" 
    elif average >= 80: # using >= to difine cutoff and threshold 
        return "B"      # e.g. 59.9
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# ============================================================
# FUNCTION 4: Generate summary report
# ============================================================

def generate_report(students: list[dict]) -> dict:
    """Turn clean data into report ready lists and dictionaries"""
    student_reports = []
    all_averages = []
    grade_dist = {}
    
    for student in students:
       grades  = [ #takeing the grades from student list 
            (student["math"]), # float(student["math"]) debug error
            (student["science"]),#generate_report
            (student["english"]),#float(student["english"]),
            (student["history"]) #~~~^^^^^^^^^^^^^^^^^^^^
       ]                #ValueError: could not convert string to float:

       avg = calculate_average(grades)# call the functions c_a    grades and avg as arguments store 
       letter = get_letter_grade(avg)# the results in a vari. avg letter
       
       student_summary = {# building a dictionary with naming keys    
           "name": student["student_name"],# and value structure
           "average": avg,
           "grade": letter

       }
       student_reports.append(student_summary)
       all_averages.append(avg)
       
       if letter in grade_dist:
           grade_dist[letter] += 1 #counts each letter and adds oneto  
       else:                        #letter during the loop segment
           grade_dist[letter] = 1 # if there is no starting letter then it starts with letter as the first.
        
    total_students = len(student_reports)
       
    if not all_averages: # deals with edge cases of no avg.
        class_average = 0
        highest = 0 
        lowest = 0 
    else:
        class_average = sum(all_averages) / len(all_averages)
        highest = max(all_averages)
        lowest = min(all_averages)





    return{#building a dict. for return function call in report
         "total_students": total_students,
         "class_average": round(class_average, 1),
         "highest_average": highest,
         "lowest_average": lowest,
         "grade_distribution": grade_dist,
         "students": student_reports
}
           

   


# ============================================================
# FUNCTION 5: Write report to a file
# ============================================================

def write_report(report: dict, filepath: str) -> None:
    """'Summary Reoprt of Grading """
    with open(filepath, "w") as f:
        f.write(f"=" * 60 + "\n")# first block header
        f.write(f"Student Grade Report\n")
        f.write(f"=" * 60 + "\n")

        f.write(f"Total Students {report['total_students']}\n")
        f.write(f"Class Average {report['class_average']}\n")
        f.write(f"Highest Average {report['highest_average']}\n")
        f.write(f"Lowest Average {report['lowest_average']}\n")
        
        # dictionary > loop through dist. dict. (grade , count )
        f.write("\nGrade Distribution\n")
        for grade, count in report["grade_distribution"].items():
            f.write(f"{grade}: {count}\n") # output of the pairs loop
        
        #dictionary > loop k, v pairs
        f.write("\nIndividual Results:\n")
        for student in report["students"]:
            f.write(f"{student['name']:<15} avg: {student['average']:<5} Grade: {student['grade']}\n")# output of pairs loop
            # using :<15 :<5 for formatting, clean readablity 

# ============================================================
# MAIN — do not modify
# ============================================================

def main():
    print("Loading student data...")
    students = load_students("data/students.csv")
    print(f"Loaded {len(students)} students.")

    print("Generating report...")
    report = generate_report(students)

    print("\n--- Summary ---")
    print(f"Total students:   {report['total_students']}")
    print(f"Class average:    {report['class_average']}")
    print(f"Highest average:  {report['highest_average']}")
    print(f"Lowest average:   {report['lowest_average']}")

    print("\nGrade Distribution:")
    for grade, count in sorted(report["grade_distribution"].items()):
        print(f"  {grade}: {count}")

    print("\nTop 5 students:")
    sorted_students = sorted(
        [s for s in report["students"] if s["average"] is not None],
        key=lambda s: s["average"],
        reverse=True
    )
    for s in sorted_students[:5]:
        print(f"  {s['name']:<20} {s['average']:.1f}  ({s['grade']})")

    write_report(report, "grade_report.txt")
    print("\nReport written to grade_report.txt")


if __name__ == "__main__":
    main()
