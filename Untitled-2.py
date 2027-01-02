# n=int(input("Enter a number: "))
# if(n%2==1):
#     print("Weird")
# elif(n%2==0) and 1<n<6:
#     print("Not Weird")
# elif(n%2==0)and 5<n<21:
#     print("Weird")
# elif(n%2==0)and n>20:
#     print("Not Weird")
# else:
#     pass
    
arr=[map(int,input("Enter seperated by space: " ).split())]
def count_positives_sum_negatives(arr):
    my_list=[]
    index=0
    sum=0
    for num in arr:
        while num>0:
            index=index+1
        my_list.append(index)
        while num<0:
              sum=sum+num
        my_list.append(sum)
    return my_list  
print(count_positives_sum_negatives(arr))       