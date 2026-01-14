import pandas as pd 

with open("Students_Grading_Dataset.csv") as f  :
    student_data = pd.read_csv(f)
    
#print(student_data)


student_at = student_data[["Attendance" , "Total_Score"]]

print(student_at)