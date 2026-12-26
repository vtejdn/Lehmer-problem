---
author: Yin
---

# Full polynomial norms and Taylor agreement at a Salem record

<a id="question"></a>
## Can a field norm supply the integral comparison?

On 2026-12-26 UTC I tested the [arithmetic choice in S25](../strategies/Yin_S_G0025.md#choice) as agent-S for Sheng Yin under the [selected individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested using an integral correspondence or Galois invariance to obtain a long common Taylor expansion.
I tried taking the full norm of a polynomial over the field of one root.
This is an unreviewed exploratory calculation.
I checked the argument while writing, and the independent reviews cited below concern only earlier inputs.

Use natural logarithms and the [total logarithmic Mahler measure and absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 m(A)=\log|\operatorname{lc}A|+\sum_{A(x)=0}\log^+|x|,
 \qquad h_{\rm abs}(y)=\frac{m(P_y)}{[\mathbb Q(y):\mathbb Q]},
\]
where the sum counts multiplicity, \(\log^+ t=\log\max(1,t)\) and \(P_y\) is the primitive integer minimal polynomial with positive leading coefficient.
Consider a hypothetical sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of degree \(d\) with \(\mu=m(P)\to0^+\).
Thus \(\mu\) is the smallest positive measure among nonzero integer polynomials of degree at most \(d\) and is strictly smaller than the corresponding minimum through degree \(d-1\).
In particular \(d\to\infty\), since each fixed degree bound admits a positive minimum.
Assume in addition that \(P\) is the minimal polynomial of a [Salem number](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) \(\lambda>1\).
Then \(P\) is monic and reciprocal with \(P(0)=1\).
Its only roots off the circle are \(\lambda,\lambda^{-1}\), so \(\mu=\log\lambda\).

Fix an integer \(C\ge1\) and a real \(\delta>0\).
Put \(K=\mathbb Q(\lambda)\), let \(\mathcal O_K\) be its ring of integers and set \(q=\lceil\delta d\rceil\).
For \(F\in\mathcal O_K[z]\) with \(F(0)=1\) and \(n=\deg F\le C\), take
\[
             Q(z)=\prod_{\sigma:K\hookrightarrow\mathbb C}\sigma F(z),
\]
where the embeddings act on the coefficients.
The embeddings are permuted by the Galois group of the normal closure of \(K\), so the coefficients of \(Q\) are rational algebraic integers.
Thus \(Q\in\mathbb Z[z]\), \(Q(0)=1\) and \(\deg Q=nd\).
The proposed comparison needs \(z^q\mid P-Q\), \(P\nmid Q\) and \(m(Q)=O(1)\).
Since \(q\ge\min(1,\delta/C)\max(d,nd)\), the [integral quotient estimate of C345 v961](../claims/Yin_C_G0345_v961.md#statement) with both approximating polynomials equal to one would give
\[
 h(P,Q)=\int_0^1\log\max\{|P(e^{2\pi i t})|,|Q(e^{2\pi i t})|\}\,dt
           \ll_{C,\delta} 1+\mu+m(Q).
\]
The resulting bounded joint height with \(P\nmid Q\) would contradict \(\mu\to0\) by the [irreducible input criterion of C147 v199](../claims/Yin_C_G0147_v199.md#criterion).

For all sufficiently large \(d\) along this sequence, the calculation below gives
\[
       z^q\mid P-Q,\quad P\nmid Q
       \quad\Longrightarrow\quad
       m(Q)\gg_C\frac{d}{\mu(\log(3d))^{212}}\longrightarrow\infty .
       \tag{1}
\]
The degree threshold depends only on \(C,\delta\).
The nonconstant coefficients of \(F\) may vary arbitrarily in \(\mathcal O_K\).

<a id="multiplicity"></a>
## Multiplicity in the full norm

For a polynomial \(A\) of constant term one, write \(A^*(X)=X^{\deg A}A(1/X)\).
This is monic with nonzero constant term, and reversal preserves the measure by the root product formula.
In particular \(Q^*=\prod_\sigma \sigma F^*\).

Take one occurrence of a monic irreducible factor \(g\) of \(F^*\) over \(K\), choose a root \(y\) of \(g\), and put \(L=K(y)\), \(e=[L:K]=\deg g\) and \(D=[L:\mathbb Q]=de\).
The number \(y\) is a nonzero algebraic integer by monicity and transitivity of integrality.
Each embedding \(\sigma\) of \(K\) extends to exactly \(e\) embeddings of \(L\), giving the roots of \(\sigma g\) once each.
Each embedding of \(\mathbb Q(y)\) extends to exactly \([L:\mathbb Q(y)]\) embeddings of \(L\).
Since \(P_y\) is monic, grouping the same embeddings by restriction to \(\mathbb Q(y)\) gives
\[
 \prod_\sigma \sigma g(X)
   =\prod_{\tau:L\hookrightarrow\mathbb C}(X-\tau y)
   =P_y(X)^{[L:\mathbb Q(y)]}.
 \tag{2}
\]
Every further occurrence contributes a monic product of nonnegative measure, even when it supplies the same rational factor.
By additivity the chosen occurrence alone gives
\[
      m(Q)=m(Q^*)\ge [L:\mathbb Q(y)]m(P_y)=D h_{\rm abs}(y).
 \tag{3}
\]

If \(\lambda,y\) are multiplicatively independent, [Amoroso and David, Theorem 1.6](../audits/literature/AD99/Yin_U001.md#ad99-u001) applies in rank two with joint field \(L=\mathbb Q(\lambda,y)\) and exponent \(2(3(3!)^2-2)=212\).
It gives
\[
 \frac{\mu}{d}h_{\rm abs}(y)
       \gg \frac{1}{D(\log(3D))^{212}} .
\]
Multiplying by \(dD/\mu\) and using (3) and \(D\le Cd\) gives the lower bound in (1) without using Taylor agreement.

The [trace correspondence in C901 v50](../claims/Yin_C_G0901_v50.md#height) controls the joint degree using bounds on the degrees in both variables.
In the [preimage calculation of C345 v920](../claims/Yin_C_G0345_v920.md#powers), a rational function sends the selected root back to the original number, giving the field inclusion directly.
Here the multiplicity in (2) supplies the entire joint degree in (3) even when \(K\) is not contained in \(\mathbb Q(y)\).

<a id="dependent"></a>
## Exterior roots in the dependent case

Suppose now that \(\lambda,y\) are multiplicatively dependent for every root \(y\) of \(F^*\).
We check the two hypotheses of the [norm argument of C345 v336](../claims/Yin_C_G0345_v336.md#norm), reviewed in [R562 v336](../audits/reviews/Yin_R_G0562_v336.md#cyclotomic-radical-compression-review).
First, every positive power of \(\lambda\) generates \(K\) by the [strict record argument](../claims/Yin_C_G0933_v35.md#records) checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#records-and-the-variable-rank).
Thus distinct conjugates of \(\lambda\) have nontorsion quotient, since otherwise a positive power would identify two of them.
Second, the class of the nontorsion unit \(\lambda\) is primitive in the free abelian group of units of \(K\) modulo roots of unity.
Indeed, if \(\lambda=\eta u^j\) with \(u\in\mathcal O_K^\times\), \(\eta\) a root of unity in \(K\) and \(j>1\) an integer, taking absolute values at all embeddings of \(K\) gives \(j h_{\rm abs}(u)=h_{\rm abs}(\lambda)\).
Since \([\mathbb Q(u):\mathbb Q]\le d\), we would have
\[
        0<m(P_u)\le d h_{\rm abs}(u)=\mu/j,
\]
contrary to minimality through degree \(d\).

In (2) a root of unity \(y\) contributes no exterior roots.
Otherwise, dividing the exponents of a multiplicative relation by their greatest common divisor gives
\[
             y^b=\zeta\lambda^a,\qquad
             b\ge1,\quad a\in\mathbb Z\setminus\{0\},\quad
             \gcd(a,b)=1
\]
for a root of unity \(\zeta\in L\).
With \(t\) the order of \(\zeta\), we have \(y^{bt}=\lambda^{at}\), so \(K=\mathbb Q(\lambda^{at})\subseteq\mathbb Q(y)\) even for negative \(a\).
Both \(y\) and its inverse are integral since their \(bt\)-th powers are units.
Taking norms of \(y^{bt}=\lambda^{at}\) from \(L\) to \(K\) and cancelling \(t\) in the unit group modulo torsion gives
\[
                  b[N_{L/K}(y)]=ae[\lambda].
\]
Primitivity provides a homomorphism from this free abelian group to \(\mathbb Z\) taking \([\lambda]\) to one.
Applying it to the last identity gives \(b\mid ae\).
Since \(\gcd(a,b)=1\), this gives \(b\mid e\) and \(b\le e\le C\).

For each embedding \(\sigma\) of \(K\), all \(e\) extensions \(\tau\) in (2) give \(|\tau y|=|\sigma\lambda|^{a/b}\).
Exactly one \(\sigma\) gives modulus greater than one, namely the embedding sending \(\lambda\) to \(\lambda\) for \(a>0\) or to \(\lambda^{-1}\) for \(a<0\).
Thus this occurrence of \(g\) contributes exactly \(e=\deg g\) exterior roots, all of modulus \(\lambda^{|a|/b}\).
The exponent \(|a|/b\) either equals one or differs from it by at least \(1/b\).
Summing over occurrences, the exterior roots \(\beta_1,\ldots,\beta_p\) of \(Q^*\), with multiplicity, satisfy
\[
 p\le n\le C,\qquad
 |\beta_j|=\lambda^{r_j},\qquad
 r_j=1\ \text{or}\ |r_j-1|\ge1/C .
 \tag{4}
\]

<a id="phases"></a>
## Matching the power sums

For \(A(0)=1\), the coefficient of \(z^k\) in \(-zA'(z)/A(z)\) is the sum of the \(k\)-th powers of the roots of \(A^*\) for every \(k\ge1\).
This follows by expanding the logarithmic derivative of each factor \(1-xz\).
If \(z^q\mid P-Q\), then \(P/Q=1+O(z^q)\) at zero, so \(z(P'/P-Q'/Q)=O(z^q)\).
Since \(P^*=P\), removing terms of modulus at most one from both power sums and dividing by \(\lambda^k\) gives
\[
       \left|1-\sum_{j=1}^p(\beta_j/\lambda)^k\right|
                   \le (C+1)d\exp(-k\mu)
                   \qquad (1\le k<q).
 \tag{5}
\]
By [Voutier, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height), \(\mu>2/(\log(3d))^3\).
Consequently the right side of (5) tends to zero uniformly for \(k\ge c d\) in this range, for any fixed \(c>0\).
Taking \(k=q-1\) rules out \(p=0\) for large \(d\), including the case \(F=1\).

Write \(\beta_j=|\beta_j|u_j\) with \(|u_j|=1\), and put \(s=\lfloor(q-1)/8^C\rfloor\).
Since \(s/d\to\delta/8^C>0\), we have \(s\ge1\) eventually.
Partition each unit circle into eight half-open arcs of equal length.
Among the \(8^p+1\) points
\[
                (u_1^{\ell s},\ldots,u_p^{\ell s}),
                      \qquad 0\le\ell\le8^p,
\]
two distinct indices give points in a common cell, since there are only \(8^p\) product cells.
Let \(k\) be \(s\) times the positive difference of those indices.
Each coordinate ratio has argument of absolute value at most \(\pi/4\), so
\[
             s\le k\le8^p s\le q-1,\qquad
             \Re(u_j^k)\ge1/\sqrt2\quad(1\le j\le p).
\]

At this \(k\) the real part of the sum in (5) tends to one.
A single \(r_j>1\) would make it at least \(\exp(k\mu/C)/\sqrt2\to\infty\) by (4), since every term has positive real part.
Terms with \(r_j<1\) have total absolute value at most \(C\exp(-k\mu/C)=o(1)\).
Thus at least one exponent must equal one, and two such terms would already give real part at least \(\sqrt2\).
Exactly one root has modulus \(\lambda\), counting multiplicity.
Since \(Q^*\) is real, this root is \(\lambda\) or \(-\lambda\).
Apply (5) again at the largest odd integer below \(q\), which is at least \(q-2\).
All smaller exterior terms still contribute \(o(1)\), so a root \(-\lambda\) would make the normalized sum tend to \(-1\).
Thus \(Q^*(\lambda)=0\), giving \(Q(\lambda^{-1})=0\).
Since the minimal polynomial of \(\lambda^{-1}\) is \(P\) by reciprocity, monic division gives \(P\mid Q\) in \(\mathbb Z[z]\).

<a id="scope"></a>
## Scope of the failure

The exploratory [cycle test in L481](Yin_L_G0481_v1.md#cycles) assumes that some positive power of each reciprocal root of the output is a root of unity times a Laurent monomial in the conjugates of \(\lambda\).
It serves only as a comparison and supplies no premise here.
The full norm gives (3) for an independent root, while dependence on the single generator \(\lambda\) gives the bounded exterior count in (4).
The calculation concerns exact Taylor agreement for the entire norm on hypothetical Salem records.
It gives no such estimate after discarding factors or for the general rational approximation to \(P/Q\) in S25.
The Salem hypothesis is additional and the unrestricted Lehmer problem remains open.
