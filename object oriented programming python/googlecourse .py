friends = ['Taylor', 'Alex', 'Pat', 'Eli']
for friend in friends:
    print("Hi " + friend) 

# base=6
# height= 3
# area=(base*height)/2
# print("area of tringle is ", area)

# def greeting(name):
#     print("Welcome, " + name)
    
# greeting("Kay")
# greeting("Cameron")

# # 1) Complete the code to return the result of the conversion
# def convert_distance(km):
# 	m = km * 1000  # exactly 1000 meters in 1 kilometer
# 	return m


# # Do not indent any of the following lines of code as they are
# # meant to be located outside of the function above


# my_trip_kilometers = 55


# # 2) Convert my_trip_kilometers to meters by calling the function above
# my_trip_meters = convert_distance(my_trip_kilometers)


# # 3) Fill in the blank to print the result of converting my_trip_kilometers
# print("The distance in meters is " + str(my_trip_meters))


# def print_seconds(hours, minutes,seconds):
#    print(hours*3600+minutes*60+seconds)

# print_seconds(1,2,3)

# def hint_username(username):
#     if len(username) < 3:
#         print("Invalid username. Must be at least 3 characters long")
        
# def greeting(name):
#   if name == "Taylor":
#     return "Welcome back Taylor!"
#   else:
#     return "Hello there, " + name

# print(greeting("Taylor"))
# print(greeting("John"))

 
 
# def task_reminder(time_as_string):

#     # The following if-elif-else block assigns various strings to
#     # the variable "task" depending on specific conditions. The
#     # test conditions are set using the == equality comparison 
#     # operator. In this case, the time passed through the 
#     # "time_as_string" parameter variable is tested as the 
#     # specific condition. So, if the time  is "11:30 a.m.", then 
#     # "task" is assigned the value: "Run TPS report".
#     if time_as_string == "8:00 a.m.":
#         task = "Check overnight backup images"
#     elif time_as_string == "11:30 a.m.":
#         task = "Run TPS report"
#     elif time_as_string == "5:30 p.m.":
#         task = "Reboot servers"
#     # The else statement is a catchall for all other values of 
#     # the "time_as_string" parameter variable not listed in the
#     # if-elif block of code.
#     else:
#         task = "Provide IT Support to employees"

#     # This line returns the value of "task" to the function call.


# multiplier = 1
# result = multiplier * 5
# while result <= 50:
#     print(result)
#     multiplier += 1
#     result = multiplier * 5
# print("Done")

# def multiplication_table(number):
#     # Initialize the appropriate variable
#     multiplier= 1


#     # Complete the while loop condition.
#     while multiplier<= 5:
#         result = number * multiplier 
#         if  result > 25:
#             # Enter the action to take if the result > 25
#             break
#         print(str(number) + "x" + str(multiplier) + "=" + str(result))
        
#         # Increment the appropriate variable
#         multiplier = multiplier +1


#def is_power_of_two(number):

  # This while loop checks if the "number" can be divided by two
  # without leaving a remainder. How can you change the while loop to
  # avoid a Python ZeroDivisionError?
    #   if number<=0:
    #     return False
    #   while number % 2 == 0:
    #     number = number / 2
    #   return number==1
  # If after dividing by 2 "number" equals 1, then "number" is a power
  # of 2
  
  
# teams = [ 'Dragons', 'Wolves', 'Pandas', 'Unicorns']
# for home_team in teams:
#   for away_team in teams:
#     if home_team != away_team:
#       print(home_team + " vs " + away_team)

# greeting = 'Hello'
# for char in greeting:
# 	print(char)


