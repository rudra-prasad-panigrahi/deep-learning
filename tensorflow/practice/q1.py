# Create two TensorFlow variables with values 15 and 25. Add them together.
import tensorflow as tf
x=tf.constant([1,2,3])
y=tf.constant([78,9,63])
print((x+y).numpy())