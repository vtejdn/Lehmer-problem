---
author: Yin
---

# Full-rank monomial substitutions and a Mahler gap for uniformly conditioned symmetrizers

Self-adjointness in a positive metric forces the spectral parameter \(z+z^{-1}\) to be real on the base torus.
This restricts which integer polynomials can divide a monomial substitution of the determinant.
We determine the minimum measure of the determinant for every such input of positive measure.
We also give a gap independent of the number of variables and the matrix size when the metric has bounded condition number.
The latter argument allows signed entries of spectral projections.

<a id="statement"></a>
## The determinant and the two assertions

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m(P)=\int\log|P|\), with natural logarithms and Haar probability on the torus of all independent variables.
The torus in zero variables is a point.
In one variable this is the logarithm of the absolute leading coefficient plus the sum of \(\log^+|\alpha|\) over all roots with multiplicities, with \(\log^+0=0\).

For \(r\ge0\), let \(X=(X_1,\ldots,X_r)\), \(\mathcal R=\mathbb Z[X_1^{\pm1},\ldots,X_r^{\pm1}]\) and \(\mathcal K=\mathbb Q(X)\).
The involution \(*\) inverts each variable and transposes matrices.
Take \(n\ge1\) and
\[
 A\in M_n(\mathcal R),\qquad H=H^*\in M_n(\mathcal K),\qquad
 HA=A^*H,\qquad H(x)>0\quad\text{for almost every }x\in\mathbb T^r.
\]
We require positivity where the entries are defined, up to a null set.
Following [C934 v3](Yin_C_G0934_v3.md#matrix), put
\[
 F(z,X)=\det\big((1+z^2)I_n-zA(X)\big).
\]
Here \(H\) may have arbitrary off-diagonal entries.
The variable \(z\) is independent of \(X\) in \(m(F)\).

<a id="transfer"></a>
### Which polynomials divide a full-rank substitution?

Let \(0\ne P\in\mathbb Z[t]\) have \(m(P)>0\).
Remove any initial power of \(t\) and choose the sign so the leading coefficient is positive.
We keep the name \(P\) for this polynomial.
Fix a substitution with coefficient one in each monomial,
\[
 z=t^aY^u,\qquad X_i=t^{b_i}Y^{D_i},\qquad
 M=\begin{pmatrix}a&u^{\mathsf T}\\ b&D\end{pmatrix}
       \in M_{r+1}(\mathbb Z),\qquad \det M\ne0.                    \tag{1}
\]
Here \(Y=(Y_1,\ldots,Y_r)\), \(Y^v=\prod_iY_i^{v_i}\), \(u,b\) are columns and \(D_i\) is row \(i\) of \(D\).
Empty matrices have determinant one.
Write \(F_M\) for the substitution in \(F\).

**First assertion.**
For this \(M\) there exists a determinant as above with
\(P(t)\mid F_M(t,Y)\) in \(\mathbb Z[t^{\pm1},Y_1^{\pm1},\ldots,Y_r^{\pm1}]\) if and only if all three conditions hold.

1. \(P\) is monic and \(P(0)=\pm1\).
2. \(u=0\), so \(q=|a|\ge1\).
3. For every root \(\alpha\) of \(P\) with \(|\alpha|\ne1\), one has \(\alpha^q\in\mathbb R\).

Under these conditions let \(R_q\) be the monic polynomial on the distinct numbers \(\beta=\alpha^{\pm q}\) with multiplicities
\[
 d_q(\beta)=\max\{\operatorname{mult}_P(\alpha):
                         \alpha^q=\beta\ \text{or}\ \alpha^{-q}=\beta\},
                                                               \tag{2}
\]
increased by one at each of \(1,-1\) where this maximum is odd.
Then \(R_q\in\mathbb Z[z]\), and for each admissible \(A,H\) the exact criterion and minimum are
\[
 P\mid F_M\ \Longleftrightarrow\ R_q\mid F\text{ in }\mathcal R[z],
 \qquad
 \min_{P\mid F_M}m(F)=m(R_q)\ge m(P).                             \tag{3}
\]
The minimum allows all matrix sizes and imposes no condition number bound.
It is attained by constant \(A\) and a positive definite integral \(H\).

If condition 1 holds, the possible \(q\) exist exactly when every \(\alpha/\bar\alpha\) for \(|\alpha|\ne1\) is a root of unity.
When these orders are finite, write \(q_0\) for their least common multiple.
Then the possible powers are exactly the positive multiples of \(q_0\), and the minimum over all full-rank substitutions is \(m(R_{q_0})\).
In particular, for a monic irreducible reciprocal \(P\) and a root \(\alpha\), at every admissible \(q\) the polynomial \(R_q\) is the minimal polynomial of \(\alpha^q\) and
\[
 m(R_q)=\frac{q}{[\mathbb Q(\alpha):\mathbb Q(\alpha^q)]}\,m(P).
                                                                    \tag{4}
\]

<a id="gap"></a>
### The bound in terms of the metric

**Second assertion.**
Suppose \(K\ge1\) and
\[
 \kappa(H(x))=\frac{\lambda_{\max}(H(x))}{\lambda_{\min}(H(x))}
                      \le K^2 \quad\text{almost everywhere}.
\]
Define
\[
 T=\lceil 10^4 K\rceil,\qquad J=\lceil16K^4\rceil,\qquad
 k=1+\lfloor e^{3T}\log(2J)\rfloor .
\]
Then
\[
             \boxed{\quad m(F)=0\quad\text{or}\quad
                         m(F)\ge\frac{\log 2}{8kJ}.\quad}           \tag{5}
\]
In particular, when \(0<m(F)<1\), every such symmetrizer satisfies
\[
 \operatorname*{ess\,sup}_{x\in\mathbb T^r}\sqrt{\kappa(H(x))}
                \ \ge\ \frac{\log(1/m(F))}{30020}.
\]
Thus on a sequence of positive independent measures tending to zero the essential suprema of the condition numbers must tend to infinity.

<a id="proof"></a>
## Spectral and measure identities used in both arguments

Write
\[
 g(\lambda)=
 \begin{cases}
 0,&|\lambda|\le2,\\
 \operatorname{arcosh}(|\lambda|/2),&|\lambda|>2
 \end{cases}
 \qquad(\lambda\in\mathbb R).
\]
At points of positivity \(H^{1/2}AH^{-1/2}\) is Hermitian by the metric identity.
We use the [Hermitian spectral resolution in Tro22, Notation, PDF p. 12](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) for positive square roots and orthogonal projections.
The eigenvalues of \(A(x)\) are real everywhere by continuity of the root multiset of the monic characteristic polynomial.
For this continuity one can use the [disjoint disks argument in C934 v3](Yin_C_G0934_v3.md#proof) with [Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
The full-measure set of positivity is dense.

List the eigenvalues \(\lambda_i(x)\) with algebraic multiplicity and define
\[
 G(x)=\max_i g(\lambda_i(x)),\qquad
 S(x)=\sum_{i=1}^n g(\lambda_i(x)).
\]
Both functions are continuous.
The factor \(z^2-\lambda z+1\) contributes \(g(\lambda)\) by the [one-variable root formula, Den09, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), including [zeros on the circle, Hay59, Part I, §1.2, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
We use [C934 v1, integrability in the scalar argument](Yin_C_G0934_v1.md#scalar) for integrability of the logarithm of a nonzero Laurent polynomial and nonnegativity of its measure for integral coefficients.
In particular the full determinant is monic in \(z\) with constant term one, and integrating its factorization first in \(z\) gives
\[
                 \int G(x)\,dx\ \le\ \int S(x)\,dx=m(F).             \tag{6}
\]
If a root \(z\) of a fibre has \(|z|\ne1\), then \(z\) is real since
\(\Im(z+z^{-1})=(|z|-|z|^{-1})\sin(\arg z)\).

Use the [trace Chebyshev polynomials of C934 v1](Yin_C_G0934_v1.md#scalar)
\[
 C_0(y)=2,\qquad C_1(y)=y,\qquad C_{j+1}(y)=yC_j(y)-C_{j-1}(y)\quad (j\ge1).
\]
Induction gives \(C_j(w+w^{-1})=w^j+w^{-j}\), the normalization \(C_j(y)=2T_j(y/2)\) of [DLMF 18.5.1](https://dlmf.nist.gov/18.5.E1).
Thus \(|C_j(\lambda)|\le2e^{jg(\lambda)}\), with \(|C_j(\lambda)|=2\cosh(jg(\lambda))\) for \(|\lambda|>2\).

<a id="ends"></a>
## The first assertion and the extreme coefficients

Suppose \(P\mid F_M\).
For a Laurent monomial in \(t,Y\) with exponent column \(v\), assign the weight \(v^{\mathsf T}w\) where \(w=M^{-1}(1,0,\ldots,0)^{\mathsf T}\).
The weight of a substituted monomial is its original \(z\)-exponent.
The extreme weight parts of \(F_M\) are therefore single monomials with coefficient one.
For any product, the two highest weight parts multiply to give its highest weight part, since the Laurent ring is a domain.
The lowest weight parts behave in the same way.
Consequently both extreme parts of \(P\) are units in the integral Laurent ring, hence signed monomials by [C934 v1, Laurent factorization](Yin_C_G0934_v1.md#identity).
If \(w_0=0\), the entire \(P\) is such a unit, contrary to \(m(P)>0\).
It follows that \(P\) is nonconstant with both end coefficients of modulus one and that
\[
                 0\ne w_0=\det D/\det M.
\]
In particular \(D\) is invertible over \(\mathbb Q\).

<a id="pure"></a>
### Why the trace variable must be a pure power

There is a root \(\alpha\) with \(|\alpha|>1\) by monicity and positive measure.
Choose \(l\in\mathbb C\) with \(e^l=\alpha\).
For every real column \(\theta\) of length \(r\), set \(t=\alpha\) and take the coordinatewise exponential
\[
 Y=\exp\big(D^{-1}(\mathrm i\theta-b l)\big).
\]
The substitution gives \(X=\exp(\mathrm i\theta)\) and
\[
 z=\exp\big((a-u^{\mathsf T}D^{-1}b)l+\mathrm i u^{\mathsf T}D^{-1}\theta\big).
\]
This is a root of \(F(\,\cdot\,,X)\) since \(P\mid F_M\).
Its modulus is different from one because \(a-u^{\mathsf T}D^{-1}b=\det M/\det D\ne0\).
The reality of this root for every \(\theta\) forces \(u^{\mathsf T}D^{-1}=0\), hence \(u=0\).
Repeating the construction of \(Y\) with each off-circle root \(\alpha\) gives a real number \(\alpha^a\), which proves condition 3 for either sign of \(a\).
These calculations also apply with empty \(Y,\theta\) when \(r=0\).

<a id="closure"></a>
### Coincident powers and reciprocal multiplicities

Assume conditions 1–3.
First we verify integrality in (2).
By [Gauss's lemma, Hun74, III.6.11–14, pp. 162–164](../literature/pdf/Hun74.pdf#page=188), each monic irreducible factor \(p\) of \(P\) over \(\mathbb Q\) is integral and has constant term \(\pm1\).
Let \(\alpha\) be a root of \(p\), write \(p_q\) for the minimal polynomial of \(\alpha^q\), and set \(e_p=[\mathbb Q(\alpha):\mathbb Q(\alpha^q)]\).
Multiplication by \(\alpha\) in the power basis of \(\mathbb Q(\alpha)\) has a unimodular integral companion matrix.
Its \(q\)-th power has characteristic polynomial
\[
             \prod_{p(\xi)=0}(z-\xi^q)=p_q(z)^{e_p}.                 \tag{7}
\]
Indeed evaluation at the distinct roots of \(p\) diagonalizes the multiplication matrix over \(\mathbb C\).
On the other hand, a basis over \(\mathbb Q(\alpha^q)\) splits multiplication by \(\alpha^q\) into \(e_p\) copies of multiplication on that field, each with characteristic polynomial \(p_q\).
Thus \(p_q\) is integral by the same factorization result and has constant term \(\pm1\).

Write \(P=\prod_p p^{m_p}\) and put \(p_q^\vee(z)=z^{\deg p_q}p_q(1/z)/p_q(0)\).
The monic least common multiple of the \(p_q^{m_p}\) and \((p_q^\vee)^{m_p}\) has precisely the maxima in (2), since each \(p_q\) has simple roots in characteristic zero.
It lies in \(\mathbb Z[z]\) by factorization into monic irreducibles.
Adding the required factors \(z-1\) or \(z+1\) gives \(R_q\).
The inverse pairs and even multiplicities at the fixed points of inversion make \(R_q\) reciprocal with constant term one and even degree \(2s\ge2\).

Now expand \(F(z,X)=\sum_\ell f_\ell(z)X^\ell\) on its finite base support.
With \(u=0\) the terms become \(t^{b^{\mathsf T}\ell}f_\ell(t^a)Y^{D^{\mathsf T}\ell}\), with distinct \(Y\)-exponents.
Thus \(P\mid F_M\) requires \(P\mid f_\ell(t^a)\) in \(\mathbb Z[t^{\pm1}]\) for every \(\ell\).
This coefficient test follows by reducing modulo the ideal generated by \(P(t)\) before expanding in \(Y\).
At a nonzero root \(\alpha\) substitution by \(t^a\) preserves the multiplicity at \(\alpha^a\), since \(a\alpha^{a-1}\ne0\).
Also \(f_\ell(z)=z^{2n}f_\ell(1/z)\) by the determinant formula.
Hence each such polynomial contains the full reciprocal multiplicities in (2).

The identity \(F=z^n\det((z+z^{-1})I_n-A)\) gives even multiplicities at both fixed points over the field \(\mathcal K\), since \(z+z^{-1}\mp2=(z\mp1)^2/z\).
A power of \(z\mp1\) dividing \(F\) over \(\mathcal K\) divides it in \(\mathcal R[z]\) by monic division, so the same power divides each \(f_\ell\).
This proves the parity correction.
Division by the monic \(R_q\) now has zero remainder in each \(f_\ell\).
Conversely, \(R_q\mid F\) implies \(P\mid F_M\), since \(R_q(t^a)\) contains every root of \(P\) with at least its full multiplicity.
Here and below divisibility from the root counts is integral after clearing negative powers and dividing by the monic divisor.
The monomial cleared is a Laurent unit.

<a id="realization"></a>
### Attaining the minimum

By the trace recurrence, the symmetric Laurent polynomial \(z^{-s}R_q(z)\) is a monic polynomial \(Q_q\in\mathbb Z[y]\) of degree \(s\) in \(y=z+z^{-1}\).
In fact the terms at \(j,-j\) for \(j>0\) combine into an integral multiple of \(C_j(y)\).
Every root of \(Q_q\) is real since each \(\beta\) in (2) is either real or on the circle and gives the trace \(\beta+\beta^{-1}\).
Every root of \(Q_q\) arises in this way by solving the corresponding reciprocal quadratic.

Use the [trace form construction in C227 v1](Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) separately for each monic irreducible factor \(p\) of \(Q_q\), repeating the block according to its multiplicity.
In \(E=\mathbb Q[y]/(p)\), write \(\eta\) for the class of \(y\) and \(d=\deg p\).
Take the integral multiplication matrix \(A_p\) of \(\eta\) and the matrix
\[
       (H_p)_{ij}=\operatorname{Tr}_{E/\mathbb Q}(\eta^{i+j}),
                        \qquad 0\le i,j<d .
\]
Each entry is the trace of an integral matrix power.
The trace pairing gives \(H_pA_p=A_p^{\mathsf T}H_p\).
For a real coefficient vector represented by \(v(y)\) of degree less than \(d\), its squared length is \(\sum_{p(\theta)=0}v(\theta)^2\) by evaluation.
This is positive for nonzero \(v\), since the \(d\) roots are real and distinct.
The direct sums therefore give the required \(A,H\) and
\[
                    F(z,X)=z^s Q_q(z+z^{-1})=R_q(z).
\]
Using separate blocks for repeated factors preserves positive definiteness.

For every other realization the complementary factor \(F/R_q\) is integral, so its measure is nonnegative.
Likewise \(P\mid R_q(t^q)\) and \(m(R_q(t^q))=m(R_q)\) by circle averaging.
These facts prove (3).
For each off-circle root \(\alpha\) the reality of \(\alpha^q\) is equivalent to \((\alpha/\bar\alpha)^q=1\).
Thus if admissible powers exist they are the positive multiples of \(q_0\).
For any \(j\ge1\) the determinant \(R_{jq_0}\) just constructed, evaluated at \(t^j\), contains \(R_{q_0}(t)\).
Indeed raising an inverse pair in (2) to the \(j\)-th power retains at least its required multiplicity, and each corrected fixed point maps to a fixed point with at least the same even multiplicity.
Substitution at nonzero points preserves these multiplicities.
Consequently \(m(R_{jq_0})\ge m(R_{q_0})\), proving the asserted minimum over substitutions.

If \(P\) is irreducible and reciprocal, (7) for \(p=P\) already includes inverses and has no root at either fixed point, since a root of unity would give \(m(P)=0\).
Thus \(R_q=p_q\).
Summing \(\log^+|\xi^q|=q\log^+|\xi|\) in (7) gives (4).
In particular \(e_p\le q\), also seen from the polynomial \(t^q-\alpha^q\) over \(\mathbb Q(\alpha^q)\).

<a id="limits-transfer"></a>
### Restrictions on the input and on the constructed lattice

For a degree-preserving input as in [C910 v16](Yin_C_G0910_v16.md#statement), even one nonreal off-circle conjugate prevents a transfer.
Its \(q\)-th power would coincide with that of its distinct conjugate under complex conjugation, contradicting (7) with \(e_p=1\).
The [torsion-class descent of C345 v61](Yin_C_G0345_v61.md#fibers) gives a separate reduction for irreducible reciprocal inputs with collisions.
It groups roots whose quotient is a root of unity, replaces each class by the product of its members and preserves total measure.
Whenever condition 3 holds, every off-circle class is stable under complex conjugation, so its product is real.
Conversely, suppose every off-circle class has real product.
Each such class and its conjugate have the same product and therefore coincide by that descent.
It follows that \(\alpha/\bar\alpha\) is a root of unity for every off-circle root, so a common power gives condition 3.

For example, \(P(t)=t^4-t^3+3t^2-t+1\) has no transfer of this kind.
Its traces solve \(y^2-y+1=0\), so every root is nonreal and off the circle.
Choose a root \(\alpha\) of modulus greater than one, and put \(R=|\alpha|^2+|\alpha|^{-2}\) and \(B=\alpha/\bar\alpha+\bar\alpha/\alpha\).
Expansion gives \(R+B=y\bar y=1\) and \(RB=y^2+\bar y^2-4=-5\) for \(y=\alpha+\alpha^{-1}\).
Thus \(B\) and \(R>2\) are the two conjugate roots of \(x^2-x-5\), whose discriminant is \(21\).
A real \(\alpha^q\) would give \(C_q(B)=2\), hence \(C_q(R)=2\), impossible for \(R>2\).

The trace metric above also has a specific length cost.
In a block of degree \(d\), any nonzero integral vector has squared length at least \(d\).
Indeed the product of its squared values at the roots is the square of the nonzero integer determinant of multiplication by \(v(\eta)\).
The arithmetic mean of those squares is at least their geometric mean.
Equality is attained by \(v=1\), which has nonzero projection on every eigenspace of the block.
For irreducible reciprocal \(P\), irreducibility of \(R_q\) forces \(Q_q\) irreducible, since any proper factorization would lift to one of \(R_q\).
The minimum squared length in this construction is then \(s\), also when restricted to integral vectors having nonzero projection on an expanding eigenspace.
It concerns the indicated integral trace form.
A scalar rescaling of a rational metric can change every length while preserving self-adjointness and condition number.

<a id="finite"></a>
## A uniform bound for the largest rate of a constant integer matrix

We first prove the finite-dimensional estimate needed for (5).
Let \(A\) now be any integer matrix with a positive definite Hermitian symmetrizer \(H\) of condition number at most \(K^2\).
The entries of this metric need not be rational.
Taking its entrywise real part preserves the identity with the real matrix \(A\) and the eigenvalue bounds on real vectors, so we may use a real symmetric metric.
Put \(g_*=\max_\lambda g(\lambda)\) over the eigenvalues of \(A\).
With the same \(T\) as in (5), we claim
\[
                   g_*>0\quad\Longrightarrow\quad
                   2g_*>e^{-3T}.                                   \tag{8}
\]

The difficulty is that the expanding coefficients of a matrix entry can have either sign.
We use integrality of a whole row at a sequence of times to force one entry to have a large second derivative.
The resulting exponential sum contradicts integrality of that entry at the same times.

<a id="decomposition"></a>
### Expansion and the bounded part

Suppose \(0<h=2g_*\le e^{-3T}\).
Set \(W=2K\), \(D_0=10T\), and \(L=10D_0^3\).
We will use
\[
 W\le T,\qquad L\le T^4,\qquad 2\pi W\le T/500,\qquad
 T^{20}\le e^{T/50}.                                                \tag{9}
\]
Indeed \(T\ge10^4 K\ge10^4\), \(4\pi<16\), and \(20\log T\le T/50\) holds at \(10^4\) and persists by differentiation.

Let \(U\) be an orthogonal eigenbasis matrix for \(H^{1/2}AH^{-1/2}\), using the [real spectral theorem in Bin22, §§1–2, pp. 1, 3–4](../audits/literature/Bin22/Yin_U001.md#bin22-u001).
For \(V=H^{-1/2}U\) one has \(\|V\|_2\|V^{-1}\|_2\le K\) in the Euclidean operator norm.
For each distinct eigenvalue let \(E_\lambda=V P_\lambda V^{-1}\), with \(P_\lambda\) the corresponding diagonal coordinate projection.
For every \(i,j\),
\[
 \sum_\lambda |(E_\lambda)_{ij}|
 \le\sum_l |V_{il}|\,|(V^{-1})_{lj}|\le K, \qquad
 \left\|\sum_\lambda c_\lambda E_\lambda\right\|_2
                    \le K\max_\lambda|c_\lambda|.                   \tag{10}
\]
The first bound uses Cauchy–Schwarz on the row and column, and the second uses diagonalization.

For \(|\lambda|>2\) put \(a_\lambda=g(\lambda)/g_*\in(0,1]\).
For \(|\lambda|\le2\) write \(\lambda=2\cos\theta_\lambda\) with \(0\le\theta_\lambda\le\pi\).
For \(s\in[0,T]\) and integers \(m\ge0\) define
\[
 \begin{aligned}
 B(s)&=\sum_{|\lambda|>2}(2\cosh(a_\lambda s)-2)E_\lambda,\\
 N_m&=2\sum_{|\lambda|>2}E_\lambda+
                2\sum_{|\lambda|\le2}\cos(2m\theta_\lambda)E_\lambda .
 \end{aligned}
\]
Even indices remove both exterior signs, giving
\[
 Z_m=C_{2m}(A)=B(mh)+N_m\in M_n(\mathbb Z)
                  \quad(0\le mh\le T),\qquad \|N_m\|_2\le W.         \tag{11}
\]
For every fixed entry we have a finite representation
\[
                  (N_m)_{ij}=\sum_\nu c_\nu e^{2\pi\mathrm i m t_\nu},
                    \qquad t_\nu\in\mathbb R,\qquad
                         \sum_\nu|c_\nu|\le W.                       \tag{12}
\]
Indeed each cosine supplies two exponentials and the constant part has frequency zero, so (10) gives the bound even at coincident frequencies.

<a id="derivatives"></a>
### Derivative bounds in terms of actual entry sizes

For any entry \(f\) of \(B\), let \(\|\cdot\|_\infty\) denote the supremum on \([0,T]\).
For \(v=f\) and \(v=f''\) we have
\[
             \|v\|_\infty\le W e^T,\qquad
             \|v'\|_\infty\le L(1+\|v\|_\infty).                     \tag{13}
\]
The first inequality follows from (10).
For the second, the nonconstant exponential terms of \(v\) have real exponents of modulus at most one with sum of absolute coefficients at most \(W\).
This bound also counts the exponential terms with exponent \(-a_\lambda\).
Write \(p\) for the Taylor polynomial through degree \(D_0\) at zero.
The exponential series gives
\[
 \max(\|v-p\|_\infty,\|v'-p'\|_\infty)
          \le W e^T T^{D_0}/D_0!<1.
\]
For the value estimate the tail starts one term later than for the derivative and \(T/(D_0+1)<1\).
Integrating \(\log x\) from \(1\) to \(D_0\) gives \(D_0!\ge(D_0/e)^{D_0}\), so the bound is at most \(W e^T(e/10)^{10T}<1\).

As in [C917 v18, the polynomial derivative estimate](Yin_C_G0917_v18.md#curvature), write \(p(T(1+\cos u)/2)\) as a cosine polynomial.
Its coefficients are at most \(2\|p\|_\infty\) in modulus by orthogonality.
Differentiating and using \(|\sin(ju)|\le j|\sin u|\) gives
\[
 \|p'\|_\infty\le\frac4T\sum_{j=1}^{D_0}j^2\|p\|_\infty
                      \le\frac{4D_0^3}{T}\|p\|_\infty
\]
by continuity also at the endpoints.
The Taylor errors now give (13).

<a id="row"></a>
### Many nonzero entries require time away from integers

Let \(M_0=\max_{i,j}\|B_{ij}\|_\infty\), \(D_1=L(1+M_0)\), and \(m_0=\lfloor T/h\rfloor\).
By (9) and (13),
\[
                   hD_1\le 2T^5e^{-2T}<1/8.
\]
The spectral radius of \(Z_{m_0}\) is at least \(2\cosh(m_0h)\ge e^{T-1}\), using an eigenvalue at rate \(g_*\) and \(m_0h\ge T-h\).
Take a component of largest modulus in an eigenvector at the spectral radius.
The absolute sum of the corresponding row \(i\) is at least this radius.
Its entries are integers, so
\[
                  \sum_j |(Z_{m_0})_{ij}|^2\ge e^{T-1}.             \tag{14}
\]

Let \(\mathcal J\) be the set of \(j\) with \(|B_{ij}(m_0h)|\ge1/2\).
For each such \(j\), start at \(B_{ij}(0)=0\), take the first time its modulus reaches \(1/2\), and take the last time before that at which its modulus equals \(1/4\).
The intervening closed interval has length at least \(1/(4D_1)\) by (13).
Throughout it the distance of the real entry to the integers is at least \(1/4\).
There are at least \(1/(4hD_1)-1\ge1/(8hD_1)\) sample points \(mh\) in this interval.
At each one (11) gives \(|(N_m)_{ij}|\ge1/4\).
Summing the squared entries over the entire row and all samples yields
\[
       \frac{\#\mathcal J}{128hD_1}
          \le\sum_{m=0}^{m_0}\sum_j|(N_m)_{ij}|^2
          \le(m_0+1)W^2\le\frac{2T}{h}W^2.
\]
For \(j\notin\mathcal J\), any nonzero integer entry of \(Z_{m_0}\) has modulus at least one, so
\(|(Z_{m_0})_{ij}|\le2|(N_{m_0})_{ij}|\), also true for a zero entry.
On \(\mathcal J\) use \(|(Z_{m_0})_{ij}|^2\le 2M_0^2+2|(N_{m_0})_{ij}|^2\).
Combining these estimates with (14) gives
\[
            e^{T-1}\le4W^2+512W^2 T L(1+M_0)M_0^2.                 \tag{15}
\]
In particular \(M_0>e^{T/4}\).
Otherwise the right side is at most \((4T^2+1024T^7)e^{3T/4}\le T^{20}e^{3T/4}<e^{T-1}\) by (9).

<a id="curvature"></a>
### A large second derivative on a common interval

Choose \(f=B_{ij}\) attaining \(M_0\) and put \(U_2=\|f''\|_\infty\).
Since \(f(0)=f'(0)=0\), integrating twice gives
\[
             W e^T\ge U_2\ge 2M_0/T^2>2e^{T/4}/T^2>1.               \tag{16}
\]
At a point where \(|f''|=U_2\), take a one-sided interval of length \(1/(4L)\) inside \([0,T]\).
By (13), the variation from the value at that point is at most \((1+U_2)/4\le U_2/2\).
Thus \(f''\) keeps its sign and \(U_2/2\le |f''|\le U_2\) there.

Let \(I\) be the consecutive integers \(m\) whose samples \(mh\) lie in this interval and put \(R=\# I\).
Then \(R\ge1/(4Lh)-1\ge1/(8Lh)\).
Write \(\mathrm e(x)=\exp(2\pi\mathrm i x)\) and \(\epsilon=h\sqrt{U_2}\).
By (9), (16) and \(h\le e^{-3T}\),
\[
                   0<\epsilon<1/4,\qquad ThU_2<1/4 .
\]
For any real \(\tau\), consider the phase \(p_m=f(mh)+m\tau\) on \(I\).
Its increments \(d_m=p_{m+1}-p_m\), omitting the last index of \(I\), are monotone.
For consecutive increments, \(|d_{m+1}-d_m|\) lies in \([\epsilon^2/2,\epsilon^2]\), since
\[
 d_{m+1}-d_m=\int_0^h\int_0^h f''(mh+s+t)\,ds\,dt.
\]
Their entire range has length at most \(ThU_2<1/4\), since there are at most \(T/h\) differences.
At most one integer lies within \(\epsilon\) of this range.
At most \(1+4/\epsilon\) increments are within \(\epsilon\) of an integer by their minimum spacing.
The remaining indices form at most two consecutive blocks, each with increments in one interval \([l+\epsilon,l+1-\epsilon]\) for an integer \(l\).
Indeed a step of size at most \(\epsilon^2\) cannot jump over the excluded interval of length \(2\epsilon\) at an integer.

For a block, put \(b_m=\mathrm e(p_m)\) and use
\[
                   b_m=\frac{b_{m+1}-b_m}{\mathrm e(d_m)-1}.
\]
The reciprocal denominator has modulus at most \(1/(4\epsilon)\) since \(2\sin(\pi\epsilon)\ge4\epsilon\).
Its real part is \(-1/2\) and its imaginary part is \(-\tfrac12\cot(\pi d_m)\), monotone on the block.
Its total variation is therefore at most \(1/(2\epsilon)\).
Summation by parts, including both endpoints, gives a block sum of modulus at most \(1/\epsilon\).
Adding the excluded terms and the last index of \(I\) gives a bound \(2+6/\epsilon\le8/\epsilon\).
In particular
\[
 \sup_{\tau\in\mathbb R}\frac1R
     \left|\sum_{m\in I}\mathrm e(f(mh)+m\tau)\right|
                       \le\frac{64 L}{\sqrt{U_2}}.                   \tag{17}
\]

<a id="integer"></a>
### Applying the integer constraint to this entry

We use the [exponential series argument of C917 v221](Yin_C_G0917_v221.md#curvature) for the possibly signed coefficients in (12).
The sequence \(\mathrm e((N_m)_{ij})\) is an absolutely convergent linear combination of \(\mathrm e(m\tau)\) with sum of absolute coefficients at most \(e^{2\pi W}\).
Indeed the term of order \(l\) in the exponential series uses products of \(l\) exponentials in (12) and costs at most \((2\pi W)^l/l!\), including the constant one for \(l=0\).
By (11), \(\mathrm e(f(mh))\mathrm e((N_m)_{ij})=1\) for every \(m\in I\).
Averaging and applying (17) to every term gives
\[
 1\le e^{2\pi W}\frac{64L}{\sqrt{U_2}}
   \le 64LT\,e^{2\pi W-T/8}
   \le \exp\big(T/50+T/500-T/8\big)<1
\]
by (9), (16) and \(64LT\le T^{20}\).
This contradiction proves (8).

<a id="compression"></a>
## Passing from a small logarithmic integral to an integer coefficient bound

We use [C345 v617, (1)](Yin_C_G0345_v617.md#statement) on the [occupied coefficients](Yin_C_G0345_v617.md#compression) of a polynomial in one variable.
For an integral polynomial \(p\ne0\), a real number \(C\ge1\) and the first \(l\) nonzero coefficients \(a_1,\ldots,a_l\) in order of exponent, it gives
\[
 \sum_{j=1}^l|a_j|^2
       \le C^2\exp\left(2l\int_{\mathbb T}\log^+(|p|/C)\right).
                                                                    \tag{18}
\]
There are no interior poles.
Suppose \(J\ge C^2\) is an integer and \(Q\in\mathcal R\).
We claim
\[
 \int_{\mathbb T^r}\log^+(|Q|/C)<\frac{\log 2}{4J}
       \quad\Longrightarrow\quad
                     \sum_v |[X^v]Q|^2<2J.                          \tag{19}
\]
The assertion is immediate for \(Q=0\).
For \(r=0\) apply (18) to the constant polynomial.
Otherwise for an integer \(N\ge2\) specialize
\[
                  X=(t,t^N,\ldots,t^{N^{r-1}}).
\]
Distinct exponents of \(Q\) remain distinct for large \(N\), since each difference gives a nonzero polynomial in \(N\).
The integral of any continuous function on the base torus under this substitution converges to its Haar integral.
In angular coordinates \(t=\mathrm e(x)\), partition \([0,1)\) into \(N^r\) intervals of length \(N^{-r}\).
The first \(r\) digits of \(x\) in base \(N\) determine the successive first digits of \(x,Nx,\ldots,N^{r-1}x\) modulo one.
Thus the intervals map one per box into the \(N^r\) boxes of side \(1/N\), ignoring the finitely many endpoints.
Each interval and its box have the same probability.
The integration error is bounded by the maximum oscillation on these boxes, which tends to zero by uniform continuity for each fixed \(r\).

Apply this to the continuous function \(\log^+(|Q|/C)\), with value zero at a zero of \(Q\).
After specialization multiply by a monomial to make a polynomial \(p\), preserving its circle modulus and the coefficient list up to ordering.
Choose \(N\) large enough for separation and for the strict inequality in (19) to hold for \(p\).
If \(p\) has at least \(2J\) nonzero coefficients, their first \(2J\) have squared sum at least \(2J\) by integrality, contradicting (18) with \(l=2J\).
Otherwise take all its nonzero coefficients in (18), giving a squared sum less than \(2J\).
This proves (19) without a bound on the number, positions or span of the exponents.

<a id="columns"></a>
## Bounding the spectrum on every fibre

Assume \(0<m(F)<\log 2/(8kJ)\) in the second assertion.
Put \(B_k=C_k(A)\in M_n(\mathcal R)\).
By similarity to the Hermitian matrix at regular points of positivity with the stated condition number bound,
\[
                 \|B_k(x)\|_2\le2K e^{kG(x)}\quad\text{almost everywhere}.
\]
For each column \(i\) take the integral Laurent polynomial
\[
           Q_i=\sum_j (B_k)_{ji}^*(B_k)_{ji}.
\]
At torus points this is the squared Euclidean norm of that column, so with \(C=4K^2\) and \(J=\lceil C^2\rceil\) we obtain from (6)
\[
 \int\log^+(|Q_i|/C)\le2k\int G\le2k\,m(F)<\frac{\log 2}{4J}.         \tag{20}
\]
This estimate allows large rates on sets of small measure.
The conclusion of (19) bounds the constant coefficient of \(Q_i\) by \(\sqrt{2J}\).
Write \((B_k)_{ji}=\sum_v b_{ji,v}X^v\).
Orthogonality of monomials and integrality give
\[
 \sum_{j,v}|b_{ji,v}|
 \le\sum_{j,v}|b_{ji,v}|^2
       =[X^0]Q_i<\sqrt{2J}.
\]
Thus every absolute column sum of \(B_k(x)\) is bounded by \(\sqrt{2J}\) at every \(x\).
Applying this bound to the vector \(1\)-norm of an eigenvector shows that each eigenvalue \(C_k(\lambda)\) has modulus at most \(\sqrt{2J}\).
For \(|\lambda|>2\) this modulus is at least \(e^{kg(\lambda)}\), whence
\[
              G(x)\le\frac{\log(2J)}{2k}<\tfrac12 e^{-3T}
                                    \qquad(x\in\mathbb T^r).        \tag{21}
\]

<a id="tori"></a>
### Finite translation matrices and exceptional points of the metric

At every \(x\) there is a positive Hermitian symmetrizer \(H_x\) of \(A(x)\) with \(I_n\le H_x\le K^2 I_n\).
On the full-measure set in the hypothesis, divide \(H(x)\) by its smallest eigenvalue.
At any other point take a sequence from that set converging to the point and a convergent subsequence of the normalized matrices in the indicated compact interval.
Continuity of \(A\) passes the identity to the limit.
No continuity of this choice of \(H_x\) is needed.

Since \(m(F)>0\), (6) and continuity give a nonempty open set where \(G>0\).
By approximation of the angles by rationals, it contains a point whose coordinates are all \(m\)-th roots of unity for some integer \(m\ge1\).
Take \(m=1\) if \(r=0\).
Use the [finite translation construction of C934 v1](Yin_C_G0934_v1.md#radius).
Writing \(A=\sum_v A_vX^v\), act on functions on \((\mathbb Z/m\mathbb Z)^r\) with values in \(\mathbb C^n\) by
\[
                  (\mathcal A f)(b)=\sum_v A_v f(b+v).
\]
This has an integer matrix in the point basis with the usual coordinate vectors.
For each \(x\) with \(x_i^m=1\) the functions \(b\mapsto x^b u\) carry the block \(A(x)\).
The characters, normalized by \(m^{-r/2}\), form an orthonormal basis by geometric summation.
Transporting the direct sum of \(H_x\) over these blocks by the unitary change of basis gives a Hermitian symmetrizer of \(\mathcal A\) between the identity and \(K^2\) times the identity.
The largest rate of \(\mathcal A\) is the maximum of \(G\) over this finite grid.
This maximum is positive and violates (8) by (21).
This proves (5).

For the stated necessary bound take \(K\) equal to the essential supremum of \(\sqrt{\kappa(H)}\), the infinite case being immediate.
We have \(J\le17K^4\) and \(k\le2e^{3T}\log(2J)\le4Je^{3T}\).
Using \(\log 2>1/2\) gives \(8kJ/\log 2\le 64\cdot17^2 K^8 e^{3T}\).
Since \(64\cdot17^2<2^{15}\), \(T\le10^4K+1\) and \(\log K\le K-1\), the logarithm of this upper bound is at most \(15+8(K-1)+30000K+3\le30020K\).
Apply (5) to conclude.

<a id="scope"></a>
## Consequences for the original polynomial

The first assertion tests divisibility by the entire input under (1), with the original leading coefficient, multiplicities and content accounted for.
The second uses integral entries of the whole matrix at all even trace powers in (11), and measures the entire determinant.
Neither argument assumes that a deficient list of power sums or evaluations certifies integrality of a polynomial, an issue addressed by [C910 v16](Yin_C_G0910_v16.md#filters).
The full-rank condition in (1) excludes the [one-dimensional specialization of C934 v2](Yin_C_G0934_v2.md#polynomial), which identifies a trace variable with a power of a base variable.
That construction gives a different comparison between the two measures.

For a shrinking sequence in the [unrestricted contract](../tasks/Yin_T_G0002_v1.md#contract), a representation with positive independent measures tending to zero and uniformly bounded condition numbers would contradict (5).
The classification does not supply such representations.
Even at the minimum in (3) the trace metric can have large vector lengths and there is no bound here on its condition number.
The example above rules out a universal full-rank divisibility construction, leaving the unrestricted alternatives open.

<a id="sources"></a>
## Project proof and source scope

2026-12-15T17:59 UTC.
This proof draft was developed by the assigned research agent for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [independent-variable determinant question](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [Hermitian argument of C934 v1](Yin_C_G0934_v1.md#columns) controls columns in the original metric, and [C934 v3](Yin_C_G0934_v3.md#opposite) uses products of opposite entries under a diagonal change of metric.
Here (15) uses the integer entries of an entire row to handle signed projections under a general bounded change of metric.
The argument for (3) separates the exact full-rank substitution question from the estimate on independent variables.

The direct inputs are linked at the steps where they apply.
In particular (18) uses the polynomial case of [C345 v617](Yin_C_G0345_v617.md#decision-occupied-coefficients-reviewed), with its [fixed review](../audits/reviews/Yin_R_G0562_v754.md#finding).
The extension (19) only takes limits of continuous functions.
The bound of [C345 v156](Yin_C_G0345_v156.md#statement) depends on the width \(2n\) in the monic variable, whereas (5) allows \(n\) to grow at fixed \(K\).

For (13) and (17) the proof adapts the [Taylor and difference arguments in C917 v18](Yin_C_G0917_v18.md#curvature) and the [twisted sums in C917 v221](Yin_C_G0917_v221.md#curvature).
The sharper polynomial derivative bound in [Sha04, §1.1, pp. 1–2 of the linked text](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf#page=1) and the second derivative estimate in [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) are comparisons and attribution, using the [source checks in R1501](../audits/reviews/Yin_R_G1501_v1.md#finding).
The phase used here has second derivative between \(\epsilon^2/2\) and \(\epsilon^2\) in absolute value after scaling and adding the linear twist.
All constants needed here were derived above.
For the Chebyshev normalization we reuse the [DLMF check in C43 v2](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope).
For the spectral resolution, factorization and measure inputs we use the cited statements and [the source checks in R1934](../audits/reviews/Yin_R_G1934_v1.md#finding) at their indicated scopes, including [Tao11, Theorem 1.7.15, pp. 200–201](../literature/pdf/Tao11--author-preliminary.pdf#page=216) for integration of the nonnegative parts in the Laurent integrability argument.
The earlier source inspections are reused without a new audit of the external proofs.

## Assessment history

### Decision full-rank-and-conditioning

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:16 |
| status | proved |
| reason | Surjectivity of the monomial maps forces the expanding roots to come from a pure power in the trace coordinate. The real matrix estimate and finite torus operators give a separate gap at bounded condition number. The existence of such metrics for unrestricted inputs is neither assumed nor deduced. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common hypotheses](#statement) | The full [monomial substitution criterion](#transfer), all multiplicities and minima, and [the explicit metric bound](#gap) with its quantitative consequence. |
| argument | [Full-rank substitution](#transfer) | Fixed map (1), normalization, all three conditions, repeated roots, (2)–(4), attainment and allowed powers. |
| argument | [Metric bound](#gap) | All finite \(K\ge1\), rounding, (5), essential supremum and necessary divergence. |
| argument | [Shared identities](#proof) | Reality through collisions and singularities, Haar integration, (6), quadratic roots and all trace powers. |
| argument | [Extreme terms](#ends) | Weight, Laurent units, scalar content, cofactor and invertibility of the base block. |
| argument | [Trace monomial](#pure) | Phase variation for an exterior root, every off-circle root, both exponent signs and empty base. |
| argument | [Reciprocal multiplicities](#closure) | Equation (7), integral least common multiple, coefficient separation, fixed points and both divisibility directions. |
| argument | [Minimum](#realization) | Trace polynomial, repeated blocks, complementary factors, powers of the least exponent and field degree. |
| argument | [Representation limits](#limits-transfer) | Degree preservation, torsion classes, quartic obstruction, minimum squared length and scaling. |
| argument | [Finite matrix](#finite) | Hermitian to real metric with unchanged bounds and strict conclusion (8). |
| argument | [Projected entries](#decomposition) | Constants (9), grouped projections, signs, even indices, operator and frequency bounds (10)–(12). |
| argument | [Actual entry sizes](#derivatives) | Both Taylor tails, cosine coefficients, endpoints and (13) for the entry and its second derivative. |
| argument | [Sample count](#row) | Real crossing intervals, sampled pairs, row energy, terminal split and (14)–(15) uniformly in dimension. |
| argument | [Twisted sums](#curvature) | Both curvature signs, sample endpoints, second differences, bad increments, variation and (16)–(17). |
| argument | [Integer constraint](#integer) | Absolute coefficient sum, finite averaging, contradiction and strict endpoint in (8). |
| argument | [Coefficient estimate](#compression) | Polynomial input (18), exponent separation, digit boxes, continuous limit, zero cases and strict (19). |
| argument | [Every fibre](#columns) | Squared column norms, constant coefficients, integrality, induced norm and strict cutoff in (20)–(21). |
| argument | [Finite grid](#tori) | Exceptional metrics, positive rate, full grid decomposition, integer matrix, (5) and the constant 30020. |
| argument | [Unrestricted question](#scope) | Whole arithmetic input, rank restriction, fixed condition bound, exact failure of transfer and remaining alternatives. |
| argument | [Provenance and sources](#sources) | Actual uses of previous arguments, independent evidence, methods and comparisons at the listed scopes. |
| dependency | [Laurent integrability](Yin_C_G0934_v1.md#scalar) | Null sets, positive and negative parts, integral nonnegativity and trace recurrence only. |
| dependency | [Laurent units](Yin_C_G0934_v1.md#identity) | Factorization and units after inverting variables. |
| dependency | [Hermitian columns](Yin_C_G0934_v1.md#columns) | Earlier squared-column argument in the original metric as comparison. |
| dependency | [Translations](Yin_C_G0934_v1.md#radius) | Product group and Fourier blocks only, with the metric checked separately here. |
| dependency | [Root continuity](Yin_C_G0934_v3.md#proof) | Strict comparison on disjoint circles and preservation of counts. |
| dependency | [Trace pairing](Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) | Power basis, integral Gram matrix, positivity and transpose identity only. |
| dependency | [C345 v617 estimate](Yin_C_G0345_v617.md#statement) | Equation (1) for a nonzero integral polynomial and real \(C\ge1\). |
| dependency | [Occupied positions](Yin_C_G0345_v617.md#compression) | Bounded analytic factors, triangular contraction, determinant and coefficient energy. |
| dependency | [C917 v18 method](Yin_C_G0917_v18.md#curvature) | Taylor truncation, cosine derivative estimate and twisted second differences only. |
| dependency | [C917 v221 method](Yin_C_G0917_v221.md#curvature) | Monotone blocks and exponential series only, without invoking positivity for signed entries. |
| dependency | [C43 v2 attribution](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Recorded primary DLMF 18.5.1 normalization only. |
| dependency | [C345 v608 multiplier](Yin_C_G0345_v608.md#compression) | Continuous boundary majorant, maximum principle and norm bound on inner circles. |
| dependency | [C345 v613 limit](Yin_C_G0345_v613.md#boundary) | Scope of radial domination in the rational argument, unnecessary for a polynomial. |
| dependency | [C345 v617 decision](Yin_C_G0345_v617.md#decision-occupied-coefficients-reviewed) | Selection of the occupied coefficient bound and R562 v754. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, Haar probability, monomials, total root formula and circle zeros. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered Jensen after removing zero roots, including integrable boundary zeros. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict disk comparison with multiplicity. |
| dependency | [Bin22](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, pp. 1, 3–4, finite real orthonormal diagonalization and quadratic form bounds. |
| dependency | [ABR01](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, disk kernel, positivity and mass for the continuous majorant. |
| dependency | [Disk maximum principle](../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52, pp. 88–89, holomorphic factors on smaller disks, constants immediate. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, primitive factorization, monic factors over the rationals and integral coefficients. |
| dependency | [Polynomial rings](../literature/pdf/Hun74.pdf#page=190) | III.6.14, unique factorization before Laurent localization. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative Borel parts on finite product spaces. |
| support | [Polynomial specialization](Yin_C_G0934_v2.md#polynomial) | Two variables identified on one circle, outside (1). |
| support | [Reciprocal determinant](Yin_C_G0934_v3.md#matrix) | Definition and distinction from diagonal metric normality. |
| support | [Opposite products](Yin_C_G0934_v3.md#opposite) | Cancellation under diagonal similarity as comparison only. |
| support | [C910 v16 inputs](Yin_C_G0910_v16.md#statement) | Irreducible monic reciprocal polynomial with degree preserved by all positive powers. |
| support | [Derived observations](Yin_C_G0910_v16.md#filters) | Scope for subsequent functions of the same observations, for comparison only. |
| support | [Class products](Yin_C_G0345_v61.md#fibers) | Common size, distinguishing products, conjugation, inversion and exact measure. |
| support | [C345 v156 comparison](Yin_C_G0345_v156.md#statement) | Dependence of the monic bound on width, here twice the matrix size. |
| support | [R1934](../audits/reviews/Yin_R_G1934_v1.md#finding) | Independent v3 disk argument and primary Tro22, Hun74 and Tao11 inspections. |
| support | [R562 v754](../audits/reviews/Yin_R_G0562_v754.md#finding) | Independent analytic factorization, sparse compression and squared coefficient estimate. |
| support | [R1501](../audits/reviews/Yin_R_G1501_v1.md#finding) | Independent evidence for the v18 method and recorded Sha04 and GK91 checks. |
| support | [Tro22](../literature/references.bib) | [Notation, PDF p. 12](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12), Hermitian spectral resolution, projections and positive square roots. |
| support | [Nat26](../literature/references.bib) | [DLMF 18.5.1](https://dlmf.nist.gov/18.5.E1), first-kind identity \(C_j(y)=2T_j(y/2)\) following (6). |
| support | [Sha04](../literature/references.bib) | [Section 1.1, pp. 1–2](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf#page=1), sharper polynomial derivative comparison only. |
| support | [GK91](../literature/references.bib) | [Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8), second derivative comparison at ratio two for every linear twist. |
| review | [R1941](../audits/reviews/Yin_R_G1941_v1.md#finding) | Independent whole-proof review of the algebraic classification, repeated-root construction, finite sample counts and constants, including the passage from individual entries to the operator on each grid. |

## Current assessment

[Selected decision](#decision-full-rank-and-conditioning)
