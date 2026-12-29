"""A disk contraction and its values on t/(1+t^2), for the golden ratio test."""

from flint import acb, acb_series, arb, arb_poly, arb_series, ctx


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def at(s, landau):
    """Two ODE solutions at s, with derivatives and the disk coordinate."""
    require(0 < s < 1, "center")
    c = [arb(1), arb(1)]
    y, z = [arb(0), arb(0)], [arb(0), arb(0)]
    count = 900
    for k in range(count - 2):
        c.append(c[k] * (2*k+1)**2 / (4*(k+1)*(k+2)))
    power = arb(1)
    for k, a in enumerate(c):
        row = z if k % 2 else y
        if k:
            row[1] += k*a*power
            power *= s
        row[0] += a*power
    tail = power / (1-s)
    for row in (y, z):
        row[0] += arb(0, (s*tail).upper())
        row[1] += arb(0, ((count+s/(1-s))*tail).upper())
    return y, z, z[0]/(landau*y[0])


def punctures(g, other):
    """Six values omitted by the first triangle lift."""
    it = acb(0, (1+g)/(1-g))
    height = acb(0, (1+other)/(1-other))
    u, v = height-1, height+1
    pts = (u, v, v/(1-2*v), u/(1+2*u), u-2, v+2)
    return [(it-w)/(it+w) for w in pts]


def triangle_model(alpha, beta, s, landau, y, z, g, n):
    """Expand the centered triangle lift on w = t/(1+t^2)."""
    t = arb_poly([0, 1])
    p = (1+t*t)**2 - alpha**2*t*t
    dminus = 1+beta*t+t*t
    a = -alpha*(1-t*t)**2*dminus
    b = -alpha*(1-s*s)/4*(1-t*t)**2*p*dminus
    c = (2*t-beta)*(1-t*t)*p*dminus

    def times(poly, u, i):
        return sum(poly[j]*u[i-j] for j in range(min(i+1, len(poly))))

    def solve(u0, du):
        # (1-t^10) times the derivative of (u,v) equals (a v, b u + c v).
        u, v = [u0], [(1-s*s)*du]
        for k in range(1, n):
            value = (k-10)*u[k-10] if k > 10 else 0
            slope = (k-10)*v[k-10] if k > 10 else 0
            value += times(a, v, k-1)
            slope += times(b, u, k-1) + times(c, v, k-1)
            u.append(value/k)
            v.append(slope/k)
        return u

    top = solve(arb(0), g*landau*y[1]-z[1])
    bottom = solve(landau*y[0]-g*z[0], landau*y[1]-g*z[1])
    require(bottom[0] > 0, "denominator")
    j = arb_series(top)/arb_series(bottom)
    return acb_series([acb(x) for x in j.coeffs()])


def lift(j, pts):
    while pts:
        p = pts.pop(0)
        size = abs(p)
        require(0 < size < 1, "omitted point")
        v = -size.log()

        def value(w):
            z = (1-w/p)/(1-p.conjugate()*w)
            if isinstance(w, acb):
                require(z.real > 0 or abs(z.imag) > 0, "log branch")
            l = -z.log()
            return (p/size)*l/(2*v+l)

        j = value(j)
        pts = [value(w) for w in pts]
    return j


def coefficients(count, short):
    # Return model coefficients and the short expansion before substitution.
    ctx.cap = 2*count
    alpha = (1+arb(5).sqrt())/2
    beta = alpha-1
    s = beta/alpha
    landau = (arb(1)/4).gamma()**4/(4*arb.pi()**2)
    y, z, g = at(s, landau)
    other = at(arb(3)/5, landau)[2]
    j = triangle_model(alpha, beta, s, landau, y, z, g, 2*count)
    raw = lift(j, punctures(g, other))
    require(raw.prec >= 2*count, "precision of model series")
    model = [raw[k].real for k in range(1, 2*count, 2)]
    require(all(v.is_finite() for v in model), "finite model")
    ctx.cap = 2*short
    t = arb_series([0, 1])
    inverse = (t/(1+t*t)).reversion()
    odd = arb_series([v for a in model[:short] for v in (0, a)])
    direct = odd(inverse)
    require(direct.prec >= 2*short, "reversion")
    ctx.cap = short
    kernel = arb_series([direct[2*k+1] for k in range(short)])
    return model, kernel
