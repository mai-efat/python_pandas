import pandas as pd

df = pd.read_csv('G:\\vscode\\Data_analysis\\students_grades.csv')
print(df)
average_grade=df.groupby('team')['Grade'].mean()
print(average_grade)
highest_grade=df['Grade'].max()
print(highest_grade)
print("#"*50)
lowest_team=average_grade.idxmin()
print(lowest_team)
team_data = df[df['team'] == lowest_team]
print(team_data)    
max_grade = team_data['Grade'].max()
top_students = team_data[team_data['Grade'] == max_grade].head(1)
print("#"*50)
ordered_students =df.sort_values(by=['team', 'Grade'], ascending=[True, False])
print(ordered_students)
print("#"*50)
highest_team=average_grade.idxmax()
print(highest_team)
highest_team_data = df[df['team'] == highest_team]
print(highest_team_data[['team', 'Team Members']])




