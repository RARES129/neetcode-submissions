class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def counting_sort():
            minVal, maxVal = min(nums), max(nums)
            count = defaultdict(int)

            for val in nums:
                count[val] +=1

            index=0
            for val in range(minVal,maxVal+1):
                while count[val]>0:
                    nums[index]=val
                    count[val]-=1
                    index+=1
            
        counting_sort()