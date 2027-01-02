'''In this challenge, you have to count the number of positive integers and sum the negative integers in a given array.
    If the input array is empty or null, return an empty array.'''
# TAKE INPUT FROM USER
#METHOD 1
my_list=list(map(int, input("enter the num: ").split()))

# METHOD 2
'''or
num_input=input("Enter number: ")
my_list=[]
for num in num_input:
    my_list.append(num)'''

#HERE I CREATE FUNCTION TO COUNT POSITIVE AND SUM NEGATIVE 
def count_positives_sum_negatives(arr):
    sum1=0
    sum2=0
    my_list=[]
    
    for num1 in arr:
        if num1>0:
           sum1+=1
    my_list.append(sum1)
    for num1 in arr:
        if num1<0:
            sum2=sum2+num1
    my_list.append(sum2)
    return my_list 
print(count_positives_sum_negatives(my_list))


