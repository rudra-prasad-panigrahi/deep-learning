import tensorflow as tf
x=tf.Variable(3.0)
with tf.GradientTape() as tape:
    y=x**2
gradient=tape.gradient(y,x)
print("value of x:",x.numpy())
print("value of y:",y.numpy())
print("Gradient:",gradient.numpy())

# The main purpose of tf.GradientTape is to automatically calculate derivatives (gradients) for neural network training so the model knows which direction and by how much to update its weights and biases to reduce prediction error

#f(w,b)=w**2+3b**2
import tensorflow as tf
weight=tf.Variable(2.0)
bais=tf.Variable(3.0)
with tf.GradientTape() as tape:
    f=weight**2+3*bais**2
gradients=tape.gradient(f,[weight,bais])
print("Function value:", f.numpy())
print("Weight gradient:", gradients[0].numpy())
print("Bias gradient:", gradients[1].numpy())