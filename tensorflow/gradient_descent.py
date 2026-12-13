import tensorflow as tf

w = tf.Variable(0.0)

learning_rate = 0.1

for epoch in range(30):

    with tf.GradientTape() as tape:
        loss = (w - 5) ** 2

    gradient = tape.gradient(loss, w)

    w.assign_sub(learning_rate * gradient)

    print(
        f"Epoch: {epoch + 1}, "
        f"Weight: {w.numpy():.4f}, "
        f"Loss: {loss.numpy():.4f}"
    )

print("\nFinal Weight:", w.numpy())