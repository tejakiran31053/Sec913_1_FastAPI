# user_input =input("Enter Registered number: ")
# print(user_input)
# print("Type of input:",type(user_input))


# if user_input.isdigit():

#     print("You entered a number")

# else:
#    print("You entered a string")

#    print("Enter the Characters :")
#    ind=0
#    for char in user_input:
#      ind=ind+1
#      print(ind,") ",char)
 
#      for i in range (5):
#         print(i )

#         print("========================")
# for i in range(1,10,1):
#          prod=5*i
#          print("5  X ",i," =", prod)

# count =0
# for i in range(3):
#     for j in range(3):
#         for k in range(3):
#             print(i," : ", j," : ",k)
#             count=count+1
#         print("*********************")
        
#         print(count)

# for i in range(5):
#    print(i)

#    if i ==2:
#      continue
#    print(i)

# x=3

# if x>5:
#     print("Greater")
# else:
#     print("Smaller")    

      
# marks=80

# if marks>=90:
#     print("A grade")
# elif marks>=60:
#     print("B grade")    
# else:
#     print("Fail")  


# v1=131
# v2=324.4
# v3="Abhiram"
# v4="true"
# v5=True
# v6=[]

# print(type(v1))
# print(type(v2))
# print(type(v3))
# print(type(v4))
# print(type(v5))
# print(type(v6))


products=[

    {"name":"Laptop", "price":7000},
    {"name":"mobile", "price":6000},
    {"name":"mac", "price":6800},
    {"name":"cycle", "price":3000},
    {"name":"cycle", "price":5000}
]

min_price=int(input("Enter min price:"))
max_price=int(input("Enter max price:"))

filtered=[p for p in products if min_price<= p["price"]<=max_price]

sorted_products=sorted(filtered,key=lambda x:x["price"])

for p in sorted_products:
    print(p["name"],"-",p["price"])

