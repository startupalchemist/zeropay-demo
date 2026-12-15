from decimal import Decimal


def net_pay(gross, deductions):
    gross = Decimal(str(gross))
    items = [Decimal(str(x)) for x in deductions]
    if gross < 0 or any(x < 0 for x in items) or sum(items) > gross:
        raise ValueError("Invalid payroll amounts")
    return (gross - sum(items)).quantize(Decimal("0.01"))


if __name__ == "__main__":
    print(net_pay("2500.00", ["400.00", "100.00"]))
