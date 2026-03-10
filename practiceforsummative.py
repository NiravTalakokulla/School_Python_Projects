#1 and 2 linear search
# numbers = [1,2,3,4,5,6]
# seen = []
# poop = 0
# for num in numbers:
#     if num in seen:
#         poop+=1
#     else:
#         seen.append(num)
# print(f"There are {poop} amount of repetetions")

#3
# numbers = [1,2,3,4,5,6]
# find = 6 
# start_index = 0
# end_index = len(numbers) - 1
# midpoint = start_index+end_index//2
# poop = True
# while poop == True:
#     if numbers[midpoint] == find:
#         print(midpoint)
#         break

#     if numbers[midpoint]>find:
#         midpoint = midpoint-1
    
#     if numbers[midpoint]<find:
#         midpoint = midpoint+1

# numbers = [1,2,3,4,5,6]
# target = 6
# start_index = 0
# end_index = len(numbers)-1
# midpoint = start_index+end_index//2

# while start_index<=end_index:
#     if numbers[midpoint] == target:
#         print(f"target found at index {midpoint}")
#         break

#     if numbers[midpoint]> target:
#         midpoint = midpoint-1

#     if numbers[midpoint]< target:
#         midpoint = midpoint+1

# this is how to read a file
# file = open('prac.txt','r')
# content = file.read()
# print(content.strip())
# file.close()

# # this is how to read the line by line
# file = open('prac.txt','r')
# for line in file:
#     print(line.strip())
# file.close

# write
# file = open('prac.txt','w')
# file.write("My name is nirav")
# file.close()

#appending a file
# file = open('prac.txt','a')
# file.write("asd") 
# file.close()


#efficient way and auto close 
# with open("prac.txt",'r') as file:
#     content = file.read()
#     print(content)

names = ['bob','nirav','pavan']

with open("prac.txt",'r') as file:
    content = file.read()
    content = content.strip()
    print(content)

    
