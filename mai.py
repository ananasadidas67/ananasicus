import numpy as np
arr = np.loadtxt('temps_10days.txt',comments = '#')
print(arr.shape)
print(arr.mean(),arr.min(),arr.mean())
hot = (arr > 25).sum
cold = (arr < 18).sum
print(hot,cold)
days = arr.reshape(10,24)
di = days.argmax(axis = 1)
d = days.max(axis=1)
for i in range(10):
    print(f'{i+1}{di[i]}{d[i]}')
mean_t = arr.mean()
std_t = arr.std()
mask = np.abs(arr - mean_t) > 3*std_t
print(mask.sum())
print(arr[mask])
