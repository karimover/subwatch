"""Prepare payment analytics in the user's currently selected currency."""
from decimal import Decimal

import pandas as pd
from django.utils import timezone

from subscriptions.models import Payment
from subscriptions.services import convert_to_base, get_exchange_rates


def build_payment_analytics(user, currency: str, months: int = 6):
    """Convert paid payments into the requested currency before aggregating them.

    Payments keep their original amount and currency. The analytics view uses the
    current reference rates so changing the account currency does not hide older
    payment records that were originally normalized into another currency.
    """
    payments = list(
        Payment.objects.filter(
            subscription__user=user,
            status=Payment.Status.PAID,
        ).values(
            "paid_at",
            "amount",
            "currency",
            "subscription__name",
            "subscription__category__name",
        )
    )
    source_currencies = {row["currency"] for row in payments}
    rates = get_exchange_rates(currency, source_currencies)

    rows = []
    unconverted_currencies = set()
    for payment in payments:
        converted_amount = convert_to_base(
            Decimal(str(payment["amount"])),
            payment["currency"],
            currency,
            rates,
        )
        if converted_amount is None:
            unconverted_currencies.add(payment["currency"])
            continue
        rows.append({
            "paid_at": payment["paid_at"],
            "amount": converted_amount,
            "subscription__name": payment["subscription__name"],
            "subscription__category__name": payment["subscription__category__name"],
        })

    if not rows:
        return {
            "currency": currency,
            "payment_count": 0,
            "total_spent": 0.0,
            "average_payment": 0.0,
            "monthly_labels": [],
            "monthly_values": [],
            "category_labels": [],
            "category_values": [],
            "top_services": [],
            "unconverted_currencies": sorted(unconverted_currencies),
        }

    frame = pd.DataFrame(rows)
    frame["paid_at"] = pd.to_datetime(frame["paid_at"])
    frame["amount"] = pd.to_numeric(frame["amount"].astype(str), errors="coerce")
    frame = frame.dropna(subset=["amount"])
    frame["month"] = frame["paid_at"].dt.to_period("M").astype(str)

    today = timezone.localdate()
    month_range = pd.period_range(end=pd.Period(today, freq="M"), periods=months, freq="M")
    monthly = frame.groupby("month")["amount"].sum().reindex(month_range.astype(str), fill_value=0)
    categories = frame.groupby("subscription__category__name")["amount"].sum().sort_values(ascending=False)
    services = (
        frame.groupby("subscription__name")["amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )
    total_spent = float(frame["amount"].sum())
    payment_count = len(frame)

    return {
        "currency": currency,
        "payment_count": payment_count,
        "total_spent": round(total_spent, 2),
        "average_payment": round(total_spent / payment_count, 2) if payment_count else 0.0,
        "monthly_labels": [period.strftime("%b %Y") for period in month_range],
        "monthly_values": [round(float(value), 2) for value in monthly.tolist()],
        "category_labels": [str(value) for value in categories.index.tolist()],
        "category_values": [round(float(value), 2) for value in categories.tolist()],
        "top_services": [
            {"name": str(name), "total": round(float(value), 2)}
            for name, value in services.items()
        ],
        "unconverted_currencies": sorted(unconverted_currencies),
    }
