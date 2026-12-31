data = [8,1,4,3,5,2,7,9,6,4,0,1,2]

for j in range(len(data)):
    for i in range(len(data)-1):
        if data[i] > data[i+1]:
            data[i],data[i+1] = data[i+1],data[i]

print(data)