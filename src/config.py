from pathlib import Path


SRC_ROOT = Path(__file__).resolve().parent

MODELS_CONFIG = {
    "YOLO11 Large": {
        "path": str(SRC_ROOT / "artifacts" / "yolo11l_best.pt"),
        "gdrive_id": "1H68XbZaksnKRZ0BDkw9GAdmRt8sAP3H8"
    },
    "YOLO11 Medium": {
        "path": str(SRC_ROOT / "artifacts" / "yolo11m_best.pt"),
        "gdrive_id": "1gg2qWO1PurVhFUGZwoBEKfGGyG2lt1lO"
    }
}

ALLOWED_TYPES = ["jpg", "jpeg", "png"]
