import tensorflow as tf
x=tf.constant([[1,2,3],[3,4,5]])
#shape of the tensor
print("shape:",x.shape)
#dimension of the tensior
print("dimension",x.ndim)
#data type of the tensior
print("DataType:",x.dtype)