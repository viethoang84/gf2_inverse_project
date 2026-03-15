def degree(x):
    return x.bit_length() - 1


def poly_divmod(a, b):

    q = 0
    r = a

    while degree(r) >= degree(b):
        shift = degree(r) - degree(b)
        q ^= (1 << shift)
        r ^= (b << shift)

    return q, r


def extended_euclid(a, m):
    r0, r1 = m, a
    s0, s1 = 1, 0
    t0, t1 = 0, 1

    step = 0

    print("Step | r0 | r1 | q | r2")
    print("--------------------------------------")

    while r1 != 0:
        q, r2 = poly_divmod(r0, r1)

        print(step, bin(r0), bin(r1), bin(q), bin(r2))

        r0, r1 = r1, r2
        s0, s1 = s1, s0 ^ gf_mul(q, s1)
        t0, t1 = t1, t0 ^ gf_mul(q, t1)

        step += 1

    return t0


def gf_mul(a, b):
    result = 0

    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1

    return result


m = (1 << 10) | (1 << 3) | 1

a = 523
b = 1015

print("\nFinding inverse of a =", a)
ainv = extended_euclid(a, m)
print("a^-1 =", ainv)

print("\nFinding inverse of b =", b)
binv = extended_euclid(b, m)
print("b^-1 =", binv)