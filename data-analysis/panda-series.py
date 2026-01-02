import pandas as pd
# series - 
# 1D array-like object that can hold any data type. it is similar to a column in a table

data = [1,2,3,4,5]
print(pd.Series(data))

# create series from Dictioary
dict_data = {'a': 1, 'b': 2, 'c':3}
print(pd.Series(dict_data))

# own index
data = [1,2,3]
index = ['a','b','c']
print(pd.Series(data, index = index))

# dataframe - multiple row and columns
dtframe = {
    'Name' :['rohan', 'parthav', 'saheli'],
    'Age': [22,29,9],
    'City': ['Oakville','Dallas','Fort MIll']
}
print(pd.DataFrame(dtframe))

# create DF from list of Dict
df_dict = [
    {'Name' :'rohan', 'Age': 22, 'City': 'Oakville'},
    {'Name' :'parthav', 'Age': 29, 'City': 'dallas'},
    {'Name' :'saheli', 'Age': 9, 'City': 'fort mill'},
]
print(pd.DataFrame(df_dict))

