# ========================================
# SMART ATTENDANCE SYSTEM FOR ENGINEERING STUDENTS
# ========================================
# This system manages student attendance efficiently
# Features: CSV storage, attendance calculation, report generation
# ========================================

import csv
import os
from datetime import datetime
from collections import defaultdict

# Try to import colorama for colored output (optional)
try:
    from colorama import Fore, Back, Style, init
    init()  # Initialize colorama
    COLORS_AVAILABLE = True
except ImportError:
    COLORS_AVAILABLE = False
    print("⚠️  Note: Install colorama for colored output: pip install colorama")


# ========================================
# COLOR HELPERS
# ========================================
def print_header(text):
    """Print formatted header text"""
    if COLORS_AVAILABLE:
        print(f"\n{Back.BLUE}{Fore.WHITE}{Style.BRIGHT}{'='*50}{Style.RESET_ALL}")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT}{text:^50}{Style.RESET_ALL}")
        print(f"{Back.BLUE}{Fore.WHITE}{Style.BRIGHT}{'='*50}{Style.RESET_ALL}\n")
    else:
        print(f"\n{'='*50}\n{text:^50}\n{'='*50}\n")


def print_success(text):
    """Print success message"""
    if COLORS_AVAILABLE:
        print(f"{Fore.GREEN}✓ {text}{Style.RESET_ALL}")
    else:
        print(f"✓ {text}")


def print_error(text):
    """Print error message"""
    if COLORS_AVAILABLE:
        print(f"{Fore.RED}✗ {text}{Style.RESET_ALL}")
    else:
        print(f"✗ {text}")


def print_warning(text):
    """Print warning message"""
    if COLORS_AVAILABLE:
        print(f"{Fore.YELLOW}⚠️  {text}{Style.RESET_ALL}")
    else:
        print(f"⚠️  {text}")


def print_info(text):
    """Print info message"""
    if COLORS_AVAILABLE:
        print(f"{Fore.CYAN}ℹ {text}{Style.RESET_ALL}")
    else:
        print(f"ℹ {text}")


# ========================================
# 1. READ STUDENTS FROM FILE
# ========================================
def read_students(filename="students.txt"):
    """
    Read student details from a text file.
    
    File format: Name,RollNumber,USN
    Example: Rahul,1,EC001
    
    Returns:
        list: List of dictionaries containing student details
    """
    students = []
    
    # Check if file exists
    if not os.path.exists(filename):
        print_error(f"File '{filename}' not found!")
        print_info("Creating sample 'students.txt' file...")
        create_sample_students_file(filename)
        return read_students(filename)
    
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()
                # Skip empty lines
                if not line:
                    continue
                
                # Split the line by comma
                parts = line.split(',')
                
                # Validate the format
                if len(parts) != 3:
                    print_warning(f"Skipping invalid line: {line}")
                    continue
                
                # Create student dictionary
                student = {
                    'name': parts[0].strip(),
                    'roll_number': parts[1].strip(),
                    'usn': parts[2].strip()
                }
                students.append(student)
        
        print_success(f"Loaded {len(students)} students from '{filename}'")
        return students
    
    except Exception as e:
        print_error(f"Error reading file: {e}")
        return []


# ========================================
# 2. CREATE SAMPLE STUDENTS FILE
# ========================================
def create_sample_students_file(filename="students.txt"):
    """Create a sample students.txt file for reference"""
    sample_data = """Rahul,1,EC001
Rohit,2,EC002
Priya,3,EC003
Aman,4,EC004
Sneha,5,EC005
Vikram,6,EC006
Ananya,7,EC007
Arjun,8,EC008"""
    
    try:
        with open(filename, 'w') as file:
            file.write(sample_data)
        print_success(f"Sample '{filename}' file created!")
    except Exception as e:
        print_error(f"Error creating file: {e}")


# ========================================
# 3. VALIDATE ATTENDANCE INPUT
# ========================================
def validate_attendance(value):
    """
    Validate attendance input (P or A only).
    
    Args:
        value (str): Input value to validate
    
    Returns:
        bool: True if valid (P or A), False otherwise
    """
    return value.upper() in ['P', 'A']


# ========================================
# 4. TAKE ATTENDANCE
# ========================================
def take_attendance(students):
    """
    Take attendance for all students.
    
    Args:
        students (list): List of student dictionaries
    
    Returns:
        dict: Dictionary with {student_usn: attendance_status}
    """
    attendance = {}
    
    print_header("TAKE ATTENDANCE")
    
    # Display today's date
    today = datetime.now().strftime("%d-%B-%Y")
    print_info(f"Today's Date: {today}")
    print(f"(Enter 'P' for Present, 'A' for Absent)\n")
    
    # Take attendance for each student
    for student in students:
        name = student['name']
        usn = student['usn']
        
        while True:
            try:
                status = input(f"{name} ({usn}): ").strip().upper()
                
                # Validate input
                if not validate_attendance(status):
                    print_error("Invalid input! Please enter 'P' for Present or 'A' for Absent.")
                    continue
                
                attendance[usn] = status
                break
            
            except KeyboardInterrupt:
                print_error("\nAttendance entry cancelled!")
                return None
            except Exception as e:
                print_error(f"Error: {e}")
    
    return attendance


# ========================================
# 5. SAVE ATTENDANCE TO CSV
# ========================================
def save_attendance(students, attendance, filename="attendance.csv"):
    """
    Save attendance records to CSV file.
    
    Creates file with headers if it doesn't exist.
    Appends new attendance records to the file.
    
    Args:
        students (list): List of student dictionaries
        attendance (dict): Dictionary with attendance records
        filename (str): CSV filename to save
    """
    
    if not attendance:
        print_error("No attendance data to save!")
        return False
    
    try:
        # Get today's date as column header
        today = datetime.now().strftime("%d-%m-%Y")
        
        # Check if file exists
        file_exists = os.path.exists(filename)
        
        # Create a mapping of USN to student info
        usn_to_student = {student['usn']: student for student in students}
        
        if not file_exists:
            # Create new file with headers
            with open(filename, 'w', newline='') as file:
                writer = csv.writer(file)
                
                # Write header row
                headers = ['Name', 'Roll Number', 'USN', today]
                writer.writerow(headers)
                
                # Write student records with attendance
                for student in students:
                    usn = student['usn']
                    row = [
                        student['name'],
                        student['roll_number'],
                        usn,
                        attendance.get(usn, '')
                    ]
                    writer.writerow(row)
            
            print_success(f"New attendance file created: '{filename}'")
        
        else:
            # File exists - update or append column
            # Read existing data
            rows = []
            headers = []
            
            with open(filename, 'r', newline='') as file:
                reader = csv.reader(file)
                rows = list(reader)
                if rows:
                    headers = rows[0]
            
            # Check if today's date is already in headers
            if today in headers:
                # Update existing column
                date_index = headers.index(today)
                for i in range(1, len(rows)):
                    usn = rows[i][2] if len(rows[i]) > 2 else ''
                    if usn in attendance:
                        if len(rows[i]) <= date_index:
                            rows[i].extend([''] * (date_index - len(rows[i]) + 1))
                        rows[i][date_index] = attendance[usn]
            else:
                # Add new column for today
                headers.append(today)
                for i in range(1, len(rows)):
                    usn = rows[i][2] if len(rows[i]) > 2 else ''
                    if usn in attendance:
                        rows[i].append(attendance[usn])
                    else:
                        rows[i].append('')
                
                # Update header
                rows[0] = headers
            
            # Write updated data back
            with open(filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(rows)
            
            print_success(f"Attendance updated in '{filename}'")
        
        return True
    
    except Exception as e:
        print_error(f"Error saving attendance: {e}")
        return False


# ========================================
# 6. READ ATTENDANCE RECORDS
# ========================================
def read_attendance_records(filename="attendance.csv"):
    """
    Read all attendance records from CSV file.
    
    Returns:
        tuple: (records dict, all columns list)
    """
    records = defaultdict(lambda: {'name': '', 'roll': '', 'usn': '', 'attendance': {}})
    dates = []
    
    if not os.path.exists(filename):
        return records, dates
    
    try:
        with open(filename, 'r', newline='') as file:
            reader = csv.reader(file)
            
            # Read header row (dates)
            headers = next(reader)
            dates = headers[3:] if len(headers) > 3 else []
            
            # Read student records
            for row in reader:
                if len(row) >= 3:
                    name = row[0]
                    roll = row[1]
                    usn = row[2]
                    
                    records[usn] = {
                        'name': name,
                        'roll': roll,
                        'usn': usn,
                        'attendance': {}
                    }
                    
                    # Store attendance for each date
                    for i, date in enumerate(dates):
                        if len(row) > 3 + i:
                            records[usn]['attendance'][date] = row[3 + i]
        
        return records, dates
    
    except Exception as e:
        print_error(f"Error reading attendance records: {e}")
        return records, dates


# ========================================
# 7. CALCULATE ATTENDANCE PERCENTAGE
# ========================================
def calculate_percentage(usn, records):
    """
    Calculate attendance percentage for a student.
    
    Args:
        usn (str): Student USN
        records (dict): Attendance records
    
    Returns:
        tuple: (total_present, total_working_days, percentage)
    """
    if usn not in records:
        return 0, 0, 0.0
    
    student_record = records[usn]
    attendance = student_record['attendance']
    
    # Count present days
    total_present = sum(1 for status in attendance.values() if status.upper() == 'P')
    
    # Count total working days (all non-empty attendance entries)
    total_working_days = len(attendance)
    
    # Calculate percentage
    if total_working_days == 0:
        percentage = 0.0
    else:
        percentage = (total_present / total_working_days) * 100
    
    return total_present, total_working_days, percentage


# ========================================
# 8. SHOW ATTENDANCE REPORT
# ========================================
def show_report(filename="attendance.csv"):
    """
    Display final attendance report for all students.
    
    Shows:
    - Student name and USN
    - Total present and working days
    - Attendance percentage
    - Low attendance warning if < 75%
    """
    records, dates = read_attendance_records(filename)
    
    if not records:
        print_error("No attendance records found!")
        return
    
    print_header("ATTENDANCE REPORT")
    
    if not dates:
        print_info("No attendance records yet.")
        return
    
    # Display report for each student
    for usn in sorted(records.keys()):
        student = records[usn]
        name = student['name']
        total_present, total_working_days, percentage = calculate_percentage(usn, records)
        
        # Format the report line
        report_line = f"{name} ({usn}) - {total_present}/{total_working_days} days - {percentage:.1f}%"
        
        # Check if attendance is low and show warning
        if percentage < 75 and total_working_days > 0:
            print_warning(report_line)
        elif total_working_days == 0:
            print_info(report_line)
        else:
            print_success(report_line)


# ========================================
# 9. SEARCH STUDENT BY USN
# ========================================
def search_student_by_usn(usn, filename="attendance.csv"):
    """
    Search and display attendance details for a specific student.
    
    Args:
        usn (str): Student USN to search
        filename (str): CSV filename
    """
    records, dates = read_attendance_records(filename)
    
    if usn not in records:
        print_error(f"Student with USN '{usn}' not found!")
        return
    
    student = records[usn]
    total_present, total_working_days, percentage = calculate_percentage(usn, records)
    
    print_header(f"STUDENT DETAILS - {student['name']}")
    
    print(f"Name: {student['name']}")
    print(f"USN: {student['usn']}")
    print(f"Roll Number: {student['roll']}")
    print(f"\nAttendance Summary:")
    print(f"  Total Present: {total_present} days")
    print(f"  Total Days: {total_working_days} days")
    print(f"  Percentage: {percentage:.1f}%")
    
    if total_working_days > 0:
        print(f"\nDaily Attendance:")
        for date in dates:
            status = student['attendance'].get(date, '-')
            status_display = "Present" if status == 'P' else "Absent" if status == 'A' else "No Record"
            print(f"  {date}: {status_display}")
    
    # Low attendance warning
    if percentage < 75 and total_working_days > 0:
        print_warning(f"Low attendance! Current: {percentage:.1f}% (Below 75% threshold)")


# ========================================
# 10. MONTHLY REPORT
# ========================================
def monthly_report(month=None, year=None, filename="attendance.csv"):
    """
    Display attendance report for a specific month.
    
    Args:
        month (int): Month number (1-12), default is current month
        year (int): Year, default is current year
        filename (str): CSV filename
    """
    if month is None:
        month = datetime.now().month
    if year is None:
        year = datetime.now().year
    
    records, dates = read_attendance_records(filename)
    
    if not dates:
        print_error("No attendance records found!")
        return
    
    # Filter dates for the specified month
    month_str = f"{month:02d}-{year}" if month < 10 else f"{month}-{year}"
    month_dates = [d for d in dates if d.endswith(month_str) or d.endswith(f"-{year}") and d.split('-')[0] == f"{month:02d}"]
    
    if not month_dates:
        print_error(f"No records found for {month:02d}/{year}")
        return
    
    print_header(f"MONTHLY REPORT - {month:02d}/{year}")
    
    for usn in sorted(records.keys()):
        student = records[usn]
        name = student['name']
        
        # Count present days in this month
        month_present = sum(1 for date in month_dates 
                           if student['attendance'].get(date, '').upper() == 'P')
        month_days = len(month_dates)
        
        if month_days > 0:
            month_percentage = (month_present / month_days) * 100
        else:
            month_percentage = 0.0
        
        report_line = f"{name} ({usn}) - {month_present}/{month_days} days - {month_percentage:.1f}%"
        
        if month_percentage < 75 and month_days > 0:
            print_warning(report_line)
        else:
            print_success(report_line)


# ========================================
# 11. MAIN MENU
# ========================================
def main_menu():
    """Display main menu and handle user choices"""
    
    print_header("SMART ATTENDANCE SYSTEM")
    
    while True:
        print("\n📋 MENU OPTIONS:")
        print("1. Take Attendance")
        print("2. View Attendance Report")
        print("3. Search Student by USN")
        print("4. View Monthly Report")
        print("5. Exit")
        
        choice = input("\n👉 Enter your choice (1-5): ").strip()
        
        if choice == '1':
            # Load students and take attendance
            students = read_students()
            if students:
                attendance = take_attendance(students)
                if attendance:
                    save_attendance(students, attendance)
        
        elif choice == '2':
            # Show attendance report
            show_report()
        
        elif choice == '3':
            # Search student by USN
            usn = input("Enter Student USN: ").strip().upper()
            search_student_by_usn(usn)
        
        elif choice == '4':
            # Show monthly report
            try:
                month = int(input("Enter month (1-12): ").strip())
                year = int(input("Enter year (e.g., 2026): ").strip())
                
                if 1 <= month <= 12:
                    monthly_report(month, year)
                else:
                    print_error("Invalid month! Please enter 1-12.")
            except ValueError:
                print_error("Invalid input! Please enter numbers.")
        
        elif choice == '5':
            print_success("Thank you for using Smart Attendance System! Goodbye!")
            break
        
        else:
            print_error("Invalid choice! Please try again.")


# ========================================
# 12. MAIN ENTRY POINT
# ========================================
if __name__ == "__main__":
    main_menu()
