def solution(p):
    if not p:
        return ""
    
    count = 0
    
    for i in range(len(p)):
        if p[i] == "(":
            count += 1
        else:
            count -= 1
        
        if count == 0:
            u = p[:i + 1]
            v = p[i + 1:]
            break
     
    if check(u):
        return u + solution(v)
    else:
        result = "("
        result += solution(v)
        result += ")"
        
        u = u[1 : -1]
     
        for c in u:
            if c == "(":
                result += ")"
            else:
                result += "("
                
        return result

def check(p):
    stack = []
    for c in p:
        if c == "(":
            stack.append(c)
        else:
            if not stack:
                return False
            stack.pop()
    return not stack
