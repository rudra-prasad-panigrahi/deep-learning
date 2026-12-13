import tensorflow as tf
a=tf.constant([
    [1,2],
    [2,3]
])
b=tf.constant([
    [3,2],
    [2,9]
])
result=tf.matmul(a,b)#tf.matmul() (or @) performs linear algebra matrix multiplication (dot products of rows and columns).
print(result.numpy())