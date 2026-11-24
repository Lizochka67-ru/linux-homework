import numpy as np
data=[
        [[10, 12], [11, 13], [14, 15], [12, 14]],
        [[20, 22], [21, 23], [19, 20], [24, 25]],
        [[30, 32], [31, 33], [29, 30], [34, 35]]
        ]
arr=np.array(data)
print("Task1")
print(arr)
print("Task2")
print(arr.shape)
print(arr.ndim)
print(arr.size)
print(arr.dtype)
print("Task3")
print(arr[1])
print("Task4")
print(arr[2, :2])
print("Task5")
print(arr[0,2,1])
print("Task6")
arr2=arr.reshape(3,8)
print(arr2)

