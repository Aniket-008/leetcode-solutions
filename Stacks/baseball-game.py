class Solution:
    def calPoints(self, operations):
        # Store only valid scores so cancellation removes the latest score.
        scores = []
        for op in operations:
            if op == "C":
                scores.pop()
            elif op == "D":
                scores.append(2*scores[-1])
            elif op == "+":
                scores.append(scores[-1]+scores[-2])
            else:
                scores.append(int(op))
        return sum(scores)

if __name__ == "__main__":
    assert Solution().calPoints(["5","2","C","D","+"]) == 30
    assert Solution().calPoints(["1","C"]) == 0

