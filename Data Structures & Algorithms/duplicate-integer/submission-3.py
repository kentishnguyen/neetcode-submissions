class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        we can do like following, but this would introduce a default_num and a key-value pair
        and the value in the pair doesnt really represent anything meaningful => we should use set()
        => set() is an unordered list {s,d,f} containing UNIQUE values (doesnt allow duplicates) --> cannot access element by indexing
        hash_map = {}
        default_num = 1;
        for num in nums:
            if num not in hash_map:
                hash_map[num] = default_num;
            else: 
                return True;

        return False;
        """

        hash_set = set();
        for num in nums:
            if num in hash_set:
                return True;
            hash_set.add(num);

        return False;
