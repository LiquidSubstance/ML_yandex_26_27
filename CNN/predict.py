import csv
from pathlib import Path

import numpy as np
import torch


# Запустите этот файл из ноутбука после обучения model_LeNet.
script_dir = Path(__file__).resolve().parent
with np.load(script_dir / "mnist_test.npz") as test:
    images = torch.from_numpy(test["images"]).unsqueeze(1).float() / 255
    ids = test["id"]

images = (images - 0.5) / 0.5
model_LeNet.eval()
device = next(model_LeNet.parameters()).device
predictions = []
with torch.no_grad():
    for batch in images.split(128):
        predictions.extend(model_LeNet(batch.to(device)).argmax(dim=1).cpu().tolist())

with open(script_dir / "submission.csv", "w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["id", "prediction"])
    writer.writerows(zip(ids, predictions))

print(f"Сохранили {len(predictions)} прогнозов в submission.csv")
