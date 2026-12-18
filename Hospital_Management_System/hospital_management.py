# HOSPITAL MANAGEMENT SYSTEM
# Informatics Practices (065) - Class XII Project
# Data is stored in MySQL tables and exported to CSV files, which are
# loaded into pandas DataFrames for processing.

import pandas as pd
import matplotlib.pyplot as plt

# show all columns of a DataFrame on one line
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", None)

# Folder where the CSV files are saved (keep "" if the files are in the same
# folder as this program; otherwise e.g. "C:\\Users\\Saikat\\Desktop\\")
path = ""

pat = pd.read_csv(path + "patients.csv", index_col=0)
doc = pd.read_csv(path + "doctors.csv")
app = pd.read_csv(path + "appointments.csv", index_col=0)

while True:
    print("\nHOSPITAL MANAGEMENT SYSTEM - Main Menu")
    print("1. Fetch Data")
    print("2. DataFrame Statistics")
    print("3. Display Patient Records")
    print("4. Working on Records")
    print("5. Search Records")
    print("6. Hospital Analysis")
    print("7. Billing")
    print("8. Data Visualization")
    print("9. Save Data to CSV Files")
    print("10. Exit")
    ch = int(input("Enter your choice(1-10):"))

    # ---------------------------------------------------------- 1. FETCH
    if ch == 1:
        while True:
            print("\nFetch Data Menu")
            print("1. Patients Data")
            print("2. Doctors Data")
            print("3. Appointments Data")
            print("4. Exit")
            ch1 = int(input("Enter your choice(1-4):"))
            if ch1 == 1:
                print("Patients Data:")
                print(pat)
            elif ch1 == 2:
                print("Doctors Data:")
                print(doc)
            elif ch1 == 3:
                print("Appointments Data:")
                print(app)
            elif ch1 == 4:
                break

    # ------------------------------------------------ 2. STATISTICS
    elif ch == 2:
        t = int(input("Choose table (1.Patients 2.Doctors 3.Appointments):"))
        if t == 1:
            df = pat
        elif t == 2:
            df = doc
        else:
            df = app
        while True:
            print("\nDataFrame Statistics Menu")
            print("1. Display all column Names")
            print("2. Display the indexes")
            print("3. Display the shape")
            print("4. Display the datatypes of all the columns")
            print("5. Display the size")
            print("6. Exit")
            ch2 = int(input("Enter your choice(1-6):"))
            if ch2 == 1:
                print("Column names:")
                print(df.columns)
            elif ch2 == 2:
                print("Indexes:")
                print(df.index)
            elif ch2 == 3:
                print("Shape of the DataFrame:")
                print(df.shape)
            elif ch2 == 4:
                print("Data types of the columns:")
                print(df.dtypes)
            elif ch2 == 5:
                print("Size of the DataFrame:")
                print(df.size)
            elif ch2 == 6:
                break

    # ------------------------------------------- 3. DISPLAY RECORDS
    elif ch == 3:
        while True:
            print("\nDisplay Records Menu")
            print("1. Top 5 Records")
            print("2. Bottom 5 Records")
            print("3. Specific number of records from top")
            print("4. Specific number of records from bottom")
            print("5. Details of a specific patient")
            print("6. Exit")
            ch3 = int(input("Enter your choice(1-6):"))
            if ch3 == 1:
                print("Top 5 Records:")
                print(pat.head())
            elif ch3 == 2:
                print("Bottom 5 Records:")
                print(pat.tail())
            elif ch3 == 3:
                n = int(input("Enter how many records you want to display:"))
                print(f"Top {n} Records:")
                print(pat.head(n))
            elif ch3 == 4:
                n = int(input("Enter how many records you want to display:"))
                print(f"Bottom {n} Records:")
                print(pat.tail(n))
            elif ch3 == 5:
                pid = int(input("Enter the Patient ID:"))
                if pid in pat.index:
                    print(f"Details of Patient {pid}:")
                    print(pat.loc[pid])
                else:
                    print("Patient ID not found")
            elif ch3 == 6:
                break

    # --------------------------------------- 4. WORKING ON RECORDS
    elif ch == 4:
        while True:
            print("\nWorking on Records Menu")
            print("1. Register a new patient")
            print("2. Update a patient record")
            print("3. Delete a patient record")
            print("4. Book an appointment")
            print("5. Cancel an appointment")
            print("6. Exit")
            ch4 = int(input("Enter your choice(1-6):"))
            if ch4 == 1:
                pid = pat.index.max() + 1
                name = input("Enter patient name:")
                age = int(input("Enter age:"))
                gender = input("Enter gender (Male/Female):")
                blood = input("Enter blood group:")
                city = input("Enter city:")
                disease = input("Enter disease:")
                status = input("Enter status (OPD/Admitted):")
                print("Before Data Entry:")
                print(pat.tail(3))
                # add the new record to the DataFrame
                pat.loc[pid] = [name, age, gender, blood, city, disease, status]
                print("Patient registered with ID", pid)
                print("After Data Entry:")
                print(pat.tail(3))
            elif ch4 == 2:
                pid = int(input("Enter the Patient ID to be updated:"))
                if pid in pat.index:
                    print("Before update:")
                    print(pat.loc[pid])
                    pat.loc[pid, "Disease"] = input("Enter new disease:")
                    pat.loc[pid, "Status"] = input("Enter new status:")
                    print("Record successfully updated")
                    print("After update:")
                    print(pat.loc[pid])
                else:
                    print("Patient ID not found")
            elif ch4 == 3:
                pid = int(input("Enter the Patient ID to be deleted:"))
                if pid in pat.index:
                    pat.drop(pid, inplace=True)
                    print("Record successfully deleted")
                else:
                    print("Patient ID not found")
            elif ch4 == 4:
                aid = app.index.max() + 1
                pid = int(input("Enter Patient ID:"))
                did = int(input("Enter Doctor ID:"))
                dt = input("Enter appointment date (YYYY-MM-DD):")
                if pid in pat.index and did in doc["DoctorID"].values:
                    app.loc[aid] = [pid, did, dt, "Scheduled"]
                    print("Appointment booked with ID", aid)
                    print(app.tail(3))
                else:
                    print("Invalid Patient ID or Doctor ID")
            elif ch4 == 5:
                aid = int(input("Enter the Appointment ID to cancel:"))
                if aid in app.index:
                    app.loc[aid, "Status"] = "Cancelled"
                    print("Appointment cancelled")
                    print(app.loc[aid])
                else:
                    print("Appointment ID not found")
            elif ch4 == 6:
                break

    # ------------------------------------------------- 5. SEARCH
    elif ch == 5:
        while True:
            print("\nSearch Menu")
            print("1. Patients of a specific city")
            print("2. Patients by status (OPD/Admitted/Discharged)")
            print("3. Patients above a given age")
            print("4. Doctors of a specific department")
            print("5. Appointments on a specific date")
            print("6. Appointments of a specific doctor")
            print("7. Exit")
            ch5 = int(input("Enter your choice(1-7):"))
            if ch5 == 1:
                c = input("Enter the city name:")
                print(pat[pat["City"] == c])
            elif ch5 == 2:
                s = input("Enter the status:")
                print(pat[pat["Status"] == s])
            elif ch5 == 3:
                a = int(input("Enter the age:"))
                print(pat[pat["Age"] > a])
            elif ch5 == 4:
                d = input("Enter the department:")
                print(doc[doc["Department"] == d])
            elif ch5 == 5:
                d = input("Enter the date (YYYY-MM-DD):")
                print(app[app["ApptDate"] == d])
            elif ch5 == 6:
                did = int(input("Enter the Doctor ID:"))
                r = app[app["DoctorID"] == did]
                print("Appointments of Doctor", did)
                for i, row in r.iterrows():
                    pname = pat.loc[row["PatientID"], "Name"]
                    print(i, pname, row["ApptDate"], row["Status"])
            elif ch5 == 7:
                break

    # ----------------------------------------------- 6. ANALYSIS
    elif ch == 6:
        while True:
            print("\nHospital Analysis Menu")
            print("1. Total number of patients")
            print("2. Average, maximum and minimum age")
            print("3. Gender-wise number of patients")
            print("4. Status-wise number of patients")
            print("5. City-wise number of patients")
            print("6. Oldest and youngest patient")
            print("7. Median and mode of age")
            print("8. Patients sorted by age")
            print("9. Exit")
            ch6 = int(input("Enter your choice(1-9):"))
            if ch6 == 1:
                print("Total patients:", pat["Name"].count())
            elif ch6 == 2:
                print("Average age:", pat["Age"].mean())
                print("Maximum age:", pat["Age"].max())
                print("Minimum age:", pat["Age"].min())
            elif ch6 == 3:
                print(pat["Gender"].value_counts())
            elif ch6 == 4:
                print(pat["Status"].value_counts())
            elif ch6 == 5:
                print(pat["City"].value_counts())
            elif ch6 == 6:
                print("Oldest patient:")
                print(pat[pat["Age"] == pat["Age"].max()])
                print("Youngest patient:")
                print(pat[pat["Age"] == pat["Age"].min()])
            elif ch6 == 7:
                print("Median age:", pat["Age"].median())
                print("Mode of age:")
                print(pat["Age"].mode())
            elif ch6 == 8:
                o = input("Ascending or Descending (A/D):")
                if o == "A":
                    print(pat.sort_values("Age"))
                else:
                    print(pat.sort_values("Age", ascending=False))
            elif ch6 == 9:
                break

    # ------------------------------------------------- 7. BILLING
    elif ch == 7:
        # join appointments with doctors to get the fee of each visit
        bill = pd.merge(app, doc, on="DoctorID")
        done = bill[bill["Status"] == "Completed"]
        while True:
            print("\nBilling Menu")
            print("1. Bill of a specific patient")
            print("2. Doctor-wise earnings")
            print("3. Total earnings of the hospital")
            print("4. Exit")
            ch7 = int(input("Enter your choice(1-4):"))
            if ch7 == 1:
                pid = int(input("Enter the Patient ID:"))
                mine = done[done["PatientID"] == pid]
                if len(mine) > 0:
                    print("Bill of", pat.loc[pid, "Name"])
                    print(mine[["ApptDate", "DoctorName", "Department", "Fee"]])
                    print("Total amount payable: Rs.", mine["Fee"].sum())
                else:
                    print("No completed appointments found")
            elif ch7 == 2:
                print("Doctor-wise earnings (Rs.):")
                print(done.groupby("DoctorName")["Fee"].sum())
            elif ch7 == 3:
                print("Total earnings: Rs.", done["Fee"].sum())
            elif ch7 == 4:
                break

    # ------------------------------------------ 8. VISUALIZATION
    elif ch == 8:
        while True:
            print("\nData Visualization Menu")
            print("1. Line Graph (appointments per day)")
            print("2. Vertical Bar Graph (patients per city)")
            print("3. Horizontal Bar Graph (doctor-wise earnings)")
            print("4. Histogram (age of patients)")
            print("5. Exit")
            ch8 = int(input("Enter your choice(1-5):"))
            if ch8 == 1:
                cnt = app["ApptDate"].value_counts().sort_index()
                plt.plot(cnt.index, cnt.values, marker="o", label="Appointments")
                plt.title("Line Graph representing Appointments per Day")
                plt.xlabel("Date")
                plt.ylabel("Number of Appointments")
                plt.xticks(rotation=60)
                plt.legend()
                plt.tight_layout()
                plt.show()
            elif ch8 == 2:
                c = pat["City"].value_counts()
                plt.bar(c.index, c.values, color="teal")
                plt.title("Bar Graph representing Patients per City")
                plt.xlabel("City")
                plt.ylabel("Number of Patients")
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()
            elif ch8 == 3:
                bill = pd.merge(app, doc, on="DoctorID")
                done = bill[bill["Status"] == "Completed"]
                e = done.groupby("DoctorName")["Fee"].sum()
                plt.barh(e.index, e.values, color="orange")
                plt.title("Horizontal Bar Graph representing Doctor-wise Earnings")
                plt.xlabel("Earnings (Rs.)")
                plt.ylabel("Doctor")
                plt.tight_layout()
                plt.show()
            elif ch8 == 4:
                plt.hist(pat["Age"], bins=[0, 10, 20, 30, 40, 50, 60, 70, 80],
                         edgecolor="black", color="green")
                plt.title("Histogram representing Age of Patients")
                plt.xlabel("Age group")
                plt.ylabel("Number of Patients")
                plt.savefig("age_histogram.png")
                plt.show()
            elif ch8 == 5:
                break

    # ------------------------------------------------ 9. SAVE
    elif ch == 9:
        pat.to_csv(path + "patients.csv")
        doc.to_csv(path + "doctors.csv", index=False)
        app.to_csv(path + "appointments.csv")
        print("All data saved to CSV files successfully")

    elif ch == 10:
        print("Thank you for using Hospital Management System")
        break
