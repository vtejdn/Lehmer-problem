---
author: Yin
---

# A polynomial bound in the number of terms from the first large Euler coordinate

<a id="support"></a>
## The total measure of a quotient with a surviving nontorsion divisor

Write \(m\) for total logarithmic Mahler measure, \(L(t)=1+\log\log(3+t)\) for \(t\ge0\), and use normalized arclength \(d\nu=dt/(2\pi)\).
Let \(P,Q\in\mathbb Z[z]\) have constant term one, and suppose \(P/Q\) has a zero or pole in \(\mathbb C^\times\) that is not a root of unity.
Put \(\mu=m(P)+m(Q)\).
Take arbitrary cyclotomic products \(C,D\) and normalize \(F=PC/(QD)\) by a sign so \(F(0)=1\).
If \(U,V\) are nonzero complex polynomials representing \(F\) up to a nonzero scalar and an integral power of \(z\), put \(k=\max(\#\operatorname{supp}U,\#\operatorname{supp}V)\), counting nonzero terms.
Then, with an absolute constant,
\[
                  \mu\gg\frac{1}{k^2 L(k)^4}.                          \tag{1}
\]
In particular every nonzero integer polynomial with \(k\) terms has total logarithmic measure either zero or at least \(c/(k^2 L(k)^4)\).
Indeed for measure below \(\log 2\), the first and last nonzero coefficients have modulus one by the root formula applied in both directions.
Remove a monomial and normalize the sign; positive measure forces a nontorsion root and we may use \(Q=C=D=V=1\).
This compares with [Dobrowolski's bound for the full polynomial](../audits/literature/Dob06/Yin_U001.md#sparse-measure), not a bound for one factor ignoring the remaining positive measure.
For a representation as a quotient the earlier [prime-power rotations](Yin_C_G0147_v204.md#separation) give a weaker support bound but also a separate first-moment conclusion.

The proof uses an exterior Blaschke product and a matrix indexed by divisors at the first rounding threshold, proposed by a separate strategy agent for Yin.
We use two analytic factors to allow signed lists and radial projection, and combine the matrix with the [restricted divisor estimate](Yin_C_G0904_v227.md#integer) to treat every cyclotomic correction.
No restriction on the number, angular separation or relative radial sizes of the exterior roots will be needed.

<a id="coefficients"></a>
## Two lists of coefficients and a bound allowing separate errors on each scale

Use the signed list of bases \(\alpha\) in the factors \(1-\alpha z\) of \(F\), with multiplicity and with denominator factors counted negatively.
For each base choose \(\gamma\) by one of the following rules, using the same rule throughout a list:
\[
 \gamma=\begin{cases}\alpha,&|\alpha|\le1,\\1/\bar\alpha,&|\alpha|>1\end{cases}
       \quad\text{or}\quad \gamma=\alpha/|\alpha|.
\]
We call these reflection and radial projection, respectively.
Using signed sums define
\[
          c_n=\frac1n\sum\gamma^n,\qquad
          r_n=\frac1n\sum(\alpha^n-\gamma^n),\qquad n\ge1.
\]
The second list \(r_n\) is unchanged by any signed cyclotomic correction.
Let \(K,J\) be inverse divisor operators, with \(\mu_{\rm M}\) the Möbius function:
\[
     (Kv)_n=\sum_{a\mid n}\frac{\mu_{\rm M}(a)}a v_{n/a},\qquad
     (Jv)_n=\sum_{a\mid n}\frac1a v_{n/a}.
\]
For each rule let \(N\) be the first index at which \(|(Kr)_N|\ge1/2\).
It exists, and for every fixed \(\epsilon>0\) satisfies
\[
                    N\ll_\epsilon d^{2+\epsilon},\qquad d=\deg P+\deg Q. \tag{2}
\]

Let \(I_l=[2^l,2^{l+1})\cap\mathbb N\), \(l\ge0\), and \(Y_p(v)=\sup_l\|v|_{I_l}\|_{\ell^p}\).
On a finite prefix take zero extension for this definition and the ordinary sequence norms.
For \(0<\mu<\mu_0\) with \(\mu_0\) an absolute constant, every decomposition \(c=x+y\) on \(1\le n<N\) satisfies
\[
       \mu^{-1/2}\ll_p X L(X)^2+Y_p(y),\qquad
                      X=\|x\|_{\ell^2},\qquad 1\le p<2.               \tag{3}
\]
In particular the bound holds with \(y=0\), and also with \(x=0\) without the double logarithm.
The constant is uniform in the prefix length, so the error on each prefix can be the restriction of a sequence with bounded \(Y_p\) but infinite quadratic energy.

For reflection, the coefficients of the centered circle logarithm of \(F\) at positive frequencies are \(-c_n/2\), by the series of \(\log|1-\gamma z|\) for \(|\gamma|\le1\) and the constant boundary factor for reflection.
Thus \(W=\|\log|F|-\int\log|F|\,d\nu\|_{L^2(d\nu)}=\|c\|_{\ell^2}/\sqrt2\) on the full sequence, and
\[
                         W L(W)^2\gg\mu^{-1/2}.                        \tag{4}
\]
This estimate is for sufficiently small positive \(\mu\), as in (3).
It implies (1): the [measurable-set estimate for sparse polynomials](Yin_C_G0147_v204.md#blocks) gives \(W\ll k\), and \(\mu\ge\mu_0\) is immediate after adjusting the constant.
For radial projection, \(c_n\) are the conjugates of the signed angular power sums of the nonzero roots divided by \(n\).
The [signed sector estimate](Yin_C_G0904_v223.md#support) likewise gives \(\|c\|_{\ell^2}\ll k\) and the same implication.

<a id="analytic"></a>
## Two analytic functions of small quadratic excess

For either choice, put \(R=\prod(1-\alpha z)/(1-\gamma z)\) with the signed multiplicities, so \(-\log R=\sum r_n z^n\) as a germ at zero.
The function \(R\) has an interior zero or pole.
Indeed a surviving nontorsion base is an algebraic integer by reversal and has a conjugate of modulus greater than one by [Kronecker's theorem](../audits/literature/MV226/Yin_U001.md#mv226-u001).
Its signed multiplicity is preserved by conjugacy, and no new base \(\gamma\) has modulus greater than one.
If \(|(Kr)_n|<1/2\) always, inversion would give \(|r_n|\le(1+\log n)/2\), making \(R\) the exponential of a holomorphic function throughout the disk, a contradiction.

For the estimates (3)–(5) and (8) take \(0<\mu<\mu_0<\log 2\), decreasing the absolute constant \(\mu_0\) if needed.
Write \(R=A/B\) with \(A(0)=B(0)=1\) and both analytic on the closed disk, with moduli at most \(e^\mu\) there.
For reflection take the [normalized Blaschke factors](Yin_C_G0917_v5.md#coefficient) from \(P\) in \(A\) and those from \(Q\) in \(B\).
For radial projection denote the reflected and projected polynomials of \(P\) by \(P_f,P_o\), retaining constant term one, and similarly for \(Q\).
On the unit circle \(|P|=e^{m(P)}|P_f|\) and \(|P|\ge|P_o|\), the latter because
\[
             |1-\alpha z|^2=(1-|\alpha|)^2+|\alpha|\,|1-\gamma z|^2
\]
for radial projection and \(\prod_{P}|\alpha|=1\) for \(\mu<\log 2\).
The quotient \(P_o/P_f\) is analytic on the closed disk after cancellation of the circle factors and is bounded by \(e^{m(P)}\) there.
Use
\[
        A=(P/P_f)(Q_o/Q_f),\qquad B=(Q/Q_f)(P_o/P_f).
\]
In both cases put \(A=1+\sum a_jz^j\), \(B=1+\sum b_jz^j\), \(AB=1+\sum d_jz^j\) with indices starting at one.
Parseval gives
\[
                  \|a\|_2+\|b\|_2+\|d\|_2\ll\sqrt\mu                 \tag{5}
\]
from the bounds \(e^{2\mu}-1\) for each of the first two squared norms and \(e^{4\mu}-1\) for the third.
The proof from this point through the lower bound (8) needs just the factorization, (5), and existence of the crossing.

<a id="matrix"></a>
## A divisor matrix at one index

For any \(N\ge1\) let
\[
  M_{jk}=\begin{cases}(k/N)\mu_{\rm M}(N/(j+k)),&j+k\mid N,\\0,&\text{otherwise},\end{cases}
                      \qquad j,k\ge1.
\]
The entrywise absolute matrix \(M^+\) satisfies
\[
             \|M^+v\|_2\ll\|v\|_2,\qquad
             \|M^+v\|_2\ll_p Y_p(v)\quad(1\le p<2).                  \tag{6}
\]
For the first bound, on \(j\ge k^2/N\) use the weights \(w_i=i^{-1/2}\).
The row sum weighted by \(w_k/w_j\) is at most
\[
        \frac{\sqrt j}N\sum_{a<N/j}\sqrt{N/a}\ll1,
\]
by writing \(j+k=N/a\).
The column sum weighted by \(w_j/w_k\) is bounded by \(k^{3/2}/N\) times the sum of \(j^{-1/2}\) over the contributing indices.
For \(j\ge k\) this last sum is at most \(\sum_{a\le N/k}\sqrt{2a/N}\ll N/k^{3/2}\).
For \(k^2/N\le j<k\), successive positive values \(N/a-k\) in increasing order are separated by at least \(k^2/N\), since distinct denominators are at most \(N/k\).
Their \(i\)-th value is at least \(i k^2/N\) and there are at most \(N/k\), giving the same estimate.
This is the weighted Schur test ([Tec24](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1), Exercise 7.2, Lemma 0.1) with exponent two and weight \((w_k/w_j)^2\).
Indeed the two weighted sums bound the operator norm by Cauchy–Schwarz: split each entry in the bilinear form into square roots with the two reciprocal weight ratios.

On \(j<k^2/N\) each column has at most one entry by the same spacing.
Restrict to \(K_0\le k<2K_0\) for dyadic \(K_0<N\).
The column sums are at most \(2K_0/N\), while each row has at most \(N/K_0\) entries and sum at most two.
The norm is thus \(O(\sqrt{K_0/N})\), summable over these blocks.
This proves the first bound of (6).

For the whole matrix each column has at most \(N/k\) entries, so its Euclidean norm is at most \(\sqrt{k/N}\).
For a unit vector \(u\) in \(\ell^2\), the restriction of \((M^+)^*u\) to the block has \(\ell^2\) norm \(O(1)\) and supremum at most \(\sqrt{2K_0/N}\).
Its \(\ell^{p'}\) norm for \(1/p+1/p'=1\) is therefore \(O_p((K_0/N)^{1/p-1/2})\), including \(p'=\infty\).
Apply Hölder's inequality on each block and sum the geometric bound to obtain the second assertion.

<a id="crossing"></a>
## The first large coordinate forces earlier energy

The identity \(-zR'/R=\sum n r_n z^n\) gives, after multiplication by \(AB\),
\[
   m r_m+\sum_{j+k=m} d_j k r_k
       =m(b_m-a_m)+\sum_{j+k=m}(k-j)a_j b_k,                         \tag{7}
\]
where both indices in the sums are positive.
Multiply (7) for \(m\mid N\) by \(\mu_{\rm M}(N/m)/N\) and sum.
The first term becomes \((Kr)_N\), and the convolution on the left becomes \(\sum_j d_j(Mr)_j\).
The linear term on the right is bounded by \((\sum_{a\ge1}a^{-2})^{1/2}\|b-a\|_2\).
The absolute bilinear term is at most \(\langle |a|,(M^++(M^+)^t)|b|\rangle\), hence \(O(\mu)\) by (5)–(6).
Thus \(1/2\le |(Kr)_N|\ll\sqrt\mu(1+\|Mr\|_2)+\mu\), which proves for sufficiently small \(\mu\)
\[
                          \|Mr\|_2\gg\mu^{-1/2}.                       \tag{8}
\]
Only indices strictly below \(N\) enter the matrix.

<a id="integers"></a>
## Controlling the integer corrections

Write \(F=\prod_{n\ge1}(1-z^n)^{e_n}\) formally with integral exponents by [successive cancellation](Yin_C_G0147_v180.md#last).
Then \(e=K(c+r)\), so on the prefix \(n<N\),
\[
                     |e_n|\le 2|(Kc)_n|,
\]
since the left side is integral and \(|(Kr)_n|<1/2\).
Restrict all operators here to this prefix, which does not affect their earlier coordinates.
For \(c=x+y\) as in (3), split \(e=e'+e''\) by assigning each entry to the larger of \(|(Kx)_n|,|(Ky)_n|\), with arbitrary tie breaking.
Thus \(|e'|\le4|Kx|\), \(|e''|\le4|Ky|\), and each new list is integral.

For the support \(S\) of \(e'\) of size \(h>0\), the rows of \(K\) with indices in \(S\) and the columns of \(J\) with indices in \(S\) each form a matrix of norm \(O(L(h))\).
Indeed their respective Gram entries are bounded in absolute value by \(\zeta(2)\gcd(u,v)^2/(uv)\) at indices \(u,v\), by summing over common divisors or common multiples as in the [restricted Gram argument](Yin_C_G0904_v227.md#integer).
Apply the [finite gcd matrix bound](../audits/literature/LR17b/Yin_U001.md#lr17b-u001) to absolute values of the test coefficients.
It follows that \(\sqrt h\le\|e'\|_2\ll L(h)X\), whence \(h\ll(1+X)^4\) because \(L(h)\ll h^{1/4}\).
Thus \(L(h)\ll L(X)\), and
\[
                       \|Je'\|_2\ll L(X)^2 X.                          \tag{9}
\]
This holds also for empty support.

For either \(T=K\) or \(T=J\) and \(1\le p<q<\infty\) we have
\[
                         Y_q(Tv)\ll_{p,q}Y_p(v).                       \tag{10}
\]
Indeed input block \(I_l\) contributes to output block \(I_m\) only for \(l\le m\), through dilations \(2^{m-l-1}<a<2^{m-l+1}\).
For \(1/s=1+1/q-1/p\), the \(\ell^s\) norm of the restricted kernel \(1/a\) is \(O_{p,q}(2^{-(m-l)(1/p-1/q)})\).
The \(\ell^q\) norm of its divisor convolution with that input block is at most this norm times the \(\ell^p\) norm of the block.
This is Young's inequality ([Mor20](https://www.emis.de/ft/50526#page=2), Theorem 1.1, p. 108) on the discrete multiplicative group of positive rationals with both inputs extended by zero.
To see this for nonnegative sequences \(u,v\) of exponents \(p,s\), apply Hölder's inequality in \(ab=n\) to the factors \((u_a^p v_b^s)^{1/q}, u_a^{1-p/q}, v_b^{1-s/q}\) with reciprocal exponents \(1/q,1/p-1/q,1/s-1/q\), omitting the last factor if its power is zero.
Bound the final two sums by the full power sums, then raise to \(q\) and sum the first factor's power over all \(n\), which counts each ordered pair once.
Summing the block estimates proves (10).

Choose \(p<q<q'<2\) depending only on \(p\).
Using (10) twice gives \(Y_{q'}(Je'')\ll_p Y_q(e'')\ll_p Y_p(y)\).
Since \(r=Je'+Je''-x-y\) on the prefix, (6), (8) and (9) now prove (3).

<a id="cutoff"></a>
## A cutoff independent of the cyclotomic corrections

To bound \(N\) use the same \(r\) without the corrections, with \(c,e\) temporarily computed for \(P/Q\).
Now \(|c_n|\le d/n\), so a nonzero \(e_n\) below \(N\) requires \(1/2\le |(Kc)_n|\le d\,2^{\omega(n)}/n\), where \(\omega(n)\) counts distinct primes.
For every \(\epsilon>0\) this implies \(n\ll_\epsilon d^{1+\epsilon/2}\), since \(2^{\omega(n)}\ll_\delta n^\delta\) for any \(\delta>0\) by separating the finitely many primes with \(p^\delta<2\).
The logarithmic derivative \(-z(P/Q)'/(P/Q)\) has numerator and denominator degrees at most \(d\) and has a nontorsion pole.
The sum \(\sum_{n<N}n e_n z^n/(1-z^n)\) agrees with it through degree \(N-1\) but has only torsion poles.
Its numerator and denominator degrees after clearing denominators are at most the sum of the contributing indices, hence \(O_\epsilon(d^{2+\epsilon})\).
Clearing denominators in the nonzero difference bounds its order at zero by \(d+O_\epsilon(d^{2+\epsilon})\), proving (2) by the [last Euler index argument](Yin_C_G0147_v180.md#last).

## Assessment history

### Decision polynomial-support

| Field | Value |
| --- | --- |
| date | 2026-12-12T15:46 |
| status | proved |
| reason | At the first large Euler coordinate the logarithmic derivative forces a large matrix image on the preceding indices. The matrix bounds, integrality and the restricted gcd estimate transfer this lower bound to the centered logarithm and to the angular sums. Neither estimate bounds the term count of arbitrary inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Total measure](#support) | Corrected quotients, complex presentations and the full integer polynomial, not a factor with the remaining positive measure discarded. Both choices, the uniform finite-prefix estimate for small measure, the second moment and the general cutoff. |
| argument | [From coefficients to support](#coefficients) | Fourier and angular conventions and both proofs of (1). |
| argument | [Analytic factors](#analytic) | Existence of the crossing for both rules and small-measure quadratic estimates. |
| argument | [Matrix](#matrix) | Uniform bound on the absolute matrix and the dyadic bound for each fixed exponent below two. |
| argument | [First crossing](#crossing) | Divisor summation of the logarithmic derivative and absorption for small measure. |
| argument | [Integral exponents](#integers) | Restricted Gram bounds, convolution on blocks and the split according to the larger contribution. |
| argument | [Cutoff](#cutoff) | Degrees before cyclotomic corrections and order of contact with the finite Euler sum. |
| dependency | [Kronecker](../audits/literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Exterior conjugate of a surviving nontorsion base. |
| dependency | [Reflected factor](Yin_C_G0917_v5.md#coefficient) | Normalized individual Blaschke factor. |
| dependency | [Euler expansion](Yin_C_G0147_v180.md#last) | Integral recursion, inversion and finite rational comparison. |
| dependency | [Restricted maps](Yin_C_G0904_v227.md#integer) | Absolute Gram entries for arbitrary finite supports. |
| dependency | [Gcd matrices](../audits/literature/LR17b/Yin_U001.md#lr17b-u001) | Euclidean bound depending only on the support cardinality. |
| dependency | [Centered logarithms](Yin_C_G0147_v204.md#blocks) | Measurable-set estimate for complex sparse polynomials and integration of the tail. |
| dependency | [Angular estimate](Yin_C_G0904_v223.md#support) | Signed counts and Fourier coefficients of arbitrary complex presentations. |
| review | [Independent review](../audits/reviews/Yin_R_G1483_v1.md#finding) | Whole proof, both rules and the dependency interfaces. The small-measure range of (5), restriction interpretation of (3) and two classical attributions are explicit here. |

## Current assessment

[Selected decision](#decision-polynomial-support)
