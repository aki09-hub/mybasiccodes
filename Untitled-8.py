class Solution(object):
    def getConcatenation(self, nums):
        my_array=[]
        for num in nums :
            my_array.append(num)
        for num in nums:
            my_array.append(num)
        return my_array

nums: list[int]=list(map(int,input('Enter number with spaces: ').split()))
s1=Solution()
