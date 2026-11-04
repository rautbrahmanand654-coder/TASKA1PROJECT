 # 1.Product of three numbers using function.
# def product(a,b,c):
#    s= a*b*c 
#    print("Product of three numbers is:",s)
# product(2,3,4)


# 2. WAF to print the elements of a list in a single line.
# cities = ["Delhi","Mumbai","Bangalore","Chennai"]
# heroes =["Superman","Batman","Spiderman","Ironman"]

# def print_list_elements(list):
#     for i in list:
#         print(i, end="  ")
# print_list_elements(heroes)


# 3. WAF to convert USD to INR. (1 USD = 82.74 INR)

# def user_input():
#     usd = float(input("Enter the amount in USD:"))
#     return usd
# def convert_to_inr(usd_amount):
#     inr_amount = usd_amount * 82.74
#     return inr_amount


# 4. WAP to print factorial of a number using recursion.

# n = int(input("enter a number:"))
# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * fact(n-1)
    
# print(f"{n}!=",fact(n))


# 5. WAP to print all elements in a list using recursion.

# def print_list(list,idx):
#     if (idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list,idx+1)
# games = ["Football","volleyball","Cricket"]
# print_list(games)


# 6. Create a new file"practice.txt"using python. Add the following data in it:
       #  Hi everyone
       # we are learning File I/O
       # using Java.
       # I like programming in Java.
# with open("practice.txt","w") as f:
#     f.write("Hi everyone\nwe are learning file I/O\n")
#     f.write("using java\ni like programming in java.\n")


# 7.WAF that replace all occurrences of "java" with "python" in above file.
# with open("practice.txt","r") as f:
#     data = f.read()
# new_data = data.replace("Java", "Python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)



# 8.Search if the word"learning"exists in the file or not.
# word = "learning"
# with open("practice.txt","r") as f:
#     data = f.read()
#     if data.find(word) != -1:
#         print("Found")
#     else:
#         print("not found")
       
      # OR
 
# def check_for_word():
#      word = "xlearning"
#      with open("practice.txt","r") as f:
#          data = f.read()
#          if data.find(word) != -1:
#                print("Found")
#          else:
#                print("not found")

# check_for_word()


# 9. WAF to find in which line of the file does the word "learning" occur first.
# print -1 if word not found.
# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if word in data:
#                 print(line_no)
#                 return
#             line_no +=1
#     return -1
# check_for_line()
 

 # 10. From a file containing numbers separated by comma, print the count of even numbers.
