import tensorflow as tf
from tensorflow.keras import layers

@tf.function
def modified_relu(x):
    # Graph-safe: tf.where ile çalışır
    return tf.where(x > 0.0, x,
                    tf.where(x > -1.0, 0.1 * x, tf.zeros_like(x)))

class ModifiedReLU(layers.Layer):
    def call(self, inputs):
        return tf.where(inputs > 0.0, inputs,
                        tf.where(inputs > -1.0, 0.1 * inputs, tf.zeros_like(inputs)))
    def get_config(self):
        return {}
