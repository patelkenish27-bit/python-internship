number=int(input("Enter a number: "))
st1=0
st2=1
for i in range(0, number):
    print(st1)
    nth=st1+st2
    st1=st2
    st2=nth
print("Fibonacci series upto" ,number, "terms:")