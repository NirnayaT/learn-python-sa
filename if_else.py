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

score = 39

if score > 0:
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
else:
    print("zero")

