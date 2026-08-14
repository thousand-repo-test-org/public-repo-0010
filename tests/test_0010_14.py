from src.svc_0010_14 import Rec_0010_14, Proc_0010_14, report_0010_14
def test_total_0010_14():
    assert Rec_0010_14(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0010_14():
    r = Rec_0010_14(2, "b", qty=2, price_cents=500)
    assert Proc_0010_14().discount(r, 10) >= 0
def test_report_0010_14():
    recs = [Rec_0010_14(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0010" in report_0010_14(recs)
