import numpy as np
expression=[2.5, 7.1, 0.8, 5.4, 9.2, 3.0, 6.5, 4.1]
print("Task1")
arr64=np.array(expression, dtype=np.float64)
print(arr64, arr64.dtype)
print("Task2")
arr32=arr64.astype(np.float32)
print("arr64:", arr64.nbytes)
print("arr32:", arr32.nbytes)
print("Task3")
double=arr64*2
print(double)
print("Task4")
mean_all=arr64.mean()
arr1=arr64-mean_all
print(arr1)
print("Task5")
print("min=", arr64.min())
print("max=", arr64.max())
print("mean=", arr64.mean())
print("Task3,4 + for")
doubledlist=[]
for x in expression:
    doubledlist.append(x*2)
print(doubledlist)
m=sum(expression)/len(expression)
centeredlist=[]
for x in expression:
    centeredlist.append(x-m)
print(centeredlist)

