from src.svc_0010_08 import Rec_0010_08, Proc_0010_08, report_0010_08
def test_total_0010_08():
    assert Rec_0010_08(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0010_08():
    r = Rec_0010_08(2, "b", qty=2, price_cents=500)
    assert Proc_0010_08().discount(r, 10) >= 0
def test_report_0010_08():
    recs = [Rec_0010_08(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0010" in report_0010_08(recs)
