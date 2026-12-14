# Question 2. Tensor Arithmetic Challenge
# Given:
# a = tf.constant([2, 4, 6, 8])
# b = tf.constant([1, 2, 3, 4])
# Calculate:
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Square of every element in a
import tensorflow as tf
a = tf.constant([2, 4, 6, 8])
b = tf.constant([1, 2, 3, 4])
print("a+b=",tf.add(a,b).numpy())
print("a-b=",tf.subtract(a,b).numpy())
print("axb=",tf.multiply(a,b))
print("a/b",tf.divide(a,b))
print("square:",tf.square(a).numpy())
