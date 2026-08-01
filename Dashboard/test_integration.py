import requests

def test_alert_filter_excludes_low_risk():
    query = {"query": {"range": {"risk_score": {"gt": 0.5}}}}
    response = requests.get(
        "http://localhost:9200/test-index/_search",
        json=query
    )

    if response.status_code != 200:
        print("❌ Error")
        return

    for hit in response.json()["hits"]["hits"]:
        score = hit["_source"]["risk_score"]
        if score <= 0.5:
            print(f"❌ Violation: {hit['_source']['user_id']} has risk_score {score}")
            return

    print("✅ Test Passed")


def test_no_duplicate_user_ids():
    query = {"query": {"term": {"user_id.keyword": {"value": "u001"}}}}
    response = requests.get(
        "http://localhost:9200/test-index/_search",
        json=query
    )

    if response.status_code != 200:
        print("❌ Error")
        return

    count = response.json()["hits"]["total"]["value"]

    if count != 1:
        print(f"❌ Expected exactly 1 document for u001, found {count}")
        return

    print("✅ Test Passed")


print("\n--- Test 2: Alert Filter ---")
test_alert_filter_excludes_low_risk()

print("\n--- Test 3: No Duplicate IDs ---")
test_no_duplicate_user_ids()