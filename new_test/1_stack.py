# 作者:octopus
# 2025年11月03日19时31分20秒
# 315699056@qq.com
class Stack:
    def __init__(self):
        self.stack = []

    def push(self,item):
        self.stack.append(item)

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1]

    def isempty(self):
        return len(self.stack) == 0

if __name__ == '__main__':
    stack=Stack()
    print(stack.isempty())
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(stack.top())
    print(stack.stack)
    stack.pop()
    stack.pop()
    print(stack.stack)


