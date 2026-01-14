import threading
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def book(user_id: str):
    return client.post(
        "/book",
        params={"event_id": 1, "user_id": user_id},
    )


def test_concurrent_booking():
    responses = []

    def task(user_id):
        response = book(user_id)
        responses.append(response)

    threads = []

    for i in range(5):
        t = threading.Thread(target=task, args=(f"user_{i}",))
        threads.append(t)

   
    for t in threads:
        t.start()

   
    for t in threads:
        t.join()

    success = [r for r in responses if r.status_code == 200]
    failures = [r for r in responses if r.status_code == 409]

    assert len(success) == 1
    assert len(failures) == 4
