class Solution:

    def encode(self, inputList: List[str]) -> str:
        encodedStr = ""

        for i in range(len(inputList)):
            encodedStr += inputList[i] + "#"

        encodedStr += "*"

        return encodedStr

    def decode(self, encodedStr: str) -> List[str]:
        decodedList = []

        pos = 0
        while encodedStr[pos] != "*":
            currentStr = ""

            while encodedStr[pos] != "#":
                currentStr += encodedStr[pos]
                pos += 1

            # Hashtag reached, increment pos and add completed string.
            pos += 1
            decodedList.append(currentStr)

        return decodedList
