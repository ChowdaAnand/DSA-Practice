class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        s = set()
        j = 0

        for i in range(len(nums)):
            if i - j > k:
                s.remove(nums[j])
                j += 1

            if nums[i] in s:
                return True

            s.add(nums[i])

        return False