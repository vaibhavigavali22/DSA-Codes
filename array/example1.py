arr=[10,20,30,40]
position=2
value=99
arr=arr+[0]
i=4
while i>position:
    arr[i]=arr[i-1]
    i=i-1
arr[position]=value
print(arr)