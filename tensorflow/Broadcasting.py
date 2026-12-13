#Broadcasting allows TensorFlow to perform operations between tensors of different shapes when their dimensions are compatible.
import tensorflow as tf
a = tf.constant([10, 20, 30])
b = tf.constant(5)
result = a + b
print(result.numpy())
#TensorFlow effectively applies the scalar value 5 to every element.
A = tf.constant([
    [1, 2, 3],
    [4, 5, 6]
])
B = tf.constant([10, 20, 30])
result = A + B
print(result.numpy())