def maxSubarrayLength(nums, k: int) -> int:
        new = []
        for element in nums:
            if element not in new:
                new.append(element)
            else:
                if new.count(element) < k:
                    new.append(element)
                else:
                    continue
        return len(new)

nums = [1,2,3,1,2,3,1,2]
print(maxSubarrayLength(nums,2))