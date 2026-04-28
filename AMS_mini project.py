students = []
Status = " "
def add_stduent():
     n = int(input("##:How many students do you want to add : "))
     for y in range(n):
          id = input("Id : ")
          name = input("Name : ")
          students.append([id,name,0,0," "])
     
def Take_attendance():
     if len(students) == 0:
          print("|**|No students available...")
          
     for k in students:
          status = input(f"Is {k[1]} Present or Absent [P/A] : ")
          if status == "p" or status == "P":
               k[2] += 1
          if status == "a" or status == "A":
               k[3] += 1
   

def Status():
     if len(students) == 0:
          print("No students available...")
     for y in students:
          if y[3] >= 5:
               y[4] = "~~Dropped..."
          else:
               y[4] = "~~Active..."
     
     print("<>:The status has been added to the system...")
     print("<>:Check the Profile of the student...")
     
              
def show_data():
     print("Id\tName\tPresent\tAbsent\t  Status")
     
     if len(students) == 0:
          print("No students available...")
     for y in students:
          print(y[0],"\t",y[1],"\t",y[2],"\t",y[3],"\t ",y[4]) 
     
while True:
      print("============================YAHYAKHAN17================================")
      print("\t\t***Welcome to Attendance Management System***")
      print("\t\t\t***AMS Of 2nd Class***")
      print("1.Add Students...")
      print("2.Take_Attendace...")
      print("3.Status...")
      print("4.Show Profile...")
      print("5.Exit...")
      option = int(input("Enter an option [1-4] : "))     
      if option == 1:
         add_stduent()
      elif option == 2:
          Take_attendance()
      elif option == 3:
           Status()
      elif option == 4:
           show_data()
      elif option == 5:
           print("Thanks for using *yk* AMS...")
           break
      else:
           print("Invalid Input....")
        