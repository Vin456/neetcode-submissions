class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for word in strs:
            result = result+str(len(word))+"#"+word
        return result
    
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.find('#',i)

            length = int(s[i:j])

            start = j+1
            end = start+length
            word = s[start:end]
            result.append(word)

            i = end
        return result

