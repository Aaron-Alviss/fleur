import tensorflow as tf
from tensorflow.keras import layers, models

CLASS_NAMES = [
    'Fleur saine',
    'Infection fongique',
    'Taches noires',
    'Feuilles jaunes',
    'Pourriture'
]


def build_model(input_shape=(224, 224, 3), num_classes=5):
    """Crée un modèle Keras simple prêt à être entraîné sur des images de plantes."""
    inputs = layers.Input(shape=input_shape)
    x = layers.Rescaling(1.0 / 255)(inputs)
    x = layers.Conv2D(32, 3, activation='relu', padding='same')(x)
    x = layers.MaxPooling2D()(x)
    x = layers.Conv2D(64, 3, activation='relu', padding='same')(x)
    x = layers.MaxPooling2D()(x)
    x = layers.Conv2D(128, 3, activation='relu', padding='same')(x)
    x = layers.MaxPooling2D()(x)
    x = layers.Flatten()(x)
    x = layers.Dense(128, activation='relu')(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)

    model = models.Model(inputs, outputs, name='FlowerScanModel')
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-4),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    return model


def preprocess_image(image_path, target_size=(224, 224)):
    """Convertit une image en tenseur normalisé pour le modèle."""
    from PIL import Image
    import numpy as np

    img = Image.open(image_path).convert('RGB').resize(target_size)
    array = np.asarray(img, dtype=np.float32) / 255.0
    return array.reshape((1,) + array.shape)


if __name__ == '__main__':
    model = build_model()
    model.summary()
