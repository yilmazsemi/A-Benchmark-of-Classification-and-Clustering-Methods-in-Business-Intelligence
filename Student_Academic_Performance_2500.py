import pandas as pd
import numpy as np

np.random.seed(42)
n = 2500

# ── Temel özellikler ──────────────────────────────────────────
age                      = np.random.randint(17, 30, n)
gender                   = np.random.choice(['Male', 'Female'], n)
study_hours              = np.round(np.random.uniform(0.5, 12.0, n), 1)
attendance_rate          = np.random.randint(30, 100, n)
previous_gpa             = np.round(np.random.uniform(1.0, 4.0, n), 2)
sleep_hours              = np.round(np.random.uniform(4.0, 10.0, n), 1)
part_time_job            = np.random.choice(['Yes', 'No'], n)
internet_access          = np.random.choice(['Yes', 'No'], n)
family_income            = np.random.choice(['Low', 'Medium', 'High'], n)
parent_education         = np.random.choice(['Primary', 'Secondary',
                                              'University', 'Postgraduate'], n)
extracurricular          = np.random.choice(['None', 'One', 'Two', 'Three+'], n)
mental_health_score      = np.random.randint(1, 11, n)
distance_to_school       = np.random.randint(1, 50, n)
num_absences             = np.random.randint(0, 40, n)

# ── Mantıksal hedef değişken ──────────────────────────────────
def assign_performance(i):
    score = 0
    if study_hours[i] >= 7:       score += 3
    elif study_hours[i] >= 4:     score += 1
    if attendance_rate[i] >= 85:  score += 3
    elif attendance_rate[i] >= 65: score += 1
    if previous_gpa[i] >= 3.5:    score += 3
    elif previous_gpa[i] >= 2.5:  score += 1
    if num_absences[i] <= 5:      score += 2
    elif num_absences[i] <= 15:   score += 1
    if mental_health_score[i] >= 7: score += 1
    if part_time_job[i] == 'No':  score += 1

    if score >= 9:    return 'High'
    elif score >= 5:  return 'Medium'
    else:             return 'Low'

performance = [assign_performance(i) for i in range(n)]

# ── DataFrame oluştur ve kaydet ───────────────────────────────
df = pd.DataFrame({
    'Age':                      age,
    'Gender':                   gender,
    'Study_Hours_Per_Day':      study_hours,
    'Attendance_Rate':          attendance_rate,
    'Previous_GPA':             previous_gpa,
    'Sleep_Hours':              sleep_hours,
    'Part_Time_Job':            part_time_job,
    'Internet_Access':          internet_access,
    'Family_Income_Level':      family_income,
    'Parent_Education':         parent_education,
    'Extracurricular_Activities': extracurricular,
    'Mental_Health_Score':      mental_health_score,
    'Distance_to_School_km':    distance_to_school,
    'Num_Absences':             num_absences,
    'Academic_Performance':     performance
})

df.to_csv('Student_Academic_Performance_2500.csv', index=False)
print(f"Dataset oluşturuldu: {df.shape}")
print(df['Academic_Performance'].value_counts())