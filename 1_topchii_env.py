import os

variable_name = "STUDENT_SURNAME"

surname = os.environ.get(variable_name)

if surname:
    print(f"Значення змінної {variable_name}: {surname}")
else:
    print(f"Змінна {variable_name} відсутня")