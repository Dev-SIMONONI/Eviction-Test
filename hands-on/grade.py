"""
TASK: Create a StudentGradeManager class.

Requirements:
1. Store students and their grades (student → list of grades).
2. Add student with empty grade list.
3. Add grade for specific student (0-100 range).
4. Calculate average grade for a student.
5. Get student with highest average.
6. Add validation for grades (0-100 range).

Example Usage:
    manager = StudentGradeManager()
    manager.add_student("Alice")
    manager.add_grade("Alice", 85)
    manager.add_grade("Alice", 92)
    print(manager.get_average("Alice"))  # 88.5
"""

# Custom Errors - IMPLEMENT THESE
class StudentExistsAlreadyError(Exception):
    def __init__(self, message ="Student Exist in the Database"):
        super().__init__(message)

class StudentDoesNotExistsError(Exception):
    def __init__(self, message = "Student Does not Exist in the Databse"):
        super().__init__(message)

class NameMustBeStringError(Exception):
    def __init__(self, message = "Student name must be a alphabetic letters only"):
        super().__init__(message)

class InvalidScoreError(Exception):
    def __init__(self, message ="Invalid score input"):
        super().__init__(message)

class ScoreOutOfRangeError(Exception):
    def __init__(self, message = "Score is out of range, score should be from 0-100"):
        super().__init__(message)

class StudentGradeManager:
    #Class Variable
    Students_Details ={}

    def __init__(self,): 
        pass
        # TODO: Initialize your data structure here
     #   try:
      #      if not student.isalpha():
       #         raise NameMustBeStringError
        #    if grades < 0.0 or grades >100.0:
         #       raise ScoreOutOfRangeError
          #  else:
           #     self.student =student
            #    self.grade = grades
        #except NameMustBeStringError as e:
         #   print(e)
        #except ScoreOutOfRangeError as e:
         #   print(e)
    
    def add_student(self, name: str) -> bool:
        """
        Add a new student with empty grade list.
        Returns True if successful, raises appropriate errors otherwise.
        """
        # TODO: Implement this method
        try:
            if not name.isalpha():
                raise NameMustBeStringError
            if name in StudentGradeManager.Students_Details:
                raise StudentExistsAlreadyError
            else:
                StudentGradeManager.Students_Details[name] =[] 
                return True
        except NameMustBeStringError as e:
            print(e)
            return False
        except StudentExistsAlreadyError as e:
            print(e)
            return False
    
    def add_grade(self, name: str, score: float) -> bool:
        """
        Add grade for a student.
        Returns True if successful, raises appropriate errors otherwise.
        """
        # TODO: Implement this method
        try:
            if not name.isalpha():
                raise NameMustBeStringError
            if name not in StudentGradeManager.Students_Details:
                raise StudentDoesNotExistsError
            if isinstance(score, float):
                raise InvalidScoreError
            if score < 0:
                raise InvalidScoreError
            if score > 100:
                raise ScoreOutOfRangeError
            else:
                StudentGradeManager.Students_Details[name].append(score)
                return True
        except NameMustBeStringError as e:
            print(e)
            return False
        except StudentDoesNotExistsError as e:
            print(e)
            return False

        except InvalidScoreError as e:
            print(e)
            return False

        except ScoreOutOfRangeError as e:
            print(e)
            return False
            
    
    def get_average(self, name: str) -> float:
        """
        Calculate average grade for a student.
        Returns average or 0.0 if no grades exist.
        Raises appropriate errors if student not found.
        """
        # TODO: Implement this method
        try:
            if not name.isalpha():
                raise NameMustBeStringError
            if name not in StudentGradeManager.Students_Details:
                raise StudentExistsAlreadyError
            if StudentGradeManager.Students_Details[name] == []:
                return 0.0
            else:
                average = 0
                for score in StudentGradeManager.Students_Details[name]:
                    average += score
                average = average / len(StudentGradeManager.Students_Details[name])
                return float(average)
            
        except NameMustBeStringError as e:
            print(e)
            return False
        except StudentExistsAlreadyError as e:
            print(e)
            return False
    
    def get_student_with_highest_average(self) -> str:
        """
        Find student with highest average grade.
        Returns student name or None if no students have grades.
        """
        # TODO: Implement this method
        highest_average= 0
        all_average =[]
        top_student =None
        for name, grade in StudentGradeManager.Students_Details.items():
            if grade:
                avg = sum(grade) / len(grade)
                if avg >highest_average:
                    highest_average =avg
                    top_student = name
        return f"{top_student}"
            
    
    def get_all_grades(self, name: str) -> list:
        """
        Get all grades for a student.
        Returns list of grades or empty list if student not found.
        """
        # TODO: Implement this method
        try:
            if not name.isalpha():
                raise NameMustBeStringError
            if name not in StudentGradeManager.Students_Details:
                raise StudentExistsAlreadyError
            else:
                return StudentGradeManager.Students_Details[name]
        except NameMustBeStringError as e:
            print(e)
            return []
        except StudentExistsAlreadyError as e:
            print(e)
            return []
    
    def get_all_students(self) -> list:
        """
        Get all student names.
        Returns list of student names.
        """
        # TODO: Implement this method
        all_students =[]
        for student in StudentGradeManager.Students_Details.keys():
            all_students.append(student)
        return all_students


manager = StudentGradeManager()
print(manager.add_student("ffff"))
print(manager.add_grade("Alice", 85))
print(manager.add_grade("Alice", 92))
print(manager.get_average("Alice"))  # 88.5
print(manager.get_all_grades("Alice"))  # 88.5
print(manager.get_all_students())