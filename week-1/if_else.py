items = ["apple", "banana", "cherry", "date", "elderberry"]
count = 0

if count <= len(items):
    for item in items:
        count = count + 1

print(count)    


        
#Nested if-else

# score = 0

# if score > 0:
#     if score < 40:
#         print("fail")
#     if score > 40:
#         print("pass")
#     if score == 40:
#         print("just pass")
# else:
#     print("You secured zero.")

#guard clause

score = 100

if score > 0 and score <= 100:
    if score >= 90 and score <= 100:
        print("A+")
    elif score >= 80 and score < 90:
        print("A")
    elif score >= 70 and score < 80:
        print("B+")
    elif score >= 60 and score < 70:
        print("B")
    elif score >= 50 and score < 60:
        print("C+")
    elif score > 40 and score < 50:
        print("C")
    elif score == 40:
        print("C but Just pass.")
    else:
        print("fail")
elif score == 0:
    print("zero")
else:
    print("Invalid score")



def accumulator(items):
    counts = {}  

    for item in items:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1

    return counts

items = ["apple", "banana", "cherry", "date", "elderberry", "apple", "banana", "cherry"]
print(accumulator(items))


1
#password tester using while loop

actual_password = "abc123"
total_try=5

while total_try>=0:
    input_password = input("Enter password:")
    if input_password == actual_password:
        print("logged in")
        break
    elif total_try > 0 and total_try <= 5:
        total_try = total_try -1
        print(f"you have {total_try+1} chance left.")
    elif total_try == 0:
        print("account locked")       
        break 




