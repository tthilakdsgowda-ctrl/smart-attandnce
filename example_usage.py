#!/usr/bin/env python3
# ========================================
# EXAMPLE USAGE - Smart Attendance System
# ========================================
# This file demonstrates how to use the attendance system
# programmatically without the interactive menu
# ========================================

from attendance_system import *

def example_1_basic_usage():
    """Example 1: Basic usage - Load students and take attendance"""
    print("\n" + "="*50)
    print("EXAMPLE 1: BASIC USAGE")
    print("="*50 + "\n")
    
    # Step 1: Read students from file
    students = read_students("students.txt")
    
    if not students:
        print("No students found!")
        return
    
    print(f"Loaded {len(students)} students:\n")
    for student in students:
        print(f"  - {student['name']} ({student['usn']})")


def example_2_view_existing_report():
    """Example 2: View existing attendance report"""
    print("\n" + "="*50)
    print("EXAMPLE 2: VIEW EXISTING REPORT")
    print("="*50 + "\n")
    
    show_report()


def example_3_calculate_specific_student():
    """Example 3: Calculate attendance for specific student"""
    print("\n" + "="*50)
    print("EXAMPLE 3: SPECIFIC STUDENT CALCULATION")
    print("="*50 + "\n")
    
    records, dates = read_attendance_records()
    
    # Check first available student
    if records:
        usn = list(records.keys())[0]
        student = records[usn]
        total_present, total_days, percentage = calculate_percentage(usn, records)
        
        print(f"Student: {student['name']}")
        print(f"USN: {usn}")
        print(f"Total Present: {total_present} days")
        print(f"Total Working Days: {total_days} days")
        print(f"Attendance: {percentage:.2f}%")
        
        if percentage < 75:
            print_warning(f"Low attendance! Below 75% threshold")


def example_4_search_by_usn():
    """Example 4: Search student by USN"""
    print("\n" + "="*50)
    print("EXAMPLE 4: SEARCH BY USN")
    print("="*50 + "\n")
    
    search_student_by_usn("EC001")


def example_5_monthly_data():
    """Example 5: View monthly data"""
    print("\n" + "="*50)
    print("EXAMPLE 5: MONTHLY DATA")
    print("="*50 + "\n")
    
    # View current month
    monthly_report()


def example_6_data_overview():
    """Example 6: Get data overview"""
    print("\n" + "="*50)
    print("EXAMPLE 6: DATA OVERVIEW")
    print("="*50 + "\n")
    
    records, dates = read_attendance_records()
    
    print(f"Total Students: {len(records)}")
    print(f"Date Columns: {len(dates)}")
    
    if dates:
        print(f"Dates Recorded: {', '.join(dates)}")
    else:
        print("No attendance records yet")
    
    print("\nStudent Details:")
    for usn, data in records.items():
        total_present, total_days, percentage = calculate_percentage(usn, records)
        print(f"  {data['name']} - {percentage:.1f}%")


def run_all_examples():
    """Run all examples"""
    print("\n")
    print_header("SMART ATTENDANCE SYSTEM - EXAMPLES")
    
    print("This script demonstrates various features of the attendance system.\n")
    
    # Example 1: Basic usage
    example_1_basic_usage()
    
    # Example 2: View report
    example_2_view_existing_report()
    
    # Example 3: Calculate for specific student
    example_3_calculate_specific_student()
    
    # Example 4: Search by USN
    example_4_search_by_usn()
    
    # Example 5: Monthly data
    example_5_monthly_data()
    
    # Example 6: Data overview
    example_6_data_overview()
    
    print("\n" + "="*50)
    print("EXAMPLES COMPLETED")
    print("="*50 + "\n")
    print("For interactive menu, run: python attendance_system.py\n")


if __name__ == "__main__":
    try:
        run_all_examples()
    except KeyboardInterrupt:
        print_error("\nExample execution cancelled!")
    except Exception as e:
        print_error(f"Error: {e}")
