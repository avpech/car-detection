import os

import gdown
import streamlit as st
from PIL import Image

import config
from detector import YOLODetector


DETECTION_RESULT_KEY = "detection_result"

st.set_page_config(page_title="Детекция", layout="wide")
st.title("Детекция автотранспорта")

st.sidebar.header("Настройки модели")
selected_model_name = st.sidebar.selectbox(
    "Выберите модель:", list(config.MODELS_CONFIG.keys())
)
conf_threshold = st.sidebar.slider(
    "Порог уверенности", 0.1, 1.0, 0.5, 0.05
)

st.sidebar.header("Настройки отображения")
show_labels = st.sidebar.checkbox("Показывать классы", value=True)
show_conf = st.sidebar.checkbox("Показывать уверенность", value=True)

model_cfg = config.MODELS_CONFIG[selected_model_name]
model_path = model_cfg["path"]
model_id = model_cfg["gdrive_id"]


@st.cache_resource(show_spinner=False)
def get_detector(path: str, gdrive_id: str) -> YOLODetector:
    try:
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with st.spinner("Загрузка весов модели из Google Диска..."):
                gdown.download(id=gdrive_id, output=path)
        return YOLODetector(path)
    except Exception as e:
        st.error(f"Ошибка инициализации модели: {e}")
        st.stop()


def reset_detection() -> None:
    if DETECTION_RESULT_KEY in st.session_state:
        del st.session_state[DETECTION_RESULT_KEY]


detector = get_detector(model_path, model_id)

uploaded_file = st.file_uploader(
    "Выберите изображение...",
    type=config.ALLOWED_TYPES,
    on_change=reset_detection
)


if uploaded_file is not None:
    image = Image.open(uploaded_file)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Исходное изображение")
        st.image(image, use_container_width=True)

    if st.button("Запустить детекцию", type="primary"):
        with st.spinner("Детекция..."):
            st.session_state[DETECTION_RESULT_KEY] = detector.predict(
                image, conf_threshold
            )

    if result := st.session_state.get(DETECTION_RESULT_KEY):
        res_plotted = detector.draw_predictions(result, show_labels, show_conf)
        with col2:
            st.subheader("Результат детекции")
            st.image(res_plotted, use_container_width=True)

        speed = result.speed
        inference_time = speed.get("inference", 0.0)
        total_time = sum(speed.values())
        boxes = result.boxes

        st.success(f"Обнаружено объектов: {len(boxes)}")
        st.info(
            f"Инференс: {inference_time:.1f} мс "
            f"(Всего: {total_time:.1f} мс)"
        )
