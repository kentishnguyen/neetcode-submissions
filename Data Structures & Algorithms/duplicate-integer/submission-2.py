class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_map = {}
        default_num = 1;
        for num in nums:
            if num not in hash_map:
                hash_map[num] = default_num;
            else: 
                return True;

        return False;
        