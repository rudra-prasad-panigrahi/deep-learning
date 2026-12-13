import tensorflow as tf
x=tf.constant(5.0)
weight=tf.Variable(2.0)
bias=tf.Variable(3.0)
output=weight*x+bias
print("Neuron Output:",output.numpy())