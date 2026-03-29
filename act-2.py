a=[0,1,0,2,0,3,0,1]
n=len(a)
water=0
for i in range(n):
    leftmax=max(a[:i+1])
    rightmax=max(a[i:])
    water=water+min(leftmax,rightmax)-a[i]
print(f"total water trapped is {water}")