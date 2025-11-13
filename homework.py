def mt(n):
    a=1
    for i in n:
        a*=i
    return a
t=(1,2,3,4,5)
a=mt(t)
print("the tuple is:",t)
print("the product is:",a)