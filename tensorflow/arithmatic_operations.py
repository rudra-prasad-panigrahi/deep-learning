import tensorflow as tf
a=tf.constant([10,11,12])
b=tf.constant([1,2,3])
#adition
result=tf.add(a,b)
print(result.numpy())
print((a+b).numpy())
#substraction
result = tf.subtract(a, b)

print(result.numpy())
#Multiplication (element-wise)
result = tf.multiply(a, b)

print(result.numpy())
#Division
result = tf.divide(a, b)

print(result.numpy())





#complete one
import tensorflow as tf

a = tf.constant([10, 20, 30], dtype=tf.float32)
b = tf.constant([2, 4, 5], dtype=tf.float32)

print("Addition:", tf.add(a, b).numpy())
print("Subtraction:", tf.subtract(a, b).numpy())
print("Multiplication:", tf.multiply(a, b).numpy())
print("Division:", tf.divide(a, b).numpy())