# Operation description
# push(x)        -> Inserts an element at the top
# pop()          -> Removes and returns the top element
# peek() / top() -> Returns the top element without removing it
# is_empty()     -> Checks if the stack is empty
# size()         -> Number of elements


stack = []

# push
stack.append(10)
stack.append(20)
stack.append(30)

# pop
top = stack.pop()      # 30

# peek
peek = stack[-1]       # 20

# is empty
is_empty = len(stack) == 0

