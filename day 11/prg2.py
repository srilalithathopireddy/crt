stack=[5,6,7,4,3]
l=len(stack)
T=7
for i in stack:
    if stack.pop()==T:
        print('found')
        break