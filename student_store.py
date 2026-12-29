"""In-memory collection of Student objects, shared by the API and the GUI."""

from student import Student

FIELDS = ("student_id", "name", "surname", "age", "department", "gpa")


def clean(field, value):
    """Validate one field and return it with the correct type."""
    if field in ("student_id", "age"):
        text = str(value).strip()
        if not text.isdecimal() or int(text) <= 0:
            raise ValueError(f"{field} must be a positive whole number")
        return int(text)
    if field == "gpa":
        try:
            gpa = float(str(value).strip())
        except ValueError:
            raise ValueError("gpa must be a number") from None
        if not 0.0 <= gpa <= 4.0:
            raise ValueError("gpa must be between 0.00 and 4.00")
        return gpa
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} cannot be empty")
    return value.strip()


def to_dict(student):
    return {field: getattr(student, field) for field in FIELDS}


class StudentStore:

    def __init__(self):
        self.students = {}

    def _validate_all(self, data):
        if not isinstance(data, dict):
            raise ValueError("student data must be a JSON object")
        missing = [f for f in FIELDS if f not in data]
        if missing:
            raise ValueError("missing fields: " + ", ".join(missing))
        return {f: clean(f, data[f]) for f in FIELDS}

    def all(self):
        return list(self.students.values())

    def get(self, student_id):
        return self.students.get(student_id)

    def add(self, data):
        values = self._validate_all(data)
        if values["student_id"] in self.students:
            raise ValueError("a student with this ID already exists")
        student = Student(**values)
        self.students[student.student_id] = student
        return student

    def replace(self, student_id, data):
        if not isinstance(data, dict):
            raise ValueError("student data must be a JSON object")
        values = self._validate_all({**data, "student_id": student_id})
        self.students[student_id] = Student(**values)
        return self.students[student_id]

    def update_gpa(self, student_id, new_gpa):
        student = self.students[student_id]
        student.update_gpa(clean("gpa", new_gpa))
        return student

    def delete(self, student_id):
        del self.students[student_id]
