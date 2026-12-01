import pandas as pd
import numpy as np

# "series is a 1D data structure."
# "data structure is a way of organizing data for efficient use of data."
data = pd.Series(np.array([1,2,3,4]),np.arrange(1,6),name="numbers",dtype="int32")

print(data)
print(type(data))
print("/n")

data_1 = pd.Series(np.arrange(1,5),name="alphabets")
# index method gives info about indexes and can modify index also.
print(data_1)

# this approach is not reffered bcs it makes changes on copy.
data_1['a'] = "vs"
print("data_1")



