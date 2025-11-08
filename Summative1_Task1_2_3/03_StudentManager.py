import csv
import os
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from typing import List, Dict, Optional, Any

#  Constants & Core Logic 
FILENAME = "Marks.txt"
TOTAL_COURSEWORK_MAX = 60 
EXAM_MAX = 100
OVERALL_MAX = 160

# Data Structure for a Student Record
StudentData = List[Dict[str, Any]]

#  Utility Functions (Same as before) 

def calculate_grade(percentage: float) -> str:
    """Calculates the student's grade based on overall percentage."""
    if percentage >= 70: return 'A'
    elif percentage >= 60: return 'B'
    elif percentage >= 50: return 'C'
    elif percentage >= 40: return 'D'
    else: return 'F'

def calculate_totals(student: Dict[str, Any]) -> tuple[int, float, str]:
    """Calculates total coursework mark, overall percentage, and grade."""
    coursework_total = student['course1'] + student['course2'] + student['course3']
    overall_total = coursework_total + student['exam']
    percentage = (overall_total / OVERALL_MAX) * 100
    grade = calculate_grade(percentage)
    return coursework_total, percentage, grade

def format_student_output(student: Dict[str, Any], include_header: bool = False, is_summary: bool = False) -> str:
    """Formats a single student's record for display."""
    coursework_total, percentage, grade = calculate_totals(student)

    # Use consistent widths for tabular formatting
    NAME_W, CODE_W, CW_W, EXAM_W, PERC_W, GRADE_W = 25, 10, 15, 15, 15, 8
    
    if include_header:
        header = f"{'Students Name':<{NAME_W}}{'Student No':<{CODE_W}}{'Total C/W':<{CW_W}}{'Exam Mark':<{EXAM_W}}{'Overall %':<{PERC_W}}{'Grade':<{GRADE_W}}\n"
        header += "=" * 88 + "\n"
        return header

    if is_summary:
        return (
            f"{student['name']:<{NAME_W}}"
            f"{student['code']:<{CODE_W}}"
            f"{coursework_total:<{CW_W}}"
            f"{student['exam']:<{EXAM_W}}"
            f"{percentage:<{PERC_W}.2f}" 
            f"{grade:<{GRADE_W}}"
        )

def find_student_by_code_or_name(students: StudentData, identifier: str) -> Optional[Dict[str, Any]]:
    """Finds a student by their code or full name."""
    try:
        code = int(identifier)
        for student in students:
            if student['code'] == code: return student
    except ValueError:
        for student in students:
            if student['name'].lower() == identifier.lower(): return student
    return None

def find_student_index(students: StudentData, identifier: str) -> int:
    """Finds the index of a student by their code or full name."""
    try:
        code = int(identifier)
        for i, student in enumerate(students):
            if student['code'] == code: return i
    except ValueError:
        for i, student in enumerate(students):
            if student['name'].lower() == identifier.lower(): return i
    return -1


# File I/O Functions (Same as before) 

def load_data(filename: str = FILENAME) -> StudentData:
    """Loads student data from the text file."""
    students: StudentData = []
    # If file doesn't exist, it will be handled when the user tries to save/modify.
    if not os.path.exists(filename):
        messagebox.showwarning("File Warning", f"File '{filename}' not found. Starting with an empty list.")
        return students

    try:
        with open(filename, 'r') as file:
            file.readline() # Skip the student count line
            for line in file:
                reader = csv.reader([line.strip()])
                data = next(reader)
                
                if len(data) == 6:
                    try:
                        student = {
                            'code': int(data[0].strip()),
                            'name': data[1].strip(),
                            'course1': int(data[2].strip()),
                            'course2': int(data[3].strip()),
                            'course3': int(data[4].strip()),
                            'exam': int(data[5].strip())
                        }
                        students.append(student)
                    except ValueError:
                        print(f"Skipping line with invalid mark data: {line.strip()}")

    except Exception as e:
        messagebox.showerror("File Error", f"An error occurred during file loading: {e}")
    
    return students

def save_data(students: StudentData, filename: str = FILENAME):
    """Saves student data back to the text file."""
    try:
        with open(filename, 'w', newline='') as file:
            file.write(f"{len(students)}\n")

            for student in students:
                row = [
                    student['code'], 
                    student['name'], 
                    student['course1'], 
                    student['course2'], 
                    student['course3'], 
                    student['exam']
                ]
                # Write row in the required comma-separated format
                file.write(f"{row[0]}, {row[1]}, {row[2]},{row[3]},{row[4]},{row[5]}\n") 
        messagebox.showinfo("Success", f"Data successfully saved to {filename}.")
    except Exception as e:
        messagebox.showerror("Save Error", f"Error saving data to file: {e}")


# GUI Application Class 

class StudentApp:
    def __init__(self, master):
        self.master = master
        master.title("Student Mark Management System (Tkinter)")

        # Load data on startup
        self.students: StudentData = load_data()

        # Configure main frame
        self.main_frame = ttk.Frame(master, padding="10")
        self.main_frame.pack(fill='both', expand=True)

        # 1. Output Display Area
        self.output_label = ttk.Label(self.main_frame, text="Output Console", font=('Arial', 12, 'bold'))
        self.output_label.pack(pady=(0, 5))
        
        self.output_text = tk.Text(self.main_frame, wrap='none', width=95, height=25, font=('Consolas', 10))
        self.output_text.pack(expand=True, fill='both')

        # 2. Controls Frame
        self.control_frame = ttk.Frame(self.main_frame, padding="5")
        self.control_frame.pack(fill='x', pady=10)

        # Create Buttons
        self.create_buttons()
        
        # Set protocol for closing the window 
        master.protocol("WM_DELETE_WINDOW", self.on_closing)

    def append_output(self, text):
        """Helper to clear and display text in the output area."""
        self.output_text.delete('1.0', tk.END)
        self.output_text.insert(tk.END, text)

    def create_buttons(self):
        """Creates and places the menu buttons."""
        
        # Standard Buttons (Row 1)
        ttk.Button(self.control_frame, text="1. View All", command=self.view_all_student_records).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(self.control_frame, text="2. View Individual", command=self.view_individual_student_record).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.control_frame, text="3. Highest Score", command=lambda: self.show_student_extremes(True)).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(self.control_frame, text="4. Lowest Score", command=lambda: self.show_student_extremes(False)).grid(row=0, column=3, padx=5, pady=5)

        # Extension Buttons (Row 2)
        ttk.Button(self.control_frame, text="5. Sort Records", command=self.sort_student_records).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(self.control_frame, text="6. Add Student", command=self.add_student_record).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(self.control_frame, text="7. Delete Student", command=self.delete_student_record).grid(row=1, column=2, padx=5, pady=5)
        ttk.Button(self.control_frame, text="8. Update Record", command=self.update_student_record).grid(row=1, column=3, padx=5, pady=5)
        
        # Exit Button (Row 3, spanning columns)
        ttk.Button(self.control_frame, text="0. Exit & Save Data", command=self.on_closing, style='Danger.TButton').grid(row=2, column=0, columnspan=4, pady=10, sticky="ew")
        
        # Style for the exit button (optional aesthetic touch)
        style = ttk.Style()
        style.configure('Danger.TButton', foreground='red', font=('Arial', 10, 'bold'))


    #  Menu 1: View All
    def view_all_student_records(self):
        if not self.students:
            self.append_output("No student records available.")
            return

        output = "🎓 ALL STUDENT RECORDS\n" + "=" * 50 + "\n"
        total_percentage_sum = 0
        num_students = len(self.students)
        
        # Print header
        output += format_student_output(self.students[0], include_header=True)

        for student in self.students:
            _, percentage, _ = calculate_totals(student)
            total_percentage_sum += percentage
            output += format_student_output(student, is_summary=True) + "\n"

        # Print summary
        output += "\n" + "-" * 50 + "\n"
        output += "📊 Class Summary\n"
        output += f"Total number of students: {num_students}\n"
        average_percentage = total_percentage_sum / num_students if num_students > 0 else 0
        output += f"Average overall percentage: {average_percentage:.2f}%\n"
        output += "-" * 50 + "\n"
        
        self.append_output(output)

    #  Menu 2: View Individual 
    def view_individual_student_record(self):
        identifier = simpledialog.askstring("Input", "Enter Student Code or Full Name:")
        if not identifier: return

        student = find_student_by_code_or_name(self.students, identifier)
        
        if student:
            output = "👤 INDIVIDUAL STUDENT RECORD\n" + "=" * 50 + "\n"
            output += format_student_output(student, include_header=True)
            output += format_student_output(student, is_summary=True)
            self.append_output(output)
        else:
            messagebox.showerror("Error", f"Student '{identifier}' not found.")

    # Menu 3 & 4: Extremes 
    def show_student_extremes(self, is_highest: bool):
        if not self.students:
            self.append_output("No student records available.")
            return

        scored_students = []
        for student in self.students:
            coursework_total, _, _ = calculate_totals(student)
            overall_total = coursework_total + student['exam']
            scored_students.append((overall_total, student))

        if is_highest:
            score, student_to_show = max(scored_students, key=lambda x: x[0])
            title = "👑 HIGHEST OVERALL SCORE"
        else:
            score, student_to_show = min(scored_students, key=lambda x: x[0])
            title = "📉 LOWEST OVERALL SCORE"

        output = f"{title}\n" + "=" * 50 + "\n"
        output += format_student_output(student_to_show, include_header=True)
        output += format_student_output(student_to_show, is_summary=True)
        output += f"\nTotal Mark: {score} / {OVERALL_MAX}"
        
        self.append_output(output)

    #  Menu 5: Sort 
    def sort_student_records(self):
        sort_key = simpledialog.askinteger("Sort", "Sort by:\n1. Name\n2. Code\n3. Percentage")
        if not sort_key or sort_key not in [1, 2, 3]: return

        order = simpledialog.askstring("Order", "Order (A/D):").upper()
        reverse_sort = True if order == 'D' else False

        if sort_key == 3:
            self.students.sort(key=lambda s: calculate_totals(s)[1], reverse=reverse_sort)
        elif sort_key == 2:
            self.students.sort(key=lambda s: s['code'], reverse=reverse_sort)
        elif sort_key == 1:
            self.students.sort(key=lambda s: s['name'], reverse=reverse_sort)
        
        messagebox.showinfo("Success", "Records sorted. Displaying all records.")
        self.view_all_student_records()

    # Menu 6: Add 
    def add_student_record(self):
        new_code = simpledialog.askinteger("Input", "Enter new Student Code (1000-9999):", minvalue=1000, maxvalue=9999)
        if not new_code or any(s['code'] == new_code for s in self.students):
            if new_code: messagebox.showerror("Error", "Code already exists or invalid.")
            return

        new_name = simpledialog.askstring("Input", "Enter Student Full Name:")
        if not new_name: return

        marks = {}
        for key, prompt, max_val in [('course1', 'Course 1 (0-20):', 20), ('exam', 'Exam (0-100):', 100)]:
            val = simpledialog.askinteger("Input", f"Enter {prompt}", minvalue=0, maxvalue=max_val)
            if val is None: return
            marks[key] = val

        # Need to prompt separately for three courses
        c2 = simpledialog.askinteger("Input", "Enter Course 2 (0-20):", minvalue=0, maxvalue=20)
        c3 = simpledialog.askinteger("Input", "Enter Course 3 (0-20):", minvalue=0, maxvalue=20)
        if c2 is None or c3 is None: return


        new_student = {
            'code': new_code, 'name': new_name, 'course1': marks['course1'], 
            'course2': c2, 'course3': c3, 'exam': marks['exam']
        }
        
        self.students.append(new_student)
        messagebox.showinfo("Success", f"New student {new_name} added.")
        self.save_and_reload()

    #  Menu 7: Delete 
    def delete_student_record(self):
        identifier = simpledialog.askstring("Input", "Enter Student Code or Full Name to delete:")
        if not identifier: return

        idx = find_student_index(self.students, identifier)
        
        if idx != -1:
            student_to_delete = self.students[idx]
            if messagebox.askyesno("Confirm Delete", f"Delete {student_to_delete['name']} ({student_to_delete['code']})?"):
                self.students.pop(idx)
                messagebox.showinfo("Success", "Record deleted.")
                self.save_and_reload()
        else:
            messagebox.showerror("Error", f"Student '{identifier}' not found.")

    # Menu 8: Update 
    def update_student_record(self):
        identifier = simpledialog.askstring("Input", "Enter Student Code or Full Name to update:")
        if not identifier: return

        student_to_update = find_student_by_code_or_name(self.students, identifier)

        if not student_to_update:
            messagebox.showerror("Error", f"Student '{identifier}' not found.")
            return
        
        # Simple update approach using input dialogs
        field_choice = simpledialog.askinteger("Update", f"Update {student_to_update['name']}:\n1. Name\n2. C1\n3. C2\n4. C3\n5. Exam")
        if not field_choice or field_choice not in range(1, 6): return

        key_map = {1: 'name', 2: 'course1', 3: 'course2', 4: 'course3', 5: 'exam'}
        key = key_map[field_choice]

        if key == 'name':
            new_val = simpledialog.askstring("Input", f"Enter new name for {student_to_update['name']}:")
            if new_val: student_to_update[key] = new_val
        else:
            max_val = 20 if key.startswith('course') else 100
            new_val = simpledialog.askinteger("Input", f"Enter new {key} (0-{max_val}):", minvalue=0, maxvalue=max_val)
            if new_val is not None: student_to_update[key] = new_val

        messagebox.showinfo("Success", f"{key.capitalize()} updated for {student_to_update['name']}.")
        self.save_and_reload()

    #  Save & Exit Handlers 
    def save_and_reload(self):
        """Saves data and reloads/updates the main view."""
        save_data(self.students)
        self.view_all_student_records() # Display updated list

    def on_closing(self):
        """Handles saving data and closing the application."""
        if messagebox.askyesno("Exit", "Do you want to save all data and exit?"):
            save_data(self.students)
            self.master.destroy()
        else:
            self.master.destroy()

#  Main Execution 
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()