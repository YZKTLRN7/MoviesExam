def test_super_admin_authentication(super_admin):
    assert super_admin.api.session.headers.get("Authorization")