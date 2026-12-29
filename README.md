# Student Class Project (SWE304)

A `Student` class with a simple HTTP API and a simple GUI.
Requires Python 3 only; no extra packages (the GUI uses Tkinter).

## Files
| File | Purpose |
|---|---|
| `student.py` | The `Student` class |
| `student_store.py` | Stores students and validates input |
| `api.py` | HTTP API |
| `gui.py` | Graphical user interface |
| `main.py` | Entry point |

## Run
```
python main.py        # GUI
python main.py api    # API at http://127.0.0.1:8000
```

## API
| Method | Path | Action |
|---|---|---|
| GET | `/students` | List all students |
| GET | `/students/{id}` | Get one student |
| POST | `/students` | Add a student |
| PUT | `/students/{id}` | Replace a student's details |
| PATCH | `/students/{id}` | Update GPA only |
| DELETE | `/students/{id}` | Delete a student |

### Examples (macOS/Linux terminal or Git Bash)
```
curl -X POST http://127.0.0.1:8000/students -d '{"student_id":1,"name":"Ali","surname":"Yilmaz","age":21,"department":"Software Engineering","gpa":3.2}'
curl http://127.0.0.1:8000/students
curl -X PATCH http://127.0.0.1:8000/students/1 -d '{"gpa":3.5}'
curl -X DELETE http://127.0.0.1:8000/students/1
```

Data is kept in memory, so it is cleared when the program closes.
The API and the GUI each keep their own list.
