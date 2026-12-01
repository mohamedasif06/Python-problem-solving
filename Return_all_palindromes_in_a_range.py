class Solution:
    def printPalindromes(self, m, n):
        # code here
        res = []
        for i in range(m,n+1):
            str_num = str(i)
            rev = str_num[::-1]
            if rev == str_num:
                res.append(int(str_num))
        return res
                
