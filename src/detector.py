from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any

from ultralytics import YOLO

if TYPE_CHECKING:
    import numpy as np
    from ultralytics.engine.results import Results


class YOLODetector:

    def __init__(self, model_path: str) -> None:
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Файл весов не найден: {model_path}")
        self.model = YOLO(model_path)

    def predict(self, image, conf_threshold: float) -> Results:
        return self.model.predict(source=image, conf=conf_threshold)[0]

    @staticmethod
    def draw_predictions(
        result: Results,
        show_labels: bool,
        show_conf: bool
    ) -> np.ndarray[Any, Any]:
        return result.plot(labels=show_labels, conf=show_conf)[:, :, ::-1]
