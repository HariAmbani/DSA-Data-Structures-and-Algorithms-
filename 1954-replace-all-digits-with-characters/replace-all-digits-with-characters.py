class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        s = list(s)

        for i in range(1, len(s), 2):
            prev = ord(s[i-1])
            print(prev+int(s[i]))
            s[i] = chr(prev+int(s[i]))
        
        print(s)
        return ''.join(s)

        