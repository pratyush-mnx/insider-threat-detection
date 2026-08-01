import requests
import random
from datetime import datetime, timedelta

def generate_fake_user(user_num):
    user_id = f"u{user_num:03d}"          # formats as u001, u002, etc.
    risk_score = round(random.uniform(0, 1), 2)
    days_ago = random.randint(0, 30)
    date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
    return user_id, risk_score, date

for i in range(1,51):
    user_id, risk_score, date = generate_fake_user(i)
    print(user_id, risk_score, date)

    url = "http://localhost:9200/test-index/_doc/" + user_id
    print(url)

    data = {"user_id": user_id, "risk_score": risk_score, "date": date}
    print(data)

    response = requests.put(url, json=data)
    print(user_id, response.status_code)
