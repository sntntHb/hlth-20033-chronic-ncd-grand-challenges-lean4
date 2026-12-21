import random
from fractions import Fraction

def paf(p, RR):
    return (p * (RR - 1)) / (1 + p * (RR - 1))

def main():
    rng = random.Random(20033)
    for _ in range(5000):
        p2 = Fraction(rng.randint(5, 45), 100)
        p1 = p2 + Fraction(rng.randint(5, 45), 100)
        RR = Fraction(rng.randint(11, 50), 10)
        assert paf(p1, RR) - paf(p2, RR) == ((p1 - p2) * (RR - 1)) / ((1 + p1 * (RR - 1)) * (1 + p2 * (RR - 1)))
        assert paf(p2, RR) < paf(p1, RR)

        NH = Fraction(rng.randint(10, 200), 1)
        NM = Fraction(rng.randint(200, 2000), 1)
        dP = Fraction(rng.randint(1, 20), 1000)
        dH = dP + Fraction(rng.randint(1, 100), 1000)
        assert (NH * dH < (NH + NM) * dP) == (NH * (dH - dP) < NM * dP)

        e1 = Fraction(rng.randint(1, 200), 100)
        e2 = Fraction(rng.randint(1, 200), 100)
        assert ((1 + e1) * (1 + e2) - 1) - (e1 + e2) == e1 * e2 > 0

        Q0 = Fraction(rng.randint(50, 500), 1)
        eta = Fraction(rng.randint(1, 50), 100)
        dPrice = Fraction(rng.randint(1, 50), 10)
        C = Fraction(rng.randint(100, 1000), 1)
        s = Fraction(rng.randint(1, 90), 1)
        Y = Fraction(rng.randint(500, 5000), 1)
        assert Q0 - (Q0 - eta * dPrice) == eta * dPrice > 0
        assert C / Y - (C - s) / Y == s / Y > 0

    # Exact Lean RatQ witness
    NH, NM, dH, dP = Fraction(100), Fraction(900), Fraction(1, 10), Fraction(1, 50)
    assert NH * dH < (NH + NM) * dP
    e1, e2 = Fraction(1, 2), Fraction(3, 5)
    assert ((1 + e1) * (1 + e2) - 1) - (e1 + e2) == Fraction(3, 10)
    assert paf(Fraction(1, 5), Fraction(3)) < paf(Fraction(2, 5), Fraction(3))
    print("HLTH-20033 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
