class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for ast in asteroids:

            while stack and ast < 0 and stack[-1] > 0:

                if stack[-1] > abs(ast):
                    break

                elif stack[-1] == abs(ast):
                    stack.pop()
                    break

                else:
                    stack.pop()
            else:
                stack.append(ast)

        return stack
