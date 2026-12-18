HOSPITAL MANAGEMENT SYSTEM  (Informatics Practices project)
===========================================================

FILES
  hospital_management.py   the menu-driven program (run this)
  patients.csv             patients table exported from MySQL
  doctors.csv              doctors table exported from MySQL
  appointments.csv         appointments table exported from MySQL
  hospital_mysql.sql       MySQL commands: creates the database, the 3 tables
                           and inserts all the records

HOW TO RUN (VS Code or IDLE)
  1. Install the libraries once, in Command Prompt / VS Code terminal:
         pip install pandas matplotlib
  2. Keep the .py file and the 3 .csv files in the SAME folder.
  3. VS Code: File > Open Folder > choose this folder, open
     hospital_management.py and press the Run button
     (or in the terminal type:  python hospital_management.py)
     IDLE: open hospital_management.py and press F5.
  4. If you get "File not found", edit the line  path = ""  near the top of
     the program and put the full folder path, e.g.
         path = "C:\\Users\\YourName\\Desktop\\Hospital_Management_System\\"
     (use double backslashes and end the path with \\ )

MYSQL PART
  Open MySQL Command Line Client (or Workbench) and run:
         source C:/path/to/hospital_mysql.sql;
  This creates the database  hospital  with the tables  patients,
  doctors  and  appointments.  The three CSV files are the exported
  copies of these tables.

NOTE
  Option 9 of the main menu saves your changes back into the CSV files.
  If you want the original data again, run the SQL script and export the
  tables again, or use the CSV files from this folder.
