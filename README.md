####  Car Detection
---
Сервис для детекции автотранспорта на изображениях

Доступен по адресу https://avpech-car-detector.streamlit.app

Веса моделей:
- https://drive.google.com/file/d/1gg2qWO1PurVhFUGZwoBEKfGGyG2lt1lO/view?usp=drive_link
- https://drive.google.com/file/d/1H68XbZaksnKRZ0BDkw9GAdmRt8sAP3H8/view?usp=drive_link

---
### Стек технологий:
- Python
- Ultralytics
- Streamlit

### Требования:
- Python 3.11

---
### Подготовка к установке

- Клонировать репозиторий и перейти в него в командной строке.

### Локальный запуск

- Установить и активировать виртуальное окружение c учетом версии Python 3.11, обновить менеджер пакетов pip:

Git Bash
```bash
python -m venv venv
```
```bash
source venv/Scripts/activate
```
```bash
python -m pip install --upgrade pip
```
Linux
```bash
python3 -m venv venv
```
```bash
source venv/bin/activate
```
```bash
python3 -m pip install --upgrade pip
```

- Установить все зависимости из файла requirements.txt

```bash
pip install -r requirements.txt
```

- Перейти в каталог src

```bash
cd src
```

- Запустить сервис

```bash
streamlit run app.py
```

### Запуск сервиса в Docker
Для запуска сервиса ввести команду
```bash
docker-compose up
```

---
Сервис будет доступен по адресу http://localhost:8501


### Тетрадки jupyter

Окружение для тетрадок в `environment.yml`
Для создания окружения в anaconda

```bash
conda env create -f conda_env.yml -n env_name
conda activate env_name
```