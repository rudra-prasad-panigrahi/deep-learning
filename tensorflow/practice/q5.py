#perform the matrix multiplication
import tensorflow as tf
a=tf.constant([
    [2, 3],
    [4, 5]
])
b=tf.constant([
    [1, 2],
    [3, 4]
])
result=tf.matmul(a,b)
print("result of multipllilcation:",result.numpy())