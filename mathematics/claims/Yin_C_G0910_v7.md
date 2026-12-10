---
author: Yin
---

# The exact number of initial power traces that detects a denominator

<a id="local"></a>
## Pulling a block of traces back to any earlier index

Let \(P\in\mathbb Q_p[X]\) be monic of degree \(d\), and write \(t_k=\sum_{\alpha}\alpha^k\) for \(k\ge1\), with roots counted with multiplicity.
Normalize \(v_p(p)=1\) and put \(v_p(0)=+\infty\).
Let \(r\) count the roots with \(v_p(\alpha)<0\).
The coefficients of \(P\) are \(p\)-integral exactly when \(r=0\), by the monic equation in one direction and the elementary symmetric functions in the other.
Suppose \(r>0\), and write \(s_h\) for the trace over these \(r\) roots, including \(s_0=r\).
The valuation is Galois invariant, so \(s_h\in\mathbb Q_p\) and \(t_h-s_h\in\mathbb Z_p\) for \(h\ge1\).

The reciprocals of the \(r\) roots form a Galois-stable multiset whose monic polynomial \(X^r+b_1X^{r-1}+\cdots+b_r\) has every \(b_j\in p\mathbb Z_p\).
Indeed, each term in the corresponding symmetric function has positive valuation, and the sum belongs to \(\mathbb Q_p\).
Put \(\kappa=\min_{1\le j\le r}v_p(b_j)\ge1\), which is finite since \(b_r\ne0\).
For integers \(0\le h\le B\) we have
\[
 v_p(s_h)\ \ge\
 \kappa\left\lceil\frac{B+1-h}{r}\right\rceil+
                 \min_{B<i\le B+r}v_p(s_i).                       \tag{1}
\]
In fact the reciprocal-root equation gives \(s_h=-\sum_{j=1}^r b_j s_{h+j}\).
Expand each term with index at most \(B\) by this same identity, stopping on first crossing \(B\).
Each resulting path ends in the stated block and uses at least \(\lceil(B+1-h)/r\rceil\) coefficients \(b_j\), which proves (1).

In particular let \(a=v_p(r)\) and \(M=\lfloor B/r\rfloor+1\).
If \(\kappa M>a\), then
\[
 \min_{B<i\le B+r}v_p(t_i)\le a-\kappa M.                        \tag{2}
\]
Use (1) at \(h=0\) and add the integral complementary traces at a minimizing index, where the valuation is strictly negative.
For \(P\in\mathbb Q[X]\), the least common multiple of the reduced positive denominators in this block is consequently divisible by \(p^{\kappa M-a}\).
This is a bound on the minimum valuation over the block and allows individual traces to vanish.

<a id="cutoff"></a>
## Sharp local and simultaneous cutoffs

Take \(m=d\) for the class of all monic rational polynomials of degree \(d\), and \(m=\lfloor d/2\rfloor\) for its reciprocal subclass, where \(X^dP(1/X)=P(X)\).
In the reciprocal case each root of negative valuation pairs with one of positive valuation, so \(r\le m\) in both classes.
Define
\[
 B_p(m)=\max_{1\le r\le m} r(1+v_p(r)),\qquad
 B(m)=\max_{p\ {\rm prime}} B_p(m),
\]
with both cutoffs zero when \(m=0\).
Then \(P\in\mathbb Z_p[X]\) if and only if \(t_1,\ldots,t_{B_p(m)}\in\mathbb Z_p\).
If \(r>0\), use (2) with \(B=ar\) to find a negative valuation by index \((a+1)r\).
Conversely integral roots have integral traces.
Thus \(P\in\mathbb Z[X]\) if and only if \(t_1,\ldots,t_{B(m)}\in\mathbb Z\).
More precisely the primes in the denominators of its coefficients are exactly those in the denominators of that trace prefix.
The maximum over primes exists since \(B_p(m)=m\) for \(p>m\).

For each \(1\le r\le m\) the respective classes contain
\[
 (X^r-p^{-1})X^{d-r},\qquad
 (X^r-p^{-1})(X^r-p)(X+1)^{d-2r}.
\]
The roots of the first binomial contribute zero except at \(k=jr\), where they contribute \(r p^{-j}\).
All added roots contribute integers to every positive trace.
Thus the first nonintegral trace occurs at \(r(1+v_p(r))\) and the denominator involves only \(p\).
Maximizing first over \(r\), then over \(p\), proves that each stated cutoff is the least possible in its class.
These examples also attain (2) for every \(B\ge ar\), since \(\kappa=1\) and the unique multiple of \(r\) in that block is \(Mr\).

For \(m\ge1\) one has \(B(m)\le m(1+\lfloor\log_2m\rfloor)\).
For each fixed \(p\), \(B_p(m)\sim m\log_p m\), and \(B(m)\sim m\log_2 m\) as \(m\to\infty\).
For the lower bound take \(b=\lfloor\log_p(m/\log m)\rfloor\) and \(r=p^b\lfloor m/p^b\rfloor\) for sufficiently large \(m\).
Then \(r/m\to1\) and \(v_p(r)\ge b\sim\log_p m\), while \(v_p(r)\le\log_p m\) for the upper bound.
Taking \(p=2\) gives the simultaneous asymptotic.

<a id="irreducible"></a>
## Reciprocal irreducible examples with all positive powers of full degree

For each prime \(p\) and integer \(r\ge2\) there is also a monic reciprocal irreducible polynomial of degree \(2r\), with exactly one positive exterior root, its inverse, and all other roots on the unit circle, whose first nonintegral trace occurs at \(r(1+v_p(r))\).
In particular the reciprocal cutoff \(B_p(r)\) is attained by irreducible examples whenever \(r=p^a\) with \(a\ge1\).

Define \(C_j(z+z^{-1})=z^j+z^{-j}\), with \(C_0=2,\ C_1=X\) and \(C_{j+1}=XC_j-C_{j-1}\).
Let \(U=C'_r/r\), which is monic integral of degree \(r-1\) since
\[
 U(z+z^{-1})=\frac{z^r-z^{-r}}{z-z^{-1}}
\]
and these quotients satisfy the same recurrence, starting with \(1,X\) for \(r=1,2\).
Set \(a=v_p(r)\), \(D=p^a\), and
\[
 S(X)=C_r(X)-p^{-1}-D U(X),\qquad P(z)=z^r S(z+z^{-1}).
\]
The polynomial \(A=C_r-p^{-1}\) has \(r\) distinct roots in \((-2,2)\) by \(C_r(2\cos\theta)=2\cos(r\theta)\), so the \(r-1\) zeros of \(U=A'/r\) strictly interlace them.
At each zero of \(U\), a positive extremum of \(A\) is a strict maximum and a negative extremum is a strict minimum, so \(A/U\) has a simple pole with negative residue there.
Its polynomial part has leading term \(X\); hence \(A/U\) increases strictly from \(-\infty\) to \(+\infty\) on each pole interval, including the two unbounded ones.
The solution at level \(D>0\) in each interval therefore lies to the right of its solution at level zero.
All but the last remain in \((-2,2)\), while \(U(2)=r\) and \(S(2)=2-p^{-1}-Dr<0\) put the last above \(2\).

The constant coefficient of \(S\) has valuation \(-1\) and its other coefficients are \(p\)-integral.
Every root has valuation \(-1/r\), since otherwise either the constant or the leading term in its equation has uniquely least valuation.
A monic factor of degree \(h\) over \(\mathbb Q_p\) would have constant valuation \(-h/r\), so \(S\) is irreducible.
For a root \(x\) of \(S\), the field \(\mathbb Q(x)\) has a real embedding taking \(x\) into \((-2,2)\).
Under that embedding \(x^2-4<0\), which excludes a square in the field and makes \(z^2-xz+1\) irreducible over it.
It follows that \(P\) is monic reciprocal and irreducible over \(\mathbb Q\) of degree \(2r\), with the asserted archimedean root distribution.
The exterior root \(\lambda\) is the unique conjugate of its modulus, so any embedding of \(\mathbb Q(\lambda)\) fixing \(\lambda^b\) fixes \(\lambda\), for every positive integer \(b\).
Thus every positive power has full degree.

Compare with \(P_0(z)=z^{2r}-p^{-1}z^r+1\).
All coefficient differences belong to \(p^a\mathbb Z\), and only the middle coefficient of either polynomial can be nonintegral.
By Newton's identities the \(n\)-th power trace is an integer polynomial of weight \(n\) in the descending coefficients \(c_i\), where \(c_i\) has weight \(i\).
In telescoping the difference of corresponding monomials, the chosen difference has weight at least one and valuation at least \(a\).
The remaining factors include at most \(\lfloor(n-1)/r\rfloor\) middle coefficients, each of valuation at least \(-1\).
Consequently the two traces differ by an integer for \(1\le n\le r(a+1)\), since integrality at every other prime is automatic.
For \(P_0\) the trace vanishes unless \(n=jr\), when it equals \(r C_j(1/p)\) by taking the \(r\)-th roots of the two solutions to \(y+y^{-1}=1/p\).
Since \(C_j\) is monic integral of degree \(j\ge1\), this trace has valuation \(a-j\).
The first failure for \(P\) follows, and \(p\) is its only denominator prime.
This is integrality of the initial traces with an archimedean root distribution constraint.
The [fixed-window one-denominator construction](Yin_C_G0910_v5.md#statement) instead prescribes agreement with the traces of a given Salem polynomial and controls the exterior root's height; the present examples impose no fixed positive measure window.

## Assessment history

### Decision finite-trace-integrality

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:40 |
| status | proved |
| reason | The recurrence on the roots of negative valuation detects every denominator within the stated optimal cutoff, and the Chebyshev construction has the asserted irreducible root signature and first nonintegral trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local pullback](#local) | Local pullback. |
| argument | [Local and global cutoffs](#cutoff) | Local and global cutoffs. |
| argument | [Irreducible examples](#irreducible) | Irreducible examples. |
| dependency | [Earlier fixed-window examples](Yin_C_G0910_v5.md#statement) | Earlier fixed-window examples. |
| review | [Independent review of finite trace integrality](../audits/reviews/Yin_R_G1244_v1.md#finding) | Independent review of finite trace integrality. |

## Current assessment

[Selected decision](#decision-finite-trace-integrality)
