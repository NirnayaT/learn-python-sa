from datetime import date

name = input("Enter name: ")
birth_year = int(input("ENter your birth year: "))

current_year = date.today()
str_year = str(current_year) 
int_year = int(str_year[:4])

print(f"Your age is {int_year - birth_year}, {name}")