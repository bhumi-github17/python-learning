import matplotlib.pyplot as plt

# create histogram
data = [1,2,2,3,3,3,4,4,4,4,5,5,5,5,5]
plt.hist(data, bins=5,color='orange',edgecolor='black')

#create scatter plot
x = [1,2,3,4,5]
y =[1,4,9,26,25]
plt.scatter(x,y, color='blue', marker='*')


#Pipe chart
label = ['a','b','c','d']
size = [30,40,50,10]
color = ['gold','gray','blue']
explode =(0.2,0,0,0)

plt.pie(size,explode=explode,labels=label,colors=color,autopct="%1.1f%%",shadow=True)
plt.show()
