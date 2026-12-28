from app.eligibility import check_all


def statuses(age, has_account=True, is_taxpayer=False):
    return {r["id"]: r["status"] for r in check_all(age, has_account, is_taxpayer)}


def test_under_18_gets_nothing():
    assert set(statuses(17).values()) == {"not eligible"}


def test_apy_age_limit():
    assert statuses(39)["apy"] == "may be eligible"
    assert statuses(40)["apy"] == "not eligible"


def test_taxpayer_cannot_join_apy():
    result = statuses(25, is_taxpayer=True)
    assert result["apy"] == "not eligible"
    assert result["pmsby"] == "may be eligible"


def test_no_account():
    assert set(statuses(25, has_account=False).values()) == {"not eligible"}
