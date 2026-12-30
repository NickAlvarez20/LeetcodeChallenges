class Solution:
    def hasSameDigits(self, s: str) -> bool:
        curr_result = ""
        split_str = list(s)
        
        while len(split_str) > 2:
            curr_num = list()
            for i in range(len(split_str)-1):
                curr_num.append((int(split_str[i])+int(split_str[i+1]))%10)
            
            split_str = curr_num

        return split_str[0] == split_str[1]
            
            

        