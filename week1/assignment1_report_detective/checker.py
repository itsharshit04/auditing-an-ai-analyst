# ---------- Checker cell: paste this AFTER your functions. Do not edit. ----------
def _t(name, fn, expected, *args):
    try:
        got = fn(*args)
        ok = (abs(got - expected) < 1e-6) if isinstance(expected, float) and isinstance(got, (int, float)) else got == expected
    except Exception as e:
        got, ok = f"{type(e).__name__}: {e}", False
    print(("✅" if ok else "❌"), f"{name}{args}", "" if ok else f"-> got {got!r}, expected {expected!r}")
    return ok

def check():
    results = [
        _t("parse_indian_number", parse_indian_number, 124560.0, "1,24,560"),
        _t("parse_indian_number", parse_indian_number, -1200.0, "(1,200)"),
        _t("parse_indian_number", parse_indian_number, 241500.0, "₹ 2,41,500"),
        _t("parse_indian_number", parse_indian_number, 0.0, "—"),
        _t("to_crore", to_crore, 25.0, 2500, "lakh"),
        _t("to_crore", to_crore, 100.0, 1000, "million"),
        _t("to_crore", to_crore, 500000.0, 5, "lakh crore"),
        _t("to_crore", to_crore, 7.5, 7.5, "crore"),
        _t("yoy_growth", yoy_growth, 12.0, 112, 100),
        _t("yoy_growth", yoy_growth, -9.09, 100, 110),
        _t("yoy_growth", yoy_growth, None, 50, 0),
        _t("net_margin", net_margin, 15.0, 15, 100),
        _t("debt_to_equity", debt_to_equity, 0.5, 50, 100),
        _t("fiscal_year", fiscal_year, "FY25", date(2025, 3, 31)),
        _t("fiscal_year", fiscal_year, "FY26", date(2025, 4, 1)),
        _t("fiscal_year", fiscal_year, "FY24", date(2023, 12, 15)),
        _t("read_row", read_row, ("Revenue from operations", 240000.0, 218000.0), "Revenue from operations 2,40,000 2,18,000"),
        _t("read_row", read_row, ("Other income", 1500.0, -200.0), "Other income 1,500 (200)"),
        _t("read_row", read_row, ("Note 12 Finance costs", 3420.0, 3150.0), "Note 12 Finance costs 3,420 3,150"),
    ]
    score = sum(results)
    print(f"\nScore: {score}/{len(results)}", "🎉 All passed!" if score == len(results) else "— fix the ❌ ones and run check() again")

check()
