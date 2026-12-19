class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        len_s = len(s)
        len_words = 0

        for i in words:
            len_words += len(i)

        if len_s > len_words:
            return False

        covered = 0

        for i in words:
            len_cur = len(i)
            if (covered + len_cur) > len_s+1:
                return False
            else:
                if s[covered:covered+len_cur] != i:    
                    return False
                else:
                    covered += len_cur 
                    if covered == len_s:
                        break
        
        return True
