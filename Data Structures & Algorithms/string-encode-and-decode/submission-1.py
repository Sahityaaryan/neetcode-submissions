class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for word in strs:

            if len(word) == 0:
                encoded = encoded + '$'
            else:
                for letter in word:
                    asci = str(int(ord(letter)))
                    if len(asci) < 3:
                        encoded = encoded + '0'
                    encoded = encoded + asci + '|'
                encoded = encoded.rstrip(encoded[-1]) # removing the final '|'
                
            encoded = encoded + '-'
    
        
        return encoded[:-1] if len(encoded) > 0 else encoded # removing the final '-'


    def decode(self, s: str) -> List[str]:
        decoded = []

        if len(s) == 0:
            return []

        for word in s.split('-'):
            # print(word)
            decoded_word = ''
            if word != '$':
                for letter in word.split('|'):
                    # print(f'letter.  {letter}')
                    decoded_word = decoded_word + chr(int(letter))
            decoded.append(decoded_word)

        return decoded
                

        
