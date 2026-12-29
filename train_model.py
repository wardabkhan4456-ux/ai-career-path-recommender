"""Trains the role model and saves it in the model folder."""
import json

import numpy as np
from tensorflow import keras

from config import Config
from data.generate_dataset import ROLES, generate
from recommender import MODEL_PATH, ROLES_PATH, encode

keras.utils.set_random_seed(42)
roles = list(ROLES)
rows = generate()
x = np.array([encode(s, i, level) for s, i, level, _ in rows])
y = np.array([roles.index(role) for *_, role in rows])

model = keras.Sequential([
    keras.layers.Input(shape=(x.shape[1],)),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(32, activation="relu"),
    keras.layers.Dense(len(roles), activation="softmax"),
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(x, y, epochs=20, batch_size=32, validation_split=0.2, verbose=2)

Config.MODEL_DIR.mkdir(exist_ok=True)
model.save(MODEL_PATH)
ROLES_PATH.write_text(json.dumps(roles), encoding="utf-8")
print(f"Model saved to {MODEL_PATH}")
