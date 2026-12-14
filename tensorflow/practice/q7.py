# Variable Update
# You are given:
# weight = tf.Variable(5.0)
# bias = tf.Variable(2.0)
# Perform the following:
# 1. Multiply the weight by 3.
# 2. Increase the bias by 4.
# 3. Calculate the output:

# y=wx+b


# Given (x=2).
import tensorflow as tf

weight = tf.Variable(5.0)
bias = tf.Variable(2.0)

weight.assign(weight * 3)
bias.assign_add(4.0)

x = tf.constant(2.0)

output = weight * x + bias

print("Weight:", weight.numpy())
print("Bias:", bias.numpy())
print("Output:", output.numpy())
