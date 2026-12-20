#multidimensional arrays

import numpy as np

#array = np.array('A') = 0dim
# array = np.array(['A', 'B', 'C']) = 1dim

# array = np.array([['A', 'B', 'C'], 
#                   ['D', 'E', 'F'], 
#                   ['G', 'H', 'I']]) = 2dim

array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                  [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                  [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', '_']]
                  ]) #= 3dim


print(array.ndim)
print(array.shape) #=>(depth,rows.cols)

print(array[0][0][0]) #chain indexing
print(array[0, 0, 0]) #multichain indexing

word = array[0, 0, 0] + array[2, 0, 0] + array[2, 0, 0]

print(word)


