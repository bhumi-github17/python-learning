import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y =[1,4,9,26,25]

plt.plot(x,y)
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title("Basic Line Chart")

plt.plot(x,y, color='red', linestyle = ':', marker ='o', linewidth=3, markersize = 9)
plt.grid(True)

# Multiple plots
x = [1,2,3,4,5]
y1 =[1,4,9,26,25]
y2 =[1,2,5,4,3]

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.plot(x,y1, color='green')
plt.title("Plot 1")

plt.subplot(1,2,2)
plt.plot(y1,y2, color='purple')
plt.title("Plot 2")

# Bar Plot
catg = ['a','b','c','d']
values = [1,2,3,4]
plt.bar(catg,values,color='blue')
plt.show()