#tf.constant:A constant is a tensor whose value cannot be modified after creation.
import tensorflow as tf

x = tf.constant(10)

print(x)
print(x.numpy())

#tf.variable:A variable is a tensor whose value can be updated during execution.
weight=tf.Variable(10.0)
print("before:",weight.numpy())
weight.assign(20.00)
print("After:",weight.numpy())