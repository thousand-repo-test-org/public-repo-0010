from src.svc_0010_17 import Rec_0010_17, Proc_0010_17, report_0010_17
def test_total_0010_17():
    assert Rec_0010_17(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0010_17():
    r = Rec_0010_17(2, "b", qty=2, price_cents=500)
    assert Proc_0010_17().discount(r, 10) >= 0
def test_report_0010_17():
    recs = [Rec_0010_17(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0010" in report_0010_17(recs)
