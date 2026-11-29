"""Well-stirred hepatic clearance model."""
from __future__ import annotations

def hepatic_clearance(qh, fu, clint):
    if qh <= 0 or not (0 < fu <= 1) or clint <= 0:
        raise ValueError("Qh>0, 0<fu<=1, CLint>0 required")
    return qh*fu*clint/(qh+fu*clint)

def extraction_ratio(qh, fu, clint):
    return hepatic_clearance(qh, fu, clint)/qh

def classify(er):
    return "high extraction" if er > 0.7 else ("low extraction" if er < 0.3 else "intermediate")

def analyze():
    qh, fu, clint = 90.0, 0.1, 100.0
    cl = hepatic_clearance(qh, fu, clint)
    er = extraction_ratio(qh, fu, clint)
    return {"model": "well-stirred hepatic clearance", "Qh_L_h": qh, "fu": fu,
            "CLint_L_h": clint, "CLh_L_h": round(cl, 3), "extraction_ratio": round(er, 3),
            "class": classify(er)}
