import numpy as np
milk=np.array([
    [20, 22, 21],
    [25, 24, 26],
    [18, 19, 20],
    [30, 28, 29]
    ])
correction=np.array([1, 2, -1, 0])
print("Task1")
print("milk.shape =", milk.shape)
print("correction.shape =", correction.shape)
print("Task2")
corrreshape=correction.reshape(4, 1)
milkcorr=milk+corrreshape
print(milkcorr)
print("Task3")
meancow=milkcorr.mean(axis=1)
print(meancow)
print("Task4")
meanday=milkcorr.mean(axis=0)
print(meanday)
print("Task5")
sumcow=milkcorr.sum(axis=1)
print(sumcow)
print("Task6")
best=np.argmax(sumcow)
print(best+1)

