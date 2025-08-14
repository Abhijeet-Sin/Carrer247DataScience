#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Pgm 1:
age = int(input("Pls Enter how Old Are You"))
if age >= 18:
    print("You are Eligible")
else:
    print("You are not eligible")


# In[2]:


# Pgm 2:
digit = int(input("Pls Enter a number"))
sum = 0
while digit != 0:
    sum = digit%10 + sum
    digit//=10

print("The SUm of Numbers is :", sum)
    


# In[7]:


#Pgm 3:
string = input("Please Enter a String")
#print(string[::-1])
newStr = ""
for i in range(len(string)):
    num = -1*(i+1)
    newStr = newStr + string[num]
print(newStr)
    


# In[8]:


#Pgm 4:
#4.	Write a Python script to calculate the ticket price for a movie.
#•	No of Children, No of Adults, No of Senior Citizens below 12 years pay ₹100.
#•	Children below 12 years pay ₹100.
#•	Adults (12-60 years) pay ₹200.
#•	Senior citizens (above 60 years) pay ₹150.

age = int(input("Pls Enter your Age"))
if age < 12:
    print("Hey Kid you pay only ₹100")
elif age < 60:
    print("Prime Tickets only for you for ₹200")
elif age < 120:
    print("Executive seats for discounted price of ₹150")
else:
    print("Man have u been cheating death No Need To Pay")

#people = input("Pls No of Children, No of Adults, No of Senior Citizens as Space Seperated Values")
#arr = [int(person) for person in people.split(" ")]
#print(f"The Total Bill amount is {arr[0]*100 + arr[1]*200 + arr[2]*300}")


# In[9]:


#5.	Write a Python script to calculate the electricity bill based on units consumed:
#•	Up to 100 units: ₹5/unit.
#•	101-300 units: ₹7/unit.
#•	Above 300 units: ₹10/unit.
units = int(input("Pls Enter Units Consumed"))
if units < 101:
    print(f"Your Can Avail Govt subidy of ₹5/Unit your total bill is {units*5}")
elif units < 301:
    print(f"Switch off your Lights and fans to save money your total bill is {500 + (units -100)*7}")
else:
    print(f"Your total bill is {1900 + (units-300)*10}")


# In[10]:


#6.	Write a Python script to calculate delivery charges:
#•	If the order amount is above ₹1000, delivery is free.
#•	Otherwise, the delivery charge is ₹50.
amount = int(input("Pls Enter The Amount"))
if amount > 1000:
    print("Free Free Free No Charges For U")
else:
    print(f"Pls Pay ₹50 or Buy for ₹{1000 - amount} more")


# In[11]:


#7.	Write a Python script to check if a person is eligible for a loan.
#•	A person must have a monthly income of at least ₹25,000.
#•	Their age must be between 21 and 60 years.

monthly_income = int(input("Pls Enter You Monthly Income"))
age = int(input("Pls Enter Your Age"))
if monthly_income > 25000 and age > 20 and age < 61:
    print("You are Eligible for a loan")
else:
    print("You Are Not Eligible")


# In[12]:


#8.	Write a Python script to calculate the discount based on the purchase amount:
#•	Above ₹5000: 20% discount.
#•	₹2000-₹5000: 10% discount.
#•	Below ₹2000: No discount.
amount = int(input("Pls Enter The Purchase Amount"))
if amount < 2000:
    print("You are Not Eligible For Discount")
elif amount < 5000:
    print("You are Eligible For 10% Discount of", amount//10)
else:print("You are Eligible For 20% Discount of", amount//20)



# In[13]:


#9.	Write a Python script to repeatedly ask the user for a PIN until they enter the correct one (1234)

password = 1234
val = 0
while True:
    val = int(input("Enter the Pass"))
    if val == 1234:
        print("congrats Correct pass")
        break
    else:
        print("enter the pass again")
        


# In[14]:


#10.	Write a Python script to allow a user to withdraw money from their account.
#•	Keep prompting until the withdrawal amount is less than or equal to the balance.
#•	Deduct the withdrawal amount from the balance.

balance = int(input("Enter Your Balance"))
amount = 0
while True:
    amount = int(input("Enter the Amount you want to Withdraw"))
    if amount <= balance:
        print("Amount withdrawn:", amount)
        balance -= amount
        print("Remaining Balance is :", balance)
        break
    else:
        print("enter Correct Amount")


# In[18]:


#11.	Write a Python script for a quiz game where the user has to answer correctly to move on to the next question. Stop if the answer is wrong.
questions = ["Some Question 1", "Some Question 2", "Some Question 3", "Some Question 4"]
answers = ["Answer 1", "Answer 2", "Answer 3", "Answer 4"]
#index = int(input("Enter Your Lucky Number"))/4
#print("Your Lucky Question is ")
i = 0
while i < len(questions)-1:
    print(questions[i]);
    inp = input("Enter the Answer")
    if inp == answers[i]:
        i+=1
        print("Congrats Now Next Question")
    else:
        print("Oh Noooo Wrong Answer!!!!!! Bye")
        break
else:
    print("\n\nUh Ohh Sorry no More Questions for You!!!!!!!!!")
    


# In[21]:


# 12.	Write a Python script to allow the user to log in with a maximum of 3 attempts.

passWord = 1234
i = 0
while i < 3:
    if passWord != int(input("Enter the Pass")):
        print("Wrong Password\n")
        i+=1
    else:
        print("Login Sucessfull")
        break
        
    if i == 3:
        print("No More Attempts for You")


# In[22]:


#13.	Write a Python script to let the user log their steps for the day. Stop logging when they reach or exceed 10,000 steps.
print("Enter the No of Steps yo Have Walked \n")
goal = 10000
steps = 0
while steps <= goal:
    walked = int(input("\nHow much did you walk today"))
    steps += walked
    if steps < goal:
        print(f"Walk More {goal-steps} more steps to go")
    else:
        print(f"Congrats on Completing Your 10K Steps You walked a total of {steps} steps")
    
    


# In[23]:


# 14.	Write a Python script to print a receipt with item names and their prices.
item_list = {
    "Mango" : 25,
    "Banana" : 65,
    "Pink Salt": 40,
    "Car" : 3000
}
print("Receipt:-")
sum = 0
for item in item_list.items():
    sum += item[1]
    print(item[0] + " : " + str(item[1]))
print(sum)


# In[26]:


#15.	Write a Python script to display a cafeteria menu and the total cost of the items the user has ordered.
menu_items = {
    "Filter Coffee" : 25,
    "Cappuchino" : 65,
    "Cafe Latte": 40,
    "Choco Mocha" : 30
}
#loop = int(input("Enter the No. of Items you want to Purchase: "))
#items = []
#while loop > 0:
    #item = [menu_items[val.title()] for val in input().strip()]
    #val = input().strip()
    #if val == "-1":
        # print(f"Your Total is {sum(items)}")
     #   break
    #elif val in menu_items.keys():
     #   items.append(next((val for val in menu_items.items() if val in menu_items.items()) , None))
      #  loop-=1
    #else:
     #   print("Enter items only from the menu or -1 to Quit")
#print(items)

order = input("Enter your order with , seperated values and for multiple Quantities write * and quantity").strip().split(',')
order2 = order[:]
# Long Way
looper = 0
total = 0
index = 0
bill = []
while looper < len(order):
    word = order[looper].title()
    if "*" in order[looper]:
        item = order[looper].split("*")
        order[looper] = item[0]
        word = order[looper].title()
        quantity = item[1]
    if word.strip() in menu_items.keys():
        bill.append([word, (menu_items[word.strip()] * int(quantity)) if quantity else menu_items[word.strip()] ])
    else:
        print(f"The Item {order[looper]}  is not in the menu")

    if len(bill) > 0:
        # print("This is bullllllllllllllllll",bill)
        total = bill[index][1] + total
    index+=1
    looper +=1
    quantity = 0
print("you have ordered:\nItem               Price")
for it in bill:
    lenofstr = len(it[0].strip())
    print(f"{it[0].strip()}{"".join([' ']*(17-lenofstr))}: {it[1]}")
print("Total Long Way   :", total)
# print(bill)



# Short way
# bill_dict = {item.strip().title(): int(price) for ord in order for item, price in [ord.split("*")]}
# bill_item.strip().title(): int(bill_quantity) * menu_items[bill_item.strip().title()]
bill_dict = {
    bill_item.strip().title(): int(bill_quantity) * menu_items[bill_item.strip().title()]
    for ord in order2
    for bill_item, bill_quantity in [ord.split("*") if "*" in ord else [ord, "1"]]
}
print("\n\nyour total from short  way is")
# print(bill_dict)
total = 0
for it in bill_dict.items():
    lenofstr = len(it[0])
    print(f"{it[0]}{"".join([' ']*(17-lenofstr))}: {it[1]}")
    total += it[1]
print("Total Long Way   :", total)
# Cappuchino*195,Cafe Latte*200
# Duplicate entry not handles in long way


# In[ ]:


a = int(" 34")
print(a)


# In[ ]:


print(input("Enter a value").strip().split("*"))


# In[27]:


menu_items = {
    "Filter Coffee" : 25,
    "Cappuchino" : 65,
    "Cafe Latte": 40,
    "Choco Mocha" : 30
}
order = input("Enter vals").strip().split(',')
bill_dict = {item.strip().title() : int(price) * menu_items[item.strip().title()] for ord in order for item, price in [ord.split("*") if "*" in ord else [ord, "1"]]}
print(bill_dict)


# In[30]:


# 16.	Write a program that keeps asking the user to deposit money until they reach at least ₹10,000 in total.
total = 0
while total < 10000:
    total += int(input(f"Pls Deposit more Money still {10000 - total} required"))
else:
    print(f"\n\nDeposit Complete Your account balance is {total}")


# In[32]:


# 17.	Allow a user 3 attempts to enter the correct password. Lock them out after 3 failed tries.
secret = 1234
count = 0
while count < 3:
    pas = int(input("Enter your Password"))
    count+=1
    if pas != secret:
        print("Try Again")
    else:
        print("Welcome User")
        break
else:
    print("U cant Login for Today")
    

    


# In[40]:


get_ipython().system(' pip install nbconvert --user')


# In[42]:


get_ipython().system(' jupyter nbconvert --to pdf revisionClassTwo.ipynb --allow-chromium-download')

