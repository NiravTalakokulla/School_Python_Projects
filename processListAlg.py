# #Which val occurs the most
ran_list =  [-99,1,2,3,4,5,6,6,6,6,7,8,9,10,12345,5,12345,12345,12345,12345]
most_common = ran_list[0]
count = 1

for i in range(1,len(ran_list)):
    if ran_list[i] == most_common:
        count+=1
    elif count == 1:
        most_common = ran_list[i]
    else:
        count-=1

print(most_common)

#sum of numbers greater than last number in the list

ran_list_2 = [10,9,8,7,6,5,4,3,2,1]
first = ran_list_2[0]
total = 0

for i in range(1,len(ran_list_2)):
    if ran_list_2[i] > first:
        sum+=ran_list_2[i]

if total > 0:
    print(sum)
if total == 0:
    print('-1')