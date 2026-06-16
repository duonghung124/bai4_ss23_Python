from data.students import student_records
import utils.string_utils as su
from reports import report_generator

def main():
    while True:

        choice = input("Chọn chức năng (1-5): ")
        
        if choice == '1':
            report_generator.display_student_scores(student_records)
        elif choice == '2':
            su.normalize_student_names(student_records)