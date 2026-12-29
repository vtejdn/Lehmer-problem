---
author: Yin
---

# A lower bound for square remainders of two trace polynomials

<a id="origin"></a>
## The choice of multiplier

I developed this argument as a research delegate for Sheng Yin on 29 December 2026 UTC for [S53](../strategies/Yin_S_G0053.md#remainder) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed the trace remainder and a Wronskian for the unmodified square root.
The coordinating researcher suggested testing integral multipliers and selecting points by odd orders.
The estimate below charges the multiplier its total logarithmic Mahler measure.
It charges the remainder only for the location of its roots, independently of its leading coefficient.
The proof gives a necessary lower bound and leaves the construction of a multiplier with a competing upper bound open.

<a id="statement"></a>
## The remainder in the trace coordinate

Use natural logarithms, probability arclength \(d\omega\) on the unit circle and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
For \(0\ne R\in\mathbb Q[X]\) write
\[
 R^\sharp(z)=z^{\deg R}R(z+z^{-1}),\qquad
 \rho(R)=m(R^\sharp)-\log|\operatorname{lc}R|.
\]
Each root \(\xi\) of \(R\), counted with multiplicity, contributes \(\log\max\{|w|:w+w^{-1}=\xi\}\) to \(\rho(R)\).
Indeed the corresponding quadratic is \(z^2-\xi z+1\), with reciprocal roots.
The contribution vanishes precisely on \([-2,2]\).

Let \(P\) be monic, irreducible and reciprocal in \(\mathbb Z[z]\) of degree \(2g\ge2\), with \(0<\mu=m(P)\le1\).
Assume every positive power of a root has degree \(2g\).
By [C933 v8, powers](Yin_C_G0933_v8.md#powers), the polynomials
\[
 P_i(z)=\prod_{P(\alpha)=0}(z-\alpha^i)=Q_i^\sharp(z),\qquad i=2,4,
\]
are distinct irreducibles with \(P_i(0)=1\) and \(m(P_i)=i\mu\).
The \(Q_i\) are monic integral of degree \(g\).
All roots of the \(P_i\) have infinite multiplicative order.
Put
\[
 D=Q_2 Q_4,\qquad S=P_2P_4=D^\sharp,\qquad m(S)=6\mu .
\]

Take any nonzero \(U\in\mathbb Z[X]\) of degree \(n\), put \(N=g+n\) and define
\[
 A=[U\sqrt D]_{\infty,+},\qquad B=(A^2-DU^2)/4 ,
\]
where the square root starts with \(X^g\) at infinity and the brackets retain all nonnegative powers of \(X\).
Then \(A,B\in\mathbb Z[X]\), \(\deg A=N\) and \(B\ne0\) with \(\deg B<N\).
For absolute constants \(\kappa,K>0\),
\[
 \boxed{\quad \rho(B)+m(U^\sharp)\ \ge\ \kappa\log(1/\mu)-K .\quad}     \tag{1}
\]
In particular the unmodified choice \(U=1\) requires this much mass from the roots of \(B\) alone.
The estimate is uniform in \(n\) and allows common factors among the inputs.

<a id="wronskian"></a>
## A circle estimate before imposing integrality

For nonzero polynomials \(G,H\) use the notation
\[
 \delta(G)=m(G)-\log|[z^{\operatorname{ord}_0G}]G|,\qquad
 h(G,H)=\int\log\max(|G|,|H|)\,d\omega .
\]
The root formula gives \(\delta(G)=\sum_{0<|\alpha|<1}\log(1/|\alpha|)\) over the roots of \(G\) with multiplicity.
Thus \(\delta\) is nonnegative, additive on products and invariant under multiplication by a nonzero scalar or a power of \(z\).

For this estimate \(S\) may be any complex polynomial with \(S(0)=1\).
Let \(a,M\in\mathbb C[z]\), \(M(0)\ne0\), and suppose
\[
 F=SM^2,\qquad a^2=F+4C,\qquad C\ne0,\qquad
 b=\operatorname{ord}_0 C>0 .
\]
Write \(c=[z^b]C\), \(d=\max(\deg F,2\deg a)\) and \(h=h(a^2,F)\).
Then \(a(0)=\pm M(0)\) and \(1\le b\le\deg C\le d\).
Define
\[
 W=C'F-CF',\qquad T=\frac{W}{z^{b-1}aM}.
\]
The identity
\[
 4W=(a^2)'F-a^2F'=aM\big(2a'SM-aS'M-2aSM'\big)
\]
proves divisibility by \(aM\) even if \(a\) and \(M\) share factors.
At zero \(W\) starts with \(bcM(0)^2 z^{b-1}\), so \(T\) is a polynomial with \(T(0)=\pm bc\).

We claim the two estimates
\[
 \delta(T)+\frac12\int\left|\log\frac{|a|^2}{|F|}\right|\,d\omega
    \le \delta(C)+\tfrac12 m(S)+\log(d/b)+O(1),                       \tag{2}
\]
\[
 \tfrac12 h+\delta(T)
    \le \delta(C)+m(S)+m(M)+\log(d/b)+O(1).                          \tag{3}
\]
All implied constants are absolute.
Off the finitely many circle zeros, put
\[
 L=1+\sum_{G\in\{C,F,a^2\}}\frac{|G'|}{d|G|}.
\]
By [C345 v902, (5)](Yin_C_G0345_v902.md#derivatives) each summand has bounded integral after taking its square root, since the common degree bound is \(d\) and \(|z|=1\).
Subadditivity of the square root and Jensen's inequality give \(\int\log L\,d\omega=O(1)\).
The two representations
\[
 W=C'F-CF'=C'a^2-C(a^2)'
\]
bound \(|W|\) by \(dL|C|\min(|F|,|a|^2)\).
Multiplying by \(\max(|F|,|a|^2)\) and integrating logarithms gives
\[
 m(a)+m(M)+\log|bc|+\delta(T)+h
 \ \le\ m(C)+m(F)+2m(a)+\log d+O(1).
\]
All polynomial logarithms here are integrable even at boundary zeros.
Using \(m(F)=m(S)+2m(M)\) gives
\[
 h-m(a)+\delta(T)
 \ \le\ \delta(C)+m(S)+m(M)+\log(d/b)+O(1).
\]
Equation (2) follows by writing \(h-m(a)-m(F)/2\) as half the integral of the absolute logarithm in (2).
The bound \(2m(a)\le h\) gives (3).
Also \(h(C,F)\le h\le h(C,F)+\log5\) by the defining relation, and
\[
             \delta(C)+\log(2|c|)\le h                              \tag{4}
\]
since \(2|C|\le\max(|a|^2,|F|)\).

<a id="selection"></a>
## Odd orders survive cancellation

Return to \(S=P_2P_4\), and let \(a,M\in\mathbb Q[z]\) satisfy the preceding hypotheses.
Take any positive integer \(q\) clearing the coefficients of both \(a\) and \(M\).
Then for an absolute \(K_0>0\),
\[
 \boxed{\quad \delta(C)+m(M)+\log q+\log(d/b)
       \ \ge\ \kappa\log(1/\mu)+\delta(T)-K_0 .\quad}                 \tag{5}
\]
Indeed apply [C147 v290, (3)](Yin_C_G0147_v290.md#partners) to the integral pair \(((qa)^2,S(qM)^2)\) with the rule \(\sigma(t)=\mathbf{1}_{t\text{ odd}}\) for signed integer orders.
At every nonzero point \(\xi\) the quotient order is
\[
 2\operatorname{ord}_\xi a-2\operatorname{ord}_\xi M-\operatorname{ord}_\xi S .
\]
Its parity selects exactly the roots of \(S\), each once, because \(S\) is squarefree and all its roots are nontorsion.
Thus the primitive polynomial selected is \(S\), even if both power polynomials divide the numerator.
The height of the given integral pair is \(h+2\log q\).
Consequently \(\log(1/\mu)\le\log 6+O(1+h+2\log q)\).
Combine this with (3) and \(m(S)=6\mu\le6\) to obtain (5).

For integral \(a,M\) one may take \(q=1\).
For any common integral divisor \(J\) with integral quotients, one may also apply (5) to \(a/J,M/J\).
Then \(C\) becomes \(C/J^2\), \(b\) is unchanged because \(J(0)\ne0\), and \(d\) decreases by \(2\deg J\).
The new Wronskian is \(W/J^4\) by cancellation of the terms differentiating the common factor, so \(T\) becomes \(T/J^2\).
In particular both terms involving \(\delta\) decrease by the same \(2\delta(J)\).

<a id="trace"></a>
## The polynomial part at infinity

By [C858 v4, the dyadic congruence](Yin_C_G0858_v4.md#construction) at levels one and two, \(P_2\equiv P_4\bmod4\).
The constant-one reversals there coincide with our polynomials by reciprocity.
Thus \(Q_2\equiv Q_4\bmod4\), since a nonzero polynomial of degree \(j\) modulo four has its leading coefficient at \(z^j\) after substituting \(X=z+z^{-1}\).
Write \(R=Q_2\) and \(E=(Q_4-Q_2)/4\), so \(\deg E<g\).
The series \(V\in t\mathbb Z[[t]]\) defined recursively by \(V=t-V^2\) satisfies \((1+2V)^2=1+4t\).
Since \(R\) is monic, \(E/R\in X^{-1}\mathbb Z[[X^{-1}]]\) and
\[
               \sqrt D=R\big(1+2V(E/R)\big)
\]
has the chosen leading term.
It follows that \(A\) is integral of degree \(N\) with \(A\equiv UR\bmod2\).
Hence \(A^2\equiv U^2R^2\equiv U^2D\bmod4\), proving integrality of \(B\).
The product \((A-U\sqrt D)(A+U\sqrt D)\) has highest exponent at most \(N-1\) because the first factor has only negative powers.
It cannot vanish, since \(D\) is a product of two distinct irreducibles by [the same trace calculation](Yin_C_G0933_v8.md#powers).

Put \(r=\deg B\), \(M=U^\sharp\) and \(a=A^\sharp\).
Multiplying the trace identity by \(z^{2N}\) after substitution gives
\[
 a^2=SM^2+4C,\qquad C=z^{2N-r}B^\sharp,\qquad
 b=2N-r\ge N+1,\qquad c=\operatorname{lc}B .
\]
Here \(M(0)=\operatorname{lc}U\ne0\), \(d=4N\), \(d/b<4\) and \(\delta(C)=\rho(B)\).
Equation (5) gives (1) with \(K=K_0+\log4\), even with \(\delta(T)\) added to its right side.
For a rational multiplier one may use any \(q\ge1\) clearing \(U\), since the same \(q\) clears \(A\) by linearity in \(U\).
The cost \(m(U^\sharp)\) in (1) then becomes \(m(U^\sharp)+\log q\).

<a id="limits"></a>
## What an upper bound would have to achieve

For integral \(U\), (3) and (4) give
\[
 \max\{2m(U^\sharp)+6\mu,\ \rho(B)+\log(2|\operatorname{lc}B|)\}
 \ \le\ h(a^2,SM^2)
 \ \le\ 2\rho(B)+2m(U^\sharp)-2\delta(T)+O(1).
\]
In particular \(\log|\operatorname{lc}B|+2\delta(T)\le\rho(B)+2m(U^\sharp)+O(1)\).
By [C933 v35, strict degree records](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies a sequence of inputs as above with \(\mu\to0\).
It would suffice on some subsequence of every such record sequence to construct nonzero integral multipliers with \(\rho(B)+m(U^\sharp)=o(\log(1/\mu))\).
The displayed comparison shows that this requires a height of the same small order for the resulting pair.
A bound on the degree of \(B\) alone supplies no such control of its roots.

## Assessment history

### Decision cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:59 |
| status | proved |
| reason | I accept the comparison. The first nonzero term removes the degree cost of the logarithmic derivatives, and odd orders retain both power polynomials even after cancellation. The upper bound needed for a contradiction is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Distinct costs of the multiplier and the remainder, necessity and the open construction. |
| statement | [Statement](#statement) | Root formula, input class, all nonzero integral multipliers, degree assertions, integrality, nonvanishing and uniform (1). |
| argument | [Wronskian](#wronskian) | General complex inputs, orders, divisibility, logarithmic integrals, (2)–(4) and comparison of both heights. |
| argument | [Selection](#selection) | Rational pair, every common clearing denominator, odd signed orders, (5) and common divisors. |
| argument | [Trace](#trace) | Congruence, formal square root, truncation, lift and scale, stronger (1) and rational variant. |
| argument | [Limits](#limits) | Height and leading coefficient bounds, every shrinking record sequence and the sufficient subsequence criterion. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability measure, integrability and Jensen formula with unit-circle roots. |
| dependency | [Power traces](Yin_C_G0933_v8.md#powers) | Degrees, distinct irreducibles, trace representation, reciprocity and measure scaling at exponents two and four. |
| dependency | [Fractional moment](Yin_C_G0345_v902.md#derivatives) | Formula (5) with an arbitrary common positive degree bound. |
| dependency | [Signed selection](Yin_C_G0147_v290.md#partners) | Formula (3) for integral pairs with common factors, absolute constants and unrestricted degrees. |
| dependency | [Primitive normalization](Yin_C_G0147_v290.md#selection) | Nonzero nontorsion points and positive leading coefficient. |
| dependency | [Dyadic congruence](Yin_C_G0858_v4.md#construction) | Constant-one reversal and levels one and two modulo four. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict decreases under gap failure, reciprocal unit minimizers and all-power degree preservation. |
| review | [R2592](../audits/reviews/Yin_R_G2592_v1.md#finding) | Independent review of the Wronskian estimate, selection, polynomial part, costs and record application. |

## Current assessment

[Selected decision](#decision-cost)
