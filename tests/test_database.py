import pytest
from database import Database

@pytest.fixture
def tmp_db():
    # SQLite w pamięci – brak pliku, brak problemów z Windows
    db = Database(db_url="sqlite:///:memory:")
    yield db
    db.engine.dispose()  # Zamknięcie połączeń po teście

def test_add_and_list(tmp_db):
    tmp_db.add_task('Test1', 'opis')
    tasks = tmp_db.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == 'Test1'

def test_complete_and_delete(tmp_db):
    t = tmp_db.add_task('Test2')
    assert tmp_db.set_completed(t.id, True) is True
    tasks = tmp_db.list_tasks()
    assert any(task.completed for task in tasks)
    assert tmp_db.delete_task(t.id) is True
    tasks = tmp_db.list_tasks()
    assert all(task.id != t.id for task in tasks)
