import tensorflow as tf
# print(tf.__version__)

#create a sscalar
scalar=tf.constant(10)
print(scalar)
print(scalar.numpy())

#create a vector
vector=tf.constant([10,58,96])
print(vector)
print(vector.numpy())

#create a matrix
matrix=tf.constant([
    [1,2],
    [8,9]
])
print(matrix)
print(matrix.numpy())

#create a 3d matrix
tensor=tf.constant([
    [[1,2],[2,3]],
    [[3,4],[4,5]]
])
print(tensor)
print(tensor.numpy())
