#1 WAP to check whether a number is positive or negative.
# num = int(input("Enter a number:"))
# if num>0:
#     print(num,"is positive.")
# else:
#     print(num,"is negative.")


#2. WAP to check if a person is eligible to vote(age>=18).
# person_age = int(input("Enter the age:"))
# if person_age>=18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")


#3. WAP to check whether a number is divisible by 5.numbers = [10, 20, 30, 40]
# num = int(input("Enter a number:"))
# if num%5==0:
#     print(num,"is divisible by 5.")
# else:
#     print(num,"is not divisible by 5.")


#4 WAP to check whether a year is a leap year.
# year =int(input("Enter a leap year:"))
# if year%4==0 and year%100!=0:
#     print(year,"is a leap")  
# else: 
#     print(year," is not a leap year.")



#5. WAP to assign grades:(Marks>=90:A+,Marks>=80:A,Marks>=70:B+)
# marks = int(input("Enter your marks:"))
# if marks>=90:
#     print("A+")
# elif marks>=80:
#     print("A")
# elif marks>=70:
#     print("B+")
# else:
#     print("not supported marks")



#6. Program to check if a character is a vowel or consonant
# ch = input("Enter a character: ")
# Convert to lowercase for uniformity
# ch = ch.lower()
# if ch in ['a', 'e', 'i', 'o', 'u']:
#     print(f"{ch} is a vowel.")
# elif ch.isalpha():
#     print(f"{ch} is a consonant.")
# else:
#    print("Invalid input! Please enter an alphabet character.")



#7. WAP to check whether a number is between 1 to 100.
# num = int(input("Enter a number:"))
# if 1<=num<=100:
#     print(f"{num} is between 1 to 100")
# else:
#     print(f"{num} is not between 1 to 100")


#8 sum from 1 to 100:
# sum = 0
# for i in range(1,101):
#    sum +=i or # sum =sum+i
# print(sum)


#9. print number from 10 to 1 using a for loop:
# for i in range(10,0,-1):
#     print(i)
    

#10. print all odd number from 1 to 50:
# for i in range(1,51,2):
#     print(i)


#11. Find the sum of even number from 1 to 100.
# sum = 0
# for i in range(0,101,2):
#     if i%2==0:
#         sum = sum + i
# print("sum of even number=",sum)


#12. Print the multiplication table of any number entered by the user.
# n = int(input("Enter a number:"))
# print(f"Multiplication table of {n} :")   
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")


#13. Find the largest number in a list.
# list1 = [12,34,25,10]
# print("The largest number in a list =",list1[1])


#14. WAP to input user's first name & print its length.
# user_name = input("Enter the username:")
# len1 =len(user_name)
# print(len1)


#15. WAP to check if a number entered by the user is odd or even.
# a = int(input("Enter a number:"))
# if a%2==0:
#     print(a,"is an even number.")
# else:
#     print(a,"is odd number.")


#16. WAP to enter traffic signal rule and print it.
# light_signal = input("Enter the traffic signal color(red,yellow,green):")
# if light_signal=="red":
#     print("stop")
# elif light_signal=="yellow":
#     print("ready")
# else:
#     print("go")


#17. WAP to ask the user to enter names of their 3 favourite movies & store them in a list.
# movies = []
# movies.append(input("Enter your first movie_name:"))
# movies.append(input("Enter your second movie_name:"))
# movies.append(input("Enter your third movie_name:"))
# print(movies)   #OR
# movies = []
# mov1 = (input("Enter your first movie_name:"))
# movies.append(mov1)
# mov2 = (input("Enter your second movie_name:")
# movies.append(mov2)
# mov3 = (input("Enter your third movie_name:"))
# movies.append(mov3)
# print(movies)


#18. WAP to check if a list contains a palindrome of elements.
# list1 = [1,2,1]
# list2 = list1.copy()
# list2.reverse()
# if list2==list1:
#     print("palindrome")
# else:
#     print("not palindrome")


# 19.Print numbers from 1 to 100.
# i = 1
# while i<=100:
#     print(i)
#     i+=1


# 20. Print numbers from 100 to 1.
# i=100
# while i>=1:
#     print(i)
#     i-=1


# 21.Display [1,4,9,16,25,36,49,64,81,100].
# num = [1,4,9,16,25,36,49,64,81,100]
# idx = 0
# while idx<len(num):
#     print(num[idx])
#     idx+=1

#22.WAP to enter a number and print odd numbers from 1 to that number.
# num = int(input("Enter a number:"))
# i = 1
# while i<=num:
#     if i%2==0:  #if i%2!=0: for even number
#         i+=1
#         continue
#         print(i)
#         i+=1


# 23.WAP to find the factorial of first n numbers.
# n = int(input("Enter a number:"))
# f=1
# for i in range(1,n+1):
#     f *= i
#print(f"Factorial of {n} is {f}")  # Or #print(f"{n}! = {f}")


