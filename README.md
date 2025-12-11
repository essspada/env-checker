# Env Checker

English | Русский ниже

Auto-detects environment variable names in a **Python** project (searches `os.environ[...]`, `os.getenv(...)`, and keys in `.env`/`.env.example`), reports what’s missing, and can generate `.env.example` from current values.

## Features
- Scans Python source + `.env`/`.env.example` to infer env variable names.
- Reports missing/present required keys (fallback list in `config.py` if scan finds nothing).
- Optional: generate `.env.example` based on current `.env`/process env.
- Works for any project path via `--project` (default: current directory).

## Quick start
```bash
cd env-checker
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# check current folder
python env_check.py

# check another project
python env_check.py --project "/path/to/your/project"

# generate .env.example from current values
python env_check.py --generate-example
```

## Config
- `config.py`: fallback `REQUIRED_KEYS` (used only if scan finds nothing) and `OPTIONAL_KEYS` (to print as optional if you want).
- `.env` / `.env.example` in the target project are included in the scan.

---

## Env Checker (Русский)

Сканирует **Python**-проект и сам находит имена переменных окружения (`os.environ[...]`, `os.getenv(...)`, а также ключи из `.env`/`.env.example`). Показывает, каких переменных не хватает, и при желании генерирует `.env.example` из текущих значений.

### Что умеет
- Сканирует Python-файлы и .env/.env.example, чтобы определить имена переменных.
- Показывает, какие обязательные найдены/отсутствуют (список в `config.py` используется только если скан ничего не нашёл).
- Может записать `.env.example` из текущего `.env` или переменных процесса (`--generate-example`).
- Работает с любым путём проекта (`--project`, по умолчанию текущая папка).

### Быстрый старт
```bash
cd env-checker
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python env_check.py                          # проверка текущей папки
python env_check.py --project "/path/to/project"
python env_check.py --generate-example       # сгенерировать .env.example
```

### Настройка
- `config.py`: задайте `REQUIRED_KEYS`/`OPTIONAL_KEYS` (используются только если скан не нашёл ни одной переменной).
- При скане учитываются .env / .env.example целевого проекта.
