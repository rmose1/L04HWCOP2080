# L04 Functional Program – COP2080

This program accepts four letter grades entered on a single line separated by dollar signs. 
It validates input, drops the lowest grade, applies curve logic if applicable, and displays 
results in a formatted ASCII report.

## Files
- main.py – Program execution and ASCII output
- grade_utils.py – Input validation and grade conversion functions

## How to Run
python main.py

## Example Input
A$B+$C$A

## Example Output
----------------------------------------
|          GRADE REPORT SUMMARY         |
----------------------------------------
| Grades Entered: A, B+, C, A           |
| Lowest Grade Dropped: C               |
| Calculated Average: 3.85              |
| Final Letter Grade: A                 |
----------------------------------------