import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
#for i in range(700,800):
   # print(i)
data={
      "Student_id":[str(i+1) for i in range (700,800)],
      "Hindi_marks" :np.random.randint(20,99,100),
      "Eng_marks":np.random.randint(25,90,100),
      "Sci_marks":np.random.randint(32,94,100),
      "Maths_marks":np.random.randint(30,95,100)
   }
#storing data in data frame
df=pd.DataFrame(data)
print(df)
#convert data into csv file
df.to_csv("studentdata.csv")
print("file converted succesfully")

#Plotting student hindi marks
df.plot(x = 'Student_id',y ='Hindi_marks' , kind = 'bar' ,figsize = (25 , 10))
plt.xlabel("Student_id")
plt.ylabel("Hindi_marks")
plt.show()
df.plot(x = 'Student_id',y ='Eng_marks' , kind = 'scatter',figsize = (15, 10))
plt.xlabel("Student_id")
plt.ylabel("Eng_marks")
plt.show()
df.plot(x = 'Student_id',y ='Sci_marks' , kind = 'bar',figsize = (10, 10))
plt.grid(axis='y')
plt.xlabel("Student_id")
plt.ylabel("Sci_marks")
plt.show()
df.plot(x = 'Student_id',y ='Maths_marks' , kind = 'bar',figsize = (15, 10))
plt.xlabel("Student_id")
plt.ylabel("Maths_marks")
plt.show()
df.plot(x = 'Student_id',y =['Maths_marks','Hindi_marks','Sci_marks','Maths_marks'],figsize = (15, 10))
plt.xlabel("Student_id")
plt.ylabel("All subject_marks")
plt.title("Performance of the all student",loc='right')
plt.show()

"""df['Sum']=df[['Hindi_marks','Eng_marks','Sci_marks','Maths_marks']].mean(axis=1)
print(df[['Student_id','Hindi_marks','Eng_marks','Sci_marks','Maths_marks','Sum']])"""

df['Average']=df[['Hindi_marks','Eng_marks','Sci_marks','Maths_marks']].mean(axis=1)
#print(df[['Student_id','Hindi_marks','Eng_marks','Sci_marks','Maths_marks','Average']])

df['Total_marks']=df[['Hindi_marks','Eng_marks','Sci_marks','Maths_marks']].sum(axis=1)
df['percentage']=(df['Total_marks']/400)*100

def grade(p):
    if p>=90:
     return 'A'
    elif p>=85:
      return 'B'
    elif p>=60:
      return 'C'
    elif p>=50:
      return 'D'
    elif p>=40:
      return 'E'
    else:
      return 'fail'
df['Grade']= df['percentage'].apply(grade)

#Plotting avgerage
df.plot(x = 'Student_id',y='Average' , kind = 'bar' ,figsize = (25 , 10))
plt.xlabel("Student_id")
plt.ylabel("avg marks of student")
plt.show()
df.plot(x = 'Student_id',y ='percentage', kind = 'line' ,color='Orange',figsize = (25 , 10))
plt.xlabel("Student_id")
plt.ylabel("Percentage of the student")
plt.grid(axis='y')
plt.show()              
def Result(p):
  if p>=60:
   return 'pass'   
  else:
    return 'fail'     
df['Result']= df['percentage'].apply(Result)  
print(df[['Student_id','Hindi_marks','Eng_marks','Sci_marks','Maths_marks','percentage','Average','Grade','Result']])
df['Result'].value_counts().plot(x='Student_id',y='Result',kind='bar')
plt.xlabel("Student_id")
plt.ylabel("Result")
plt.show()    
Subject=df[['Hindi_marks','Eng_marks','Sci_marks','Maths_marks']].mean()
print("Average marks of each subject")
print(Subject)
Subject.plot(kind='pie',autopct='%1.1f%%')
plt.xlabel("Average mark")
plt.ylabel("Subject")
plt.show()