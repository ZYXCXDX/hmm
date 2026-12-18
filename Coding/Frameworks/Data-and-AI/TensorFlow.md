---
id: coding.frameworks.data-and-ai.tensorflow
title: "TensorFlow"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Data-and-AI/PyTorch.md
---

# TensorFlow

## Status
Sejak rilis 2.22, TensorFlow dilaporkan masuk maintenance mode (fokus perbaikan bug dan security, bukan fitur baru). Verifikasi pengumuman resmi sebelum memutuskan stack. Untuk project baru pertimbangkan Keras 3 dengan backend JAX/PyTorch, atau PyTorch.

## Kapan dipakai
Merawat codebase TensorFlow yang ada, TF Serving, atau pipeline yang sudah bergantung pada ekosistemnya.

## Sintaks inti
```python
import tensorflow as tf
import keras

model = keras.Sequential([
    keras.Input(shape=(20,)),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(2),
])
model.compile(
    optimizer="adam",
    loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True),
    metrics=["accuracy"],
)

train = (tf.data.Dataset.from_tensor_slices((x, y))
         .shuffle(1000).batch(32).prefetch(tf.data.AUTOTUNE))

model.fit(train, validation_data=val, epochs=10,
          callbacks=[keras.callbacks.EarlyStopping(restore_best_weights=True)])
model.save("model.keras")
```

## Idiom
- `tf.data` untuk pipeline input.
- `@tf.function` untuk kode panas.
- `GradientTape` untuk training loop kustom.

## Pitfalls
- `from_logits` tidak cocok dengan aktivasi layer terakhir.
- Side effect Python di `tf.function` hanya jalan saat tracing.
- Perbedaan Keras 2 (`tf-keras`) dan Keras 3 saat upgrade.
- TensorFlow Lite kini bernama LiteRT; ikuti API LiteRT untuk on-device.
- GPU native di Windows tidak didukung versi baru; pakai WSL2.

## Tooling dan testing
- TensorBoard; `tf.test.TestCase` atau pytest.
- Serving: `model.export()` menghasilkan SavedModel.
