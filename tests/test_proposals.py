def test_repeat_proposal(client, register_and_login):
    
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

    r2 = client.post(f"/api/jobs/{job_id}/proposals", json={
        "cover_letter": "Please Pick me, I have got this"
    }, headers=freelancer2_headers)
    assert r2.status_code == 201

    r3 = client.post(f"/api/jobs/{job_id}/proposals", json={
        "cover_letter": "Please Pick me, I have got this"
    }, headers=freelancer2_headers)
    assert r3.status_code == 409

def test_different_client_proposal_accept(client, register_and_login):

    client_headers = register_and_login("client@test.com", "client")
    client2_headers = register_and_login("client2@test.com", "client")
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

    r2 = client.post(f"/api/jobs/{job_id}/proposals", json={
        "cover_letter": "Please Pick me, I have got this"
    }, headers=freelancer2_headers)
    assert r2.status_code == 201

    r = client.post(f"/api/proposals/{proposal1_id}/accept", headers=client2_headers)
    assert r.status_code == 403