def test_freelancer_job_create(client, register_and_login):
    freelancer1_headers = register_and_login("f1@test.com", "freelancer")
    r = client.post("/api/jobs", json={
        "title": "string",
        "content": "stringstri",
        "category": "string"
    }, headers=freelancer1_headers)
    assert r.status_code == 403
    assert r.json()[
        "detail"] == "You do not have permission to perform this action"
