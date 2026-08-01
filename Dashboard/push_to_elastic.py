import requests
import random
from datetime import datetime, timedelta

def generate_fake_user(user_num):
    user_id = f"u{user_num:03d}"          # formats as u001, u002, etc.
    risk_score = round(random.uniform(0, 1), 2)
    days_ago = random.randint(0, 30)
    date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
    return user_id, risk_score, date

for i in range(1, 51):
    user_id, risk_score, date = generate_fake_user(i)
    print(user_id, risk_score, date)

    url = "http://localhost:9200/test-index/_doc/" + user_id
    print(url)

    data = {"user_id": user_id, "risk_score": risk_score, "date": date}
    print(data)

    response = requests.put(url, json=data)
    print(user_id, response.status_code)


def test_document_write_and_read():
    # 1. Write a known test document
    test_data = {"user_id": "test_user_999", "risk_score": 0.42, "date": "2026-01-01"}
    url = "http://localhost:9200/test-index/_doc/test_user_999"
    write_response = requests.put(url, json=test_data)

    # 2. Read it back
    read_response = requests.get(url)

    print("Write Status:", write_response.status_code)
    print("Read Status:", read_response.status_code)
    print("Document:", read_response.json())

   # 3. Verify the data
    if write_response.status_code not in [200, 201]:
        print("❌ Write failed")
        return

    if read_response.status_code != 200:
        print("❌ Could not retrieve document")
        return

    returned = read_response.json()["_source"]

    if returned != test_data:
        print(f"❌ Data mismatch: expected {test_data}, got {returned}")
        return

    print("✅ Test Passed")

# Run the test
test_document_write_and_read()



    

  