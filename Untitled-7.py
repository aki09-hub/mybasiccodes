'''A sequence of numbers is called an arithmetic progression if the difference between any two consecutive elements is the same.

Given an array of numbers arr, return true if the array can be rearranged to form an arithmetic progression. Otherwise, return false.'''

 # my_array:list=list[int,map(input("Enter the number with space: ").split())]
# numbers = []

# for i in range(3):
#     value = int(input(f"Enter number {i + 1}: "))
#     numbers.append(value)

# print(numbers)

# numbers = []

# while True:
#     value = input("Enter a number (or 'done' to finish): ")

#     if value.lower() == "done":
#         break

#     numbers.append(int(value))

# print(numbers)

class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        new_arr = sorted(arr)
        difference = new_arr[1] - new_arr[0]

        for i in range(2, len(new_arr)):
            if new_arr[i] - new_arr[i - 1] != difference:
                return False

        return True
