---
author: Yin
---

# Degree allowances, universal formulas and bounded cofactors

<a id="question"></a>
## Can extra degree or a bounded cofactor give an integral competitor?

A strategy delegate for Sheng Yin developed these tests in working draft D40 on 28 December 2026 UTC for [S37](../strategies/Yin_S_G0037.md#mechanisms) under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I suggested using a larger degree on selected records and asked for the cost of each individual factor, including after torsion twists.
The universal polynomial construction below can only repeat the original measure in integer multiples in that degree range.
I also asked the delegate to consider an integral factor with a bounded number of discarded traces in the [finite free addition test](../claims/Yin_C_G0949_v1.md#test).
At bounded \(g\delta\), periodicity of limiting second differences and one coefficient of a quotient exclude every such factor.
These exploratory deductions have no independent review.
The [stronger cofactor bounds in C949 v3](../claims/Yin_C_G0949_v3.md#statement) have a [separate review](../audits/reviews/Yin_R_G2430_v1.md#finding) and use a growing interval of moments.
They leave open the existence of an arithmetic construction on the actual records.

<a id="degree"></a>
## Selecting records for a comparison in larger degrees

Use the [minimum \(\mathfrak m_d\) over all degrees through \(d\)](../claims/Yin_C_G0933_v35.md#records) of the positive total logarithmic Mahler measure \(m\).
Suppose the unrestricted gap fails.
There is a sequence of strict records of degrees \(d\to\infty\) with \(\mu=\mathfrak m_d\to0\) on which
\[
             \mathfrak m_e\ge
                \mu\left(\frac{\log(3d)}{\log(3e)}\right)^3
                   \qquad(e\ge d).                                    \tag{1}
\]
Indeed \(W(D)=\mathfrak m_D\log^3(3D)\to\infty\) by [C917 v193, (6)](../claims/Yin_C_G0917_v193.md#proof), which uses [Voutier's theorem](../audits/literature/Vou96/Yin_U001.md#height) at the degree of the first minimizer.
For each \(n\), minimize \(W(D)\) over \(D\ge n\), then take \(d\) least with \(\mathfrak m_d=\mathfrak m_D\).
On \(d\le e\le D\) the minimum measure is constant, and on \(e\ge D\) we have \(W(e)\ge W(D)\ge W(d)\).
Since \(\mathfrak m_D\le\mathfrak m_n\to0\), these \(d\) tend to infinity and give (1).
The [earlier degree penalty](../claims/Yin_C_G0917_v193.md#statement) compares the inverse cube roots directly.
Here a competitor of degree at most \(d^{1+o(1)}\) and measure in \((0,(1-\epsilon)\mu]\) for any fixed \(\epsilon>0\) would contradict (1) or the degree-\(d\) minimum.

On the tail let \(P\) be the monic irreducible reciprocal integer polynomial realizing the record, of degree \(d=2g\).
For each root \(\alpha\), [every positive power generates the same field](../claims/Yin_C_G0345_v1010.md#images).
For comparison, [C901 v87](../claims/Yin_C_G0901_v87.md#statement) already limits bounded measures reached through solvable extensions and towers of small individual degrees over splitting fields of bounded-measure inputs through compressed degree \(d\).
The next calculation treats a single radical directly.

<a id="radicals"></a>
## Individual factors of twisted powers

Suppose \(s\) is a positive integer, \(r\in\mathbb Z\setminus\{0\}\), \(\zeta\) is a root of unity of order \(o\), and \(\beta^s=\zeta\alpha^r\).
Then \(\beta\) is a nontorsion algebraic unit.
Put \(E=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\beta)\).
Since \(\beta^{so}=\alpha^{ro}\) and the latter generates \(E\), we have \(E\subseteq L\).
For \(q=[L:E]\), the \(q\) embeddings over each embedding of \(E\) all give the same absolute value of \(\beta\).
Summing their positive logarithms gives
\[
                   m(\beta)=\frac{q|r|}{s}\mu .                       \tag{2}
\]
Here \(m(\beta)\) is the measure of its minimal polynomial.

In fact \(q r/s\) is integral.
Write \(q r/s=A/B\) in lowest terms with \(B>0\), and put \(\gamma=N_{L/E}(\beta)\).
Thus \(\gamma^{so}=\alpha^{roq}\).
Take integers \(u,v\) with \(uA+vB=1\).
The unit \(\eta=\gamma^u\alpha^v\) in \(E\) satisfies \(\eta^{so}=\alpha^{so/B}\), with \(B\mid s\).
It generates \(E\) by the same power argument, so \(m(\eta)=\mu/B\) by summing over the \(d\) embeddings.
The degree minimum forces \(B=1\).
This proof uses both preservation of the power fields and minimality among competitors of the same degree.

<a id="universal"></a>
## Polynomial formulas preserving all unit phases

Choose representatives \(\alpha_1,\ldots,\alpha_g\) of the inverse pairs of roots of \(P\).
Consider any
\[
       F(z;u)\in\mathbb Z[u_1^{\pm1},\ldots,u_g^{\pm1}][z]
\]
monic in \(z\) of degree \(N\), invariant under permutations of \(u_i\) and independent inversions \(u_i\mapsto u_i^{-1}\).
This includes arbitrary integer polynomial formulas in the coefficients of \(\prod_i(z-u_i)(z-u_i^{-1})\) giving a monic output.
The formula may vary with \(g\).
Require \(m(F(\,\cdot\,;u))=0\) whenever all \(|u_i|=1\), allowing the phases to vary independently.
For \(g\ge6\) and \(N<2g(g-1)\), at the specialization \(u_i=\alpha_i\) from \(P\), every monic irreducible factor over \(\mathbb Q\) has measure in \(\mu\mathbb Z_{\ge0}\).
This covers \(N\le d^{1+o(1)}\) for large \(d\).

Indeed the specialization is integral since its coefficients are algebraic integers invariant under every automorphism of the splitting field.
The multivariate logarithmic measure is zero by integration in \(z\) first.
For this use of iterated integration, subtract the logarithm of the absolute value from a fixed upper bound on the torus and use Tonelli.
The [multivariable Kronecker theorem as used in C917 v36](../claims/Yin_C_G0917_v36.md#half-plane), from [Boyd, §5, p. 459](../literature/pdf/Boy81--published.pdf#page=7), gives a factorization into cyclotomic polynomials in monomials up to a Laurent unit.
Clear negative exponents by a monomial before applying the theorem.
A factor independent of \(z\) must be a Laurent unit because the leading coefficient in \(z\) is one.
Over \(\mathbb C\), after removing powers of \(z\), the factors thus have the form
\[
                     z^s-\zeta u_1^{a_1}\cdots u_g^{a_g},
       \quad s>0,\quad\gcd(s,a_1,\ldots,a_g)=1,
\]
with \(\zeta\) torsion, splitting a common power first.
These binomials are irreducible in the Laurent ring since a primitive exponent vector extends to a lattice basis by the integer Euclidean algorithm.
The monic normalization and positive \(s\) distinguish their associated classes.
Consequently a factor having \(j\) nonzero entries of \(a\) requires at least \(2^j\binom gj\) distinct factors by the signed permutations.
On \(2\le j\le g\) the minimum is attained at an endpoint, by the decreasing successive ratio \(2(g-j)/(j+1)\).
Both endpoint values are at least \(2g(g-1)\) for \(g\ge6\).
Hence \(j\le1\).
Every nonzero root after specialization is torsion or satisfies (2), and zero roots contribute zero.

This rules out a strict positive improvement even by selecting just one integral factor of such a formula.
Requiring integer polynomial coefficients in the formula is stronger than requiring an integral value for the particular input.
The argument leaves rational formulas with denominators and special choices depending on the input open.

<a id="generic"></a>
## Generic factors for a fixed additive kernel

Let \(Q(T)=T^g+\sum_{j=1}^g q_j T^{g-j}=\prod_i(T-x_i)\) and
\[
 H(T)=\frac1{g!}\sum_{\pi\in S_g}\prod_i(T-a x_i-b_{\pi(i)})
\]
as in [C949 v1](../claims/Yin_C_G0949_v1.md#test).
Fix the real parameters \(a\ne0,b_1,\ldots,b_g\) and treat the \(q_j\) as independent indeterminates over \(\mathbb C\).
The coefficient of \(T^{g-j}\) in \(H\) is \(a^j q_j\) plus an affine linear combination of the \(q_i\) with \(i<j\).
Indeed each choice of \(i\) input roots in the product receives the same averaged weight from the remaining shifts.
This is an invertible triangular change of parameters.

Consequently the field generated by the coefficients of any monic factor of degree \(h\) over the parameter field has relative degree \(\binom gh\).
To see this, model the roots of \(H\) by \(g\) independent indeterminates.
Their elementary symmetric functions are algebraically independent, since the root field is algebraic over the field of those functions and has transcendence degree \(g\).
The splitting field admits every permutation over the parameter field and is separable.
The orbit of the factor has one member for every \(h\)-subset, giving the asserted degree by the Galois correspondence.
In particular a rational formula for a proper nonconstant monic factor on a Zariski dense set would yield an impossible generic identity by monic division.
Specialized integer inputs may lie on exceptional sets, and a kernel chosen separately for each input can vary with its coefficients.

<a id="bounded"></a>
## Excluding bounded cofactors at bounded displacement

Now let \(P=Q^\sharp\) range over monic irreducible reciprocal integer polynomials of degree \(2g\) with \(0<\mu=m(P)\to0\), without assuming minimality.
For a monic polynomial \(U\) of degree \(l\) write \(U^\sharp(z)=z^lU(z+z^{-1})\).
Use \(H\) above with arbitrary \(0<a<1\), \(\delta=1-a\), \(|b_i|\le2\delta\), all shifts real and allowed to depend on \(P\).
If \(0<\varepsilon=g\delta=O(1)\), then every monic \(K\in\mathbb Z[T]\) dividing \(H\) over \(\mathbb C\) satisfies
\[
                            g-\deg K\longrightarrow\infty .           \tag{3}
\]
There is no irreducibility condition on \(K\) and no requirement of integrality for \(H/K\).
The [whole polynomial test in C949 v1](../claims/Yin_C_G0949_v1.md#whole) covers \(K=H\).
Here the discarded roots prevent applying a power congruence directly to \(H\).

Suppose contrary to (3) that along a subsequence \(J=H/K\) has fixed degree \(k\ge0\), and take \(\varepsilon\to c\ge0\).
For a monic \(U\) define \(S_m(U)\) as the sum of the \(m\)-th powers of the roots of \(U^\sharp\), counting multiplicities.
By the [even moment calculation in C949 v1, (9)](../claims/Yin_C_G0949_v1.md#moments), for each fixed \(n\ge1\)
\[
 \Delta_{2n}:=S_{2n}(H)-S_{2n}(Q)
   =-4n\varepsilon+O_n\!\left(
          \varepsilon\sqrt{\log(2g)/g}+\varepsilon^2/g\right).
                                                                    \tag{4}
\]
Here \(g\to\infty\) by [bounded degree finiteness](../claims/Yin_C_G0933_v35.md#records).
By [the contraction in C949 v1, (1)](../claims/Yin_C_G0949_v1.md#test), \(m(J^\sharp)\le m(H^\sharp)<\mu\).
Every root of \(J^\sharp\) therefore has modulus between \(e^{-\mu}\) and \(e^\mu\) by inverse pairing.
Pass to a further subsequence on which the \(2k\) squared roots converge to \(\lambda_1,\ldots,\lambda_{2k}\) on the unit circle.
All arguments about these limiting phases will be made only after passage to this subsequence.

<a id="periodic"></a>
### Eliminating a positive limiting displacement

The integers \(S_{2n}(K)-S_{2n}(Q)\) converge for each fixed \(n\) to
\[
               D_n=-4nc-\sum_{j=1}^{2k}\lambda_j^n .
\]
Thus \(D_n\) is integral and the sequence defining it is eventually constant for each fixed \(n\).
The [power congruence in C911 v1, (3)](../claims/Yin_C_G0911_v1.md#digits) for the first coefficients of the powers of \(K^\sharp\) and \(Q^\sharp\) gives
\[
                        D_{pn}\equiv D_n\pmod p                       \tag{5}
\]
for every prime \(p\) and \(n\ge1\).

The second difference \(E_n=D_{n+2}-2D_{n+1}+D_n\) is the integer
\(-\sum_j(\lambda_j-1)^2\lambda_j^n\).
There exists \(L\ge1\) such that \(\sum_j4|\lambda_j^L-1|<1\).
Indeed two vectors \((\lambda_j^m)_j\) for distinct positive \(m\) lie in the same member of a sufficiently fine finite partition of the compact torus, and one can take the positive difference of their indices.
For \(k=0\) take \(L=1\).
Then \(|E_{n+L}-E_n|<1\), giving exact periodicity.
It follows that \(D_{n+L}-D_n\) is affine in \(n\) and hence constant, say \(U\), since the displayed formula for \(D_n\) bounds this difference.
By (5),
\[
                pU=D_{p(n+L)}-D_{pn}\equiv U\pmod p .
\]
Every prime divides \(U\), so \(D_n\) is periodic and \(c=0\).

<a id="infinitesimal"></a>
### The first excluded integer coefficient when the displacement tends to zero

Write \(V_{[2]}\) for the monic polynomial on the full list of squared roots of \(V\).
Set
\[
       A=P_{[2]},\qquad B=(K^\sharp)_{[2]},\qquad C=(J^\sharp)_{[2]} .
\]
All three have constant term one and \(A,B\) are integral.
The polynomial \(C\) is monic of degree \(2k\) with uniformly bounded coefficients, by the root bound above.
In the formal power series ring, the logarithm of \(\prod_j(1-w_j z)\) has coefficient \(-\sum_j w_j^n/n\) at each \(n\ge1\).
The squared roots are closed under inversion, so this product represents each of \(A,B,C\) with its corresponding list.
Hence (4) gives
\[
 \log\frac{A}{BC}=\sum_{n\ge1}\frac{\Delta_{2n}}n z^n
               =-4\varepsilon\frac{z}{1-z}+o(\varepsilon)
\]
through any fixed order.
Since \(\varepsilon\to0\), exponentiation through order \(2k+1\) preserves the linear term in \(\varepsilon\).
Multiplying by \((1-z)C\) yields
\[
        [z^{2k+1}](1-z)\frac AB
          =[z^{2k+1}]\big((1-z)C-4\varepsilon z C\big)
                       +o(\varepsilon)
          =-1-4\varepsilon+o(\varepsilon) .
\]
The left side is integral since \(B(0)=1\), while the right side is strictly between \(-2\) and \(-1\) eventually.
This proves (3), including arbitrarily small positive displacements.

The analytic estimates from C949 v1 enter the proof of (3) only at fixed indices.
The periodicity argument here does not control an increasing number of discarded traces.
The [integer matrix test](../claims/Yin_C_G0949_v3.md#matrix) gives quantitative bounds by using positive and negative moment indices together.
A proof that an integral factor outside \([-2,2]\) must occur on some member of every putative shrinking record sequence would still have to supply the arithmetic construction.
The universal formulas here leave that step open.
