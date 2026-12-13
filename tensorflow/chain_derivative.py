import tensorflow as tf
x = tf.Variable(2.0)
with tf.GradientTape() as tape:
    u=3*x+2
    y=u**2
gradient=tape.gradient(y,x)
print("Output:", y.numpy())
print("Gradient:", gradient.numpy())