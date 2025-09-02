def reduce_string(s):
    stack =[]
    

    for char in s:


        if stack:
            top = stack[-1]
            if top.lower() == char.lower():
                stack.pop()
            else:
                stack.append(char)
        else:

            stack.append(char)    
    
    
    
    
    return "".join(stack)                  
# print(reduce_string("abBA"))   
print(reduce_string("CabbAac"))     
print(reduce_string("Hello World!"))
# print(reduce_string("aaBA"))
# print(reduce_string("a"))
print(reduce_string("1322"))

