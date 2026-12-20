class Solution:

    '''

    My Implementation is correct but unnecessary complexity is added to make the encoded message harder to read and understand



    '''

    # def encode(self, strs: List[str]) -> str:
    #     encoded = ""

    #     for word in strs:

    #         if len(word) == 0:
    #             encoded = encoded + '$' # including special symbols for empty string within the message
    #         else:
    #             for letter in word:
    #                 asci = str(int(ord(letter)))
    #                 if len(asci) < 3:
    #                     encoded = encoded + '0'
    #                 encoded = encoded + asci + '|'
    #             encoded = encoded.rstrip(encoded[-1]) # removing the final '|'
                
    #         encoded = encoded + '-'
    
        
    #     return encoded[:-1] if len(encoded) > 0 else encoded # removing the final '-' if the string is not empty


    # def decode(self, s: str) -> List[str]:
    #     decoded = []

    #     if len(s) == 0: # nothing to decode
    #         return []

    #     for word in s.split('-'):
    #         decoded_word = ''
    #         if word != '$':
    #             for letter in word.split('|'):
    #                 decoded_word = decoded_word + chr(int(letter))
    #         decoded.append(decoded_word)

    #     return decoded
                



    '''

    author's implementation


    '''


    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for word in strs:
            encoded += str(len(word)) + '#' + word

        return encoded


    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            j = i

            # Find the delimiter after the length
            while s[j] != '#':
                j += 1

            length = int(s[i:j])

            # Extract exactly 'length' characters
            word = s[j + 1 : j + 1 + length]

            decoded.append(word)

            # Move to the beginning of the next encoded string
            i = j + 1 + length

        return decoded

            
