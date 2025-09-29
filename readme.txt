# Task Manager – Python + Streamlit + SQLite + Docker

Aplikacja do zarządzania zadaniami.
Umożliwia dodawanie, wyświetlanie i oznaczanie zadań jako ukończone.

Projekt wykorzystuje:
- Python
- SQLite
- Streamlit
- Docker

---

## Jak uruchomić projekt lokalnie (bez Dockera)

### 1. Wejdź do folderu projektu
Na Windows w PowerShell:
```powershell
cd C:\Users\Mateusz\Desktop\Uczelnia\Programowanie wysokiego poziomu\task-manager
2. Włącz wirtualne środowisko (jeśli nie jest włączone)
powershell
Skopiuj kod
.venv\Scripts\activate
3. Zainstaluj potrzebne biblioteki
powershell
Skopiuj kod
pip install -r requirements.txt
4. Uruchom aplikację
powershell
Skopiuj kod
streamlit run app.py
5. Otwórz w przeglądarce
Wejdź na adres:
👉 http://localhost:8501

Jak uruchomić projekt w Dockerze
1. Zbuduj obraz Dockera
Będąc w folderze projektu uruchom:

powershell
Skopiuj kod
docker build -t task-manager .
2. Uruchom kontener
powershell
Skopiuj kod
docker run -it -p 8501:8501 task-manager
3. Wejdź w przeglądarkę
👉 http://localhost:8501

Testy
Jeśli chcesz uruchomić testy:

powershell
Skopiuj kod
pytest -q