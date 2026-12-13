# Create a neuron with input=4, weight=3 and bias=2. Calculate its output.
import tensorflow as tf
x=tf.constant(4.0)
weight=tf.Variable(3.0)
bias=tf.Variable(2.0)
result=weight*x+bias
print(result.numpy())