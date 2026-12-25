def test_full_job_lifecycle(client, register_and_login):
    client_headers = register_and_login("client@test.com", "client")
    freelancer1_headers = register_and_login("f1@test.com", "freelancer")
    freelancer2_headers = register_and_login("f2@test.com", "freelancer")

    r = client.post("/api/jobs", json={
        "title": "string",
        "content": "stringstri",
        "category": "string"
    }, headers=client_headers)
    assert r.status_code == 201
    job_id = r.json()["id"]

    r1 = client.post(f"/api/jobs/{job_id}/proposals", json={
        "cover_letter": "I can do this"
    }, headers=freelancer1_headers)
    assert r1.status_code == 201
    proposal1_id = r1.json()["id"]
    freelancer1_user_id = r1.json()["user_id"]

    r2 = client.post(f"/api/jobs/{job_id}/proposals", json={
        "cover_letter": "Please Pick me, I have got this"
    }, headers=freelancer2_headers)
    assert r2.status_code == 201
    
    r = client.post(f"/api/proposals/{proposal1_id}/accept", headers=client_headers)
    assert r.status_code == 200

    r = client.get(f"/api/jobs/{job_id}", headers=client_headers)
    assert r.json()["status"] == "in_progress"
    assert r.json()["freelancer_id"] == freelancer1_user_id

    r = client.get(f"/api/jobs/{job_id}/proposals", headers=client_headers)
    statuses = {p["id"]: p["status"] for p in r.json()}
    assert statuses[proposal1_id] == "accepted"

    r = client.post(f"/api/jobs/{job_id}/complete", headers=client_headers)
    assert r.status_code == 200

    r = client.post(f"/api/jobs/{job_id}/reviews", json={
        "review": "Great work", "rating": 5,
    }, headers=client_headers)
    assert r.status_code == 201
    assert r.json()["reviewee_id"] == freelancer1_user_id
