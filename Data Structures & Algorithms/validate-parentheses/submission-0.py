class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        sets = {")" : "(", "]" : "[", "}" : "{"}
        for char in s:
            if char in sets:
                if stack and stack[-1] == sets[char]:
                    stack.pop()
                else:
                    print("1")
                    return False
            else:
                stack.append(char)
        if len(stack) == 0:
            print("2")
            return True
        else:
            print("3")
            return False
            

        