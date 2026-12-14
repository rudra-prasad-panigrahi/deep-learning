# Multiple Variable Gradient Calculation
# Consider:
# f(w,b)=3w^2+2b^2+wb
# Given:
# w=2, b=3
# Find:
# 1. Function value.
# 2. Gradient with respect to w.
# 3. Gradient with respect to b.

import tensorflow as tf
w = tf.Variable(2.0)
b = tf.Variable(3.0)
with tf.GradientTape() as tape:
    f=3*w**2+2*b**2+w*b
gradients=tape.gradient(f,[w,b])
print("function:",f.numpy())
print("Gradient w:", gradients[0].numpy())
print("Gradient b:", gradients[1].numpy())