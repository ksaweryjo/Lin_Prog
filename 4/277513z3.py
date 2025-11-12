import numpy as np

ik = 16 # ilosc kuponow
isk = 9 # ilosc skreslen
il = 36 # ilsoc liczb

arr1 = [4, 7, 12, 15, 18, 20, 23, 25, 28, 31, 33, 35, 37, 40, 42, 45, 47, 50, 52, 54, 57, 60, 62, 65, 67, 70, 72, 74, 76, 78, 79, 80, 6, 22, 11, 30]
arr2 = [2,
4,
6,
8,
20,
32,
35,
37,
40,
43,
54,
61,
62,
64,
65,
67,
69,
71,
72 ]
arr3 = []
arr5 = []
arr4 = []
arr7 = []
R = np.array([[1, 4, 7, 11, 17, 18, 24, 31, 32],
     [1, 2, 7, 14, 17, 18, 28, 31, 36],
     [1, 3, 7, 13, 17, 18, 24, 30, 31],
     [1, 3, 4, 11, 17, 21, 27, 30, 32],
     [2, 8, 18, 14, 19, 23, 28, 34, 36],
     [2, 12, 16, 19, 20, 23, 28, 29, 34],
     [2, 5, 10, 16, 20, 26, 28, 33, 34],
     [3, 5, 9, 15, 22, 25, 27, 33, 35],
     [3, 6, 13, 15, 21, 22, 27, 30, 35],
     [4, 6, 11, 15, 21, 22, 27, 32, 35],
     [4, 8, 11, 18, 19, 23, 24, 32, 34],
     [5, 9, 12, 16, 20, 25, 26, 29, 33],
     [5, 8, 9, 10, 14, 25, 26, 33, 36],
     [6, 7, 13, 15, 18, 22, 24, 31, 35],
     [6, 12, 13, 16, 20, 21, 26, 29, 30],
     [8, 9, 12, 14, 19, 23, 25, 29, 36]])

for i in range(il):
    for j in range(19):
        if arr1[i] == arr2[j]:
            arr3.append(i + 1)
#print(arr3)

for i in range(ik):
    for j in range(isk):
        for x in arr3:
            if x == R[i][j]:
                arr5.append(x)
        if len(arr5) < j + 1:
            arr5.append(0)
    #rint(arr5)
    arr6 = arr5.copy()
    arr4.append(arr6)
    arr5.clear()

arr4 = np.array(arr4)
#print(arr4)

x = 0
for i in range(ik):
    for j in range(isk):
        if arr4[i][j] != 0:
            x += 1
    arr7.append(x)
    x = 0
print(arr7)

z = 0
for y in arr7:
    if y == 4:
        z += 3
    elif y == 5:
        z += 12
    elif y == 6:
        z += 63
    elif y == 7:
        z += 450
    elif y == 8:
        z += 3000
    elif y == 9:
        z += 105000

print("Profit: ", z - 40)


