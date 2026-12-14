# Broadcasting Challenge
# Given:
# A = tf.constant([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])

# B = tf.constant([10, 20, 30])

# Calculate:

# C=A+B



import tensorflow as tf
A = tf.constant([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

B = tf.constant([10, 20, 30])
c=A+B
print(c.numpy())