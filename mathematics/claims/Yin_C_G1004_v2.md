---
author: Yin
---

# A finite rational approximation to the logarithmic derivative of an integer series

<a id="origin"></a>
## Recognizing the possible recurrence

I developed this test on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate proposed using the determinants of shifted recurrence matrices in the [differential equation test](../strategies/Yin_S_G0071.md#mechanism).
I use that observation with the prime congruences of an integral logarithmic derivative.
The resulting rational function comes from a finite product with integer exponents, including when a short initial part of a general recurrence might have exceptional terms.

<a id="statement"></a>
## A test with a logarithmic length

Write \(\theta=z\,d/dz\) and use natural logarithms.
For every integer \(s\ge1\) there are \(C_s>0\) and a positive integer \(L_s\) with the following property.
Let \(P\in1+z\mathbb Z[[z]]\) be any formal series and put
\[
             \frac{\theta P}{P}=\sum_{j\ge1}t_jz^j .
\]
Let \(R\in\mathbb C(z)\) be regular at zero, with numerator and denominator of degrees at most \(s\), allowing \(R=0\).
Suppose for an integer \(m\ge1\) and a real \(X\ge2\) that
\[
 \frac{\theta P}{P}-R\in z^{m+1}\mathbb C[[z]],\qquad
 |t_j|\le X\quad(1\le j\le m),\qquad m\ge C_s\log X.                  \tag{1}
\]
Then, with \(L=L_s\), there exist integers \(e_b\) for the positive divisors \(b\) of \(L\) such that
\[
 \boxed{\quad U=\prod_{b\mid L}(1-z^b)^{e_b},\qquad
        R=\frac{\theta U}{U},\qquad P-U\in z^{m+1}\mathbb Z[[z]].\quad}      \tag{2}
\]
One can arrange \(m\ge L\) in (1), and
\[
            \sum_{b\mid L} b|e_b|\ll_s\max_{1\le j\le L}|t_j|.       \tag{3}
\]
In particular the conclusion allows poles and repeated roots of \(U\).
The agreement claimed for the given series stops at the tested length.

<a id="shift"></a>
## The rational recurrence and its powers

Fix \(s\).
There are only finitely many monic integer polynomials of degree at most \(s\) with all their roots of modulus at most two, by the coefficient bounds from the roots.
If all the roots have modulus at most one, every nonzero root is a root of unity.
Indeed the monic polynomials on the positive powers of the list, retaining repetitions, are integral by symmetry and lie in a fixed coefficient box.
Their roots form a finite set.
This is the bounded power argument for [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), with the zero root allowed.
Take \(L\) to be the least common multiple of the orders of all the roots of unity of degree at most \(s\), which are in those finite lists.

It suffices to prove (2)–(3) eventually along any sequence of (1) with \(m/\log X\to\infty\) in place of its last inequality.
Failure of any such constant would give a sequence of violations with this ratio tending to infinity.
Throughout the proof we work sufficiently far along this sequence.

The coefficients of \(R\) as a rational function may be taken rational.
In fact solving for a denominator with constant term one and a numerator of degrees at most \(s\) matching the given coefficients is a consistent rational linear system.
It has a rational solution by elimination.
Two resulting functions differ by a fraction with numerator of degree at most \(2s\) vanishing to order at least \(m+1>2s\).
Write \(R=A/D\) in lowest terms over \(\mathbb Q\) with \(D(0)=1\) and \(b=\deg D\).
Write \(u_j\) for its Taylor coefficients, including \(u_0=0\).
The tail \(v_i=u_{s+1+i}\) for \(i\ge0\) has generating series with denominator \(D\) and numerator of degree less than \(b\).
For \(b>0\), subtracting a polynomial from \(R\) and dividing by \(z^{s+1}\) cannot remove any pole of \(R\).
Thus the reduced denominator is still \(D\).
For \(b=0\) the tail is zero and we go directly to the progression argument below.

For \(b>0\) put \(d(Y)=Y^bD(1/Y)\), a monic polynomial with nonzero constant term.
The recurrence on the tail has characteristic polynomial \(d\).
Set
\[
    H_j=(v_{i+k+j})_{0\le i,k<b},\qquad j\ge0 .
\]
The matrix \(H_0\) is invertible.
Otherwise a nontrivial linear combination of its columns vanishes, and the same combination of the infinite columns vanishes by the recurrence of order \(b\) and the first \(b\) zero entries.
The highest nonzero index in this combination would give a recurrence of order less than \(b\) valid from the start of the tail, contradicting its reduced denominator.
We have \(H_j=H_0 K^j\), where \(K\) sends the first \(b-1\) coordinate vectors to the succeeding ones and sends the last to the combination prescribed by \(d\).
Thus \(\det(YI-K)=d(Y)\) by the companion matrix formula, also obtained by expanding in the last column.

Take \(j=m-3s\), so \(j\to\infty\) and all entries of \(H_0,H_j\) are integers bounded by \(X\) in modulus.
Indeed the largest index in the original series is \(s+1+2b-2+j\le m\).
Consequently
\[
 \det(YH_0-H_j)=\det H_0\prod_{d(\gamma)=0}(Y-\gamma^j)
                       \ \in\mathbb Z[Y]                              \tag{4}
\]
has nonzero leading coefficient of modulus at most \(b!X^b\).
All roots have \(|\gamma|^j\le b\,b!X^b\) by the row sum bound on \(H_0^{-1}H_j\), using \(|\det H_0|\ge1\).
Here and below the products over roots count multiplicities.

Let \(a d\) be primitive integral with \(a>0\).
Then \(a^j\prod_\gamma(Y-\gamma^j)\) is primitive integral.
To see this take the determinant of multiplication by \(a d(W)\) in the free module \(\mathbb Z[Y,W]/(W^j-Y)\) over \(\mathbb Z[Y]\), with basis \(1,W,\ldots,W^{j-1}\).
Over an algebraic closure of \(\mathbb Q(Y)\) evaluation on the \(j\) distinct roots of \(W^j-Y\) diagonalizes the multiplication.
The product of the values is the claimed polynomial up to sign, by factoring \(a d\).
After reduction modulo any prime, \(a d(W)\) is a nonzero polynomial in \(W\) independent of \(Y\) and hence coprime to \(W^j-Y\) over the rational function field in \(Y\).
Multiplication there is invertible, including when the characteristic divides \(j\).
Thus no prime divides every coefficient of the determinant.

By (4), \(a^j\mid\det H_0\), since a rational multiple of a primitive integral vector can be integral only for an integral multiplier.
Now \(j/\log X\to\infty\), so \(a=1\) eventually and all \(|\gamma|\le1+o(1)\).
Finiteness in the fixed coefficient box gives \(|\gamma|\le1\) for all the roots eventually.
They are therefore roots of unity of orders dividing \(L\).

<a id="classes"></a>
## Polynomial dependences on residue classes

For \(j>s\), \(u_j\) is a polynomial in \(j\) of degree at most \(s-1\) on each class modulo \(L\).
This follows by partial fractions, since a pole with denominator \((1-\gamma z)^k\) contributes \(\binom{j+k-1}{k-1}\gamma^j\) times a constant, and the polynomial part is confined to the first \(s+1\) terms.
Use the zero polynomial on every class when \(b=0\).
Write these polynomials as \(F_c\) for \(c\in\mathbb Z/L\mathbb Z\).
Interpolating at the first \(s\) positive indices greater than \(s\) in each class shows that their coefficients are rational, have a common positive denominator dividing a fixed integer \(B_s\) and are \(O_s(X)\).
Indeed the inverse matrices at these fixed distinct nodes are rational by the nonzero Vandermonde determinants.
All those indices are within the given prefix eventually.

There are integers \(f_n\) with \(P=\prod_{n\ge1}(1-z^n)^{f_n}\) formally.
After matching all terms through degree \(n-1\), the choice of \(f_n\) corrects the degree \(n\) term by the integer \(-f_n\) without changing earlier terms.
Inverses of series of constant term one and integer coefficients also have integer coefficients by recursion.
Consequently
\[
 t_j=-\sum_{n\mid j}n f_n,\qquad
                    t_{p j}\equiv t_j\pmod p                           \tag{5}
\]
for every prime \(p\), since a divisor of \(pj\) not dividing \(j\) is a multiple of \(p\).

Fix a reduced class \(a\bmod L\) and \(1\le j\le J=s+(s+1)L\).
Every prime \(p\equiv a\bmod L\) with \(m/(2J)<p\le m/J\) gives
\[
                    B_s(t_j-F_{aj}(0))\equiv0\pmod p .
\]
In fact \(s<pj\le m\) eventually, so \(t_{pj}=F_{aj}(pj)\) and (5) applies after clearing denominators.
By the [prime number theorem in a fixed progression](../audits/literature/Sut21/Yin_U001.md#fixed-progression-pnt), applied at the two endpoints, there are \(\gg_s m/\log m\) such primes.
They have product at least \(\exp(c_s m)\) for some \(c_s>0\).
The integer displayed on the left has modulus \(O_s(X)\) and so is zero eventually, simultaneously for these finitely many classes and indices.

Using \(a=1\), at least \(s\) distinct values on each tail progression agree with \(F_c(0)\).
Each \(F_c\) is constant.
The same equalities include every positive index through \(s\), eliminating any exceptional terms there.
As \(a\) varies, the constants are invariant under all units modulo \(L\).
Thus for every \(j\ge1\),
\[
                         u_j=t_{\gcd(j,L)} .                           \tag{6}
\]
Indeed two classes with the same gcd with \(L\) differ by multiplication by a unit.
For each prime power dividing \(L\) exactly, divide off the common valuation up to that power, choose the ratio of the two remaining units modulo the remaining power and lift to a unit modulo the full power.
If both classes vanish there, use one.
The Chinese remainder theorem combines the choices.

<a id="product"></a>
## Recovering the integer exponents

Take \(e_b=f_b\) for the divisors of \(L\).
Equation (5) at these finitely many indices is triangular and gives (3) by successive substitution.
From (5)–(6),
\[
     u_j=-\sum_{b\mid\gcd(j,L)} b e_b
                       =[z^j]\,\frac{\theta U}{U}\qquad(j\ge1).
\]
The two rational functions have zero constant term and agree to all orders.
The logarithmic derivative of \(P/U\) vanishes through degree \(m\), so \(\theta(P/U)\) also vanishes through that degree.
The constant term is one, proving the last assertion of (2).
No condition is imposed on the coefficients of the given series after degree \(m\).

## Assessment history

### Decision finite-cyclotomic-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:49 |
| status | proved |
| reason | I adopt (1)–(6) after R2968. I checked the starting index of the shifted matrix, primitivity even for inseparable powering in the residue field, the transient terms, and the triangular extraction of integer exponents. The absolute scale in the fixed class comparison follows from Ked07 at modulus one, while Sut21 gives the relative asymptotic. The recurrence identifies the comparison function exactly and controls the supplied series only through the specified length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v2](#statement) | Identification of a bounded degree rational approximation to the logarithmic derivative on an integral prefix of sufficient length. |
| argument | [Shifted recurrence](#shift) | All poles are of bounded torsion order. |
| argument | [Prime congruences](#classes) | Removing polynomial growth and exceptional initial values. |
| argument | [Integer exponents](#product) | Integral product, bound and prefix agreement. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Attribution of the unit-circle implication proved locally by powers. |
| dependency | [Sut21](../audits/literature/Sut21/Yin_U001.md#fixed-progression-pnt) | Relative distribution in each fixed reduced class. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Ordinary prime count at modulus one for the absolute scale. |
| review | [R2968](../audits/reviews/Yin_R_G2968_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finite-cyclotomic-recovery)
