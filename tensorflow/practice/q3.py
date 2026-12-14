# You are given the following tensor:
# x = tf.constant([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# Tasks:
# 1. Find its shape.
# 2. Find its number of dimensions.
# 3. Calculate the sum of all elements.
# 4. Extract the second row.
# 5. Extract the third column.
import tensorflow as tf
x=tf.constant([
    [10,20,30],
    [40,50,60],
    [70,80,90]

])
print("shape :",x.shape)
print("the dimension is:",x.ndim)
print("the sum of the elements:",tf.reduce_sum(x).numpy())
print("the second row is:",x[1].numpy())
print("the third column is:",x[:2].numpy())
