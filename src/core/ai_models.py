"""
AI Models Simulation for Academic Demo - IntelliInvoice
Simulates Deep Learning (LayoutLMv3), ML (XGBoost), and NLP (Sentence-BERT) stages.
"""

from __future__ import annotations

import random
from typing import Dict, Any


def _safe_float(value: Any, default: float = 0.0) -> float:
    """Convert input to float safely."""
    try:
        if isinstance(value, str):
            cleaned = value.replace(",", "").replace("₹", "").replace("$", "").strip()
            return float(cleaned)
        return float(value)
    except Exception:
        return default


def deep_learning_extraction(raw_text: str = "") -> Dict[str, Any]:
    """
    Simulate a LayoutLMv3-style document understanding output.
    """
    vendor_pool = ["ABC Pvt Ltd", "Nova Supplies", "Zenith Traders", "Orion Services"]
    invoice_pool = ["INV-2026-001", "INV-2026-104", "INV-2026-212", "INV-2026-389"]

    subtotal = random.randint(4000, 12000)
    tax_rate = random.choice([0.05, 0.12, 0.18, 0.28])
    tax_amount = round(subtotal * tax_rate, 2)
    total_amount = round(subtotal + tax_amount, 2)

    extracted = {
        "vendor_name": random.choice(vendor_pool),
        "invoice_number": random.choice(invoice_pool),
        "invoice_date": f"2026-04-{random.randint(1, 28):02d}",
        "subtotal": subtotal,
        "tax_amount": tax_amount,
        "tax_rate": tax_rate,
        "total_amount": total_amount,
        "currency": "INR",
    }

    return {
        "model": "LayoutLMv3 (Simulated)",
        "confidence": round(random.uniform(0.90, 0.98), 2),
        "entities": {
            "VENDOR": extracted["vendor_name"],
            "DATE": extracted["invoice_date"],
            "TOTAL": extracted["total_amount"],
        },
        "extracted": extracted,
    }


def ml_fraud_model(features: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simulate ML fraud scoring with XGBoost and rule-based enrichment.
    """
    subtotal = _safe_float(features.get("subtotal"), 0.0)
    tax_amount = _safe_float(features.get("tax_amount"), 0.0)
    tax_rate = _safe_float(features.get("tax_rate"), 0.0)
    total_amount = _safe_float(features.get("total_amount"), 0.0)

    rules = []
    if abs((subtotal + tax_amount) - total_amount) > 1:
        rules.append("TOTAL_MISMATCH")
    if total_amount > 10000:
        rules.append("HIGH_AMOUNT")
    if tax_rate > 0.3:
        rules.append("ABNORMAL_TAX")

    xgb_score = round(random.uniform(0.2, 0.8), 2)
    rule_score = min(1.0, 0.2 * len(rules))
    final_score = round(min(1.0, (0.6 * xgb_score) + (0.4 * rule_score)), 2)

    if final_score < 0.3:
        risk = "LOW"
    elif final_score < 0.6:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    return {
        "model": "XGBoost Classifier",
        "features_used": [
            "Transaction Amount",
            "Tax Ratio",
            "Invoice Frequency",
            "Vendor Pattern",
        ],
        "ml_score": xgb_score,
        "rule_score": round(rule_score, 2),
        "final_score": final_score,
        "risk_level": risk,
        "triggered_rules": rules,
        "feature_importance": {
            "Transaction Amount": 0.32,
            "Tax Ratio": 0.21,
            "Vendor History": 0.18,
            "Invoice Frequency": 0.14,
        },
    }


def embedding_model(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simulate duplicate detection using Sentence-BERT + vector similarity.
    """
    is_dup = random.choice([True, False, False])  # biased toward not duplicate
    similarity = round(random.uniform(0.88, 0.97), 2) if is_dup else round(random.uniform(0.20, 0.65), 2)

    return {
        "model": "Sentence-BERT (all-MiniLM-L6-v2)",
        "embedding_dim": 384,
        "similarity_score": similarity,
        "is_duplicate": is_dup,
        "similar_invoice": "INV-2025-0041" if is_dup else None,
        "vector_db": "FAISS (Simulated)",
    }
