import numpy as np
a = np.array([1, 2, 3, 4])
print(a)

import numpy as np

a = np.array([1,2,3,4,5,6,7,8,9])
print(a)
print(type(a))

## 2D and 3D
import numpy as np
b = np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])
print(b)
print(type(b))

import numpy as np
c = np.array([[[1,2,3,4],[5,6,7,8],[9,10,11,12]]])
print(c)
print(type(c))


import numpy as np
a = np.arange(1,11)
print(a)


import numpy as np
c = np.ones((3,4))
print(c)

import numpy as np
b = np.zeros((4,7))
print(b)


import numpy as np
d = np.random.random((3,4))
print(d)

import numpy as np
e = np.linspace(-10,10,10)
print(e)

import numpy as np
x = np.identity(4)
print(x)

import numpy as np
x = np.arange(16).reshape(2,2,2,2)
print(x)

## Array Attributes

import numpy as np

a1 = np.arange(10)
a2 = np.arange(12,dtype=float).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a1)
print(a2)
print(a3)
print(a3.shape)
print(a3.size)
print(a2.shape)
print(a2.size)
print(a1.shape)
print(a1.size)
print(a1.itemsize)
print(a1.dtype)
print(a2.dtype)
print(a3.dtype)
print(a1.ndim)
print(a2.ndim)
print(a3.ndim)

# changing datatype

print(a3.astype(np.int32))

# Array Operations

import numpy as np
a1 = np.arange(12).reshape(3,4)
a2 = np.arange(12,24).reshape(3,4)

#scale operator
print(a1*2)
print(a2+10)
print(a1/2)
print(a2-5)


#Relational operation

print(a1>5)
print(a2<=10)

#vector operator

print(a1+a2)
print(a2**a1)
print(a1**a2)

import numpy as np

a1 = np.random.random((3,4))
a1 = np.round(a1*100)
print(a1)
print(np.min(a1))
print(np.sum(a1))
print(np.prod(a1))
print(np.max(a1,axis=1))
print(np.prod(a1,axis=0))
print(np.mean(a1))
print(np.median(a1))


