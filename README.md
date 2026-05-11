# 📚 Smart Attendance System for Engineering Students

A complete Python-based attendance management system designed for engineering classrooms. This system handles student records, attendance tracking, percentage calculation, and comprehensive reporting.

## ✨ Features

### Core Features
✅ **Read Student Data** - Load students from `students.txt` file  
✅ **Take Attendance** - Interactive P/A input with validation  
✅ **Auto-Date Display** - Shows current date automatically  
✅ **CSV Storage** - Persistent attendance records in CSV format  
✅ **Auto-Create Headers** - Automatically creates CSV with proper headers  
✅ **Calculate Percentage** - Accurate attendance calculations  
✅ **Generate Reports** - Detailed attendance reports for all students  
✅ **Input Validation** - Only P or A accepted  
✅ **Modular Code** - Clean, organized, reusable functions  

### Optional Features
🎨 **Colored Output** - Terminal colors for better readability  
📊 **Monthly Reports** - View attendance by month  
🔍 **Search by USN** - Find specific student records  
⚠️ **Low Attendance Alerts** - Warning for attendance < 75%

## 📋 Requirements

```
Python 3.6 or higher
colorama (optional, for colored output)
```

## 🚀 Installation

### 1. Install Python
Download from [python.org](https://www.python.org/downloads/)

### 2. Install Optional Dependencies
For colored terminal output (optional but recommended):
```bash
pip install colorama
```

### 3. Prepare Student File
Create/use `students.txt` with format:
```
Name,RollNumber,USN
Rahul,1,EC001
Rohit,2,EC002
```

## 📖 Usage Guide

### Quick Start

```bash
python attendance_system.py
```

### Menu Options

**1. Take Attendance**
- Displays today's date
- Shows each student name and USN
- Wait for P (Present) or A (Absent) input
- Saves automatically to attendance.csv

**2. View Attendance Report**
- Shows all students with their attendance summary
- Format: `Name (USN) - Present/Total days - Percentage%`
- Yellow color = Low attendance (< 75%)
- Green color = Good attendance

**3. Search Student by USN**
- Enter student's USN (e.g., EC001)
- Shows complete attendance history
- Displays daily attendance records
- Shows low attendance warning if applicable

**4. View Monthly Report**
- Enter month (1-12) and year
- Shows attendance data for that specific month
- Helps track monthly performance

**5. Exit**
- Safely exit the program

## 📂 File Structure

```
├── attendance_system.py    # Main program
├── students.txt            # Student data (Input)
└── attendance.csv          # Generated attendance records
```

## 📝 File Formats

### students.txt (Input)
```
Name,RollNumber,USN
Rahul,1,EC001
Rohit,2,EC002
```

### attendance.csv (Auto-Generated)
```
Name,Roll Number,USN,11-05-2026,12-05-2026
Rahul,1,EC001,P,A
Rohit,2,EC002,P,P
```

## 🔧 Code Functions

### 1. `read_students(filename="students.txt")`
- Reads and validates student data
- Returns list of student dictionaries

### 2. `take_attendance(students)`
- Interactive attendance input
- Validates P/A entries
- Returns attendance dictionary

### 3. `save_attendance(students, attendance, filename="attendance.csv")`
- Saves or updates attendance records
- Auto-creates CSV with headers
- Appends new date columns

### 4. `calculate_percentage(usn, records)`
- Calculates attendance percentage
- Returns: (total_present, total_working_days, percentage)

### 5. `show_report(filename="attendance.csv")`
- Displays all students' attendance
- Shows low attendance warnings

### 6. `search_student_by_usn(usn, filename="attendance.csv")`
- Finds specific student details
- Shows complete history

### 7. `monthly_report(month, year, filename="attendance.csv")`
- Generates month-specific report
- Filters by date range

## 🎨 Colored Output

Install colorama for enhanced experience:
```bash
pip install colorama
```

Color meanings:
- 🟢 **Green** - Success / Good attendance (>= 75%)
- 🔴 **Red** - Error messages
- 🟡 **Yellow** - Warnings / Low attendance (< 75%)
- 🔵 **Cyan** - Information messages

## ⚙️ Configuration

### Change Attendance Threshold
Edit the threshold value in the code:
```python
if percentage < 75:  # Change 75 to desired threshold
    print_warning(report_line)
```

### Change Default Files
```python
# Modify filename parameters
read_students("custom_students.txt")
save_attendance(students, attendance, "custom_attendance.csv")
```

## 📊 Example Usage

### Session Example:
```
=================================================
        SMART ATTENDANCE SYSTEM
=================================================

📋 MENU OPTIONS:
1. Take Attendance
2. View Attendance Report
3. Search Student by USN
4. Exit

👉 Enter your choice (1-5): 1

================================================
        TAKE ATTENDANCE
================================================

ℹ Today's Date: 11-May-2026
(Enter 'P' for Present, 'A' for Absent)

Rahul (EC001): P
Rohit (EC002): A
Priya (EC003): P
```

## 🛡️ Input Validation

- ✓ Only 'P' or 'A' accepted
- ✓ Case-insensitive (p/a work too)
- ✓ Invalid entries rejected with prompt
- ✓ Empty student file handling

## 📈 Output Example

```
=================================================
        ATTENDANCE REPORT
=================================================

✓ Rahul (EC001) - 4/5 days - 80%
✗ Rohit (EC002) - 3/5 days - 60%
✓ Priya (EC003) - 5/5 days - 100%
⚠️  Low attendance! Current: 60% (Below 75% threshold)
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| students.txt not found | Program auto-creates sample file |
| No colored output | Install colorama: `pip install colorama` |
| CSV file errors | Delete attendance.csv and create new records |
| Wrong student name | Check students.txt for typos |

## 💡 Tips & Tricks

1. **Backup Records**: Copy attendance.csv before major changes
2. **Batch Import**: Edit students.txt to add multiple students at once
3. **Manual Edits**: Edit attendance.csv directly in Excel/CSV editor
4. **Export Data**: Use the CSV file with Excel/Google Sheets
5. **Auto-Refresh**: Monthly report helps track trends

## 🎓 Learning Outcomes

This project teaches:
- ✓ File handling (reading/writing)
- ✓ CSV data format
- ✓ Python dictionaries and lists
- ✓ DateTime module usage
- ✓ Function modularity
- ✓ Input validation
- ✓ Error handling
- ✓ Data calculations
- ✓ Terminal I/O
- ✓ Code organization

## 📝 License

Free to use for educational purposes.

## 👥 Support

For issues or suggestions, review the code comments or modify as needed for your requirements.

---

**Version**: 1.0  
**Last Updated**: May 2026  
**Author**: Python Beginner's Guide  

Happy Learning! 🎉
