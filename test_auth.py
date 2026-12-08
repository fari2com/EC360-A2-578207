# QM-5: Automated unit test placeholder

from auth_service import register_user

def test_register_user():
    res = register_user("alice@example.com", "Secret12345!")
    assert res["status"] == "pending_verification"
