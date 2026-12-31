---
author: Yin
---

# Arithmetic of separated monomial shifts of rational functions

<a id="origin"></a>
## From the circle estimate to an integral denominator

This project deduction was developed for Sheng Yin on 30 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question comes from the [differential equation test](../strategies/Yin_S_G0071.md#mechanism).
The [circle estimate in C1007 v1](Yin_C_G1007_v1.md#statement) bounds the loss in recovering a single term of a rational sum.
For an integer polynomial given by such a sum, the additional issue is the cost of clearing the denominators.
The main agent proposed evaluating the last coefficient surviving modulo each irreducible factor of a common denominator away from zero.
This choice gives a gain from the exponent gap at every place where a root of that factor has modulus greater than one.

<a id="statement"></a>
## A bound for the common denominator and a gap for the poles

Use natural logarithms, probability arclength \(\nu\) on the unit circle and the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 m(F)=\int\log|F|\,d\nu
     =\log|a|+\sum_j\log^+|\alpha_j|,\qquad
 F(z)=a\prod_j(z-\alpha_j)\ne0,\qquad \log^+ t=\log\max(1,t).
\]
Count roots with multiplicities and write \(\ell(F)\) for the sum of the absolute values of the coefficients.
Use the larger of the numerator and denominator degrees in lowest terms for the degree of a nonzero rational function.
Represent each irreducible factor over \(\mathbb Q\) by a primitive integer polynomial of positive leading coefficient.
A nontorsion factor here is such a factor with a nonzero root of infinite multiplicative order.

Fix an integer \(s\ge2\) and a real \(A>0\).
Take the constants \(C_s>2s\) and \(c_s>0\) of [C1007 v1, (1)](Yin_C_G1007_v1.md#statement), with the choice in its [induction](Yin_C_G1007_v1.md#elimination).
Suppose \(b\ge1\) and
\[
 \begin{gathered}
 P=\sum_{i=1}^s z^{n_i}A_i\in\mathbb Z[z],\qquad
 P(0)\ne0,\qquad m(P)\le1,\qquad
 A_i\in\mathbb C(z)^\times,\qquad \deg A_i\le b,\\
 0=n_1<n_2<\cdots<n_s\quad\text{integers},\qquad
 q=\min_{1\le i<s}(n_{i+1}-n_i)\ge\max(C_s b,A b^2).
 \end{gathered}                                                     \tag{1}
\]
Put
\[
 g=sb,\qquad U=c_s(1+2b^2/q),\qquad
 K_s=\frac{s}{1-2s/C_s}
      \bigl(s\log 2+\log s+1+c_s(1+2/C_s)\bigr).
\]
Then every \(A_i\) belongs to \(\mathbb Q(z)\).
There is a unique primitive \(D\in\mathbb Z[z]\) of positive leading coefficient such that
\[
 B_i=D A_i\in\mathbb Z[z],\qquad
 \gcd_{\mathbb Q[z]}(D,B_1,\ldots,B_s)=1.
\]
We have \(\deg D,\deg B_i\le g\) and
\[
 0\le m(D)\le
 \frac{\deg D}{q-g-\deg D}\bigl(g\log 2+\log s+1+U\bigr)
 \le K_s\,\frac{b^2}{q}.                                            \tag{2}
\]
The bound (2) uses only the linear separation in (1).

Let \(E_i\in\mathbb Z[z]\) be the primitive denominator of positive leading coefficient of \(A_i/P=B_i/(DP)\) after cancellation over \(\mathbb Q[z]\).
For the [joint torus height](Yin_C_G0904_v309.md#statement) on the original pair we have
\[
 T(B_i,DP)\le H_{s,A}:=1+c_s(1+2/A)+K_s/A.                          \tag{3}
\]
There are constants \(L_{s,A}<\infty\) and \(0<\delta_{s,A}\le\log 2\) such that each \(E_i\) divides a nonzero \(W_i\in\mathbb Z[z]\) with \(\ell(W_i)\le L_{s,A}\).
Every primitive integer divisor \(V\) of \(E_i\) satisfies
\[
                   m(V)=0\quad\text{or}\quad m(V)\ge\delta_{s,A}.   \tag{4}
\]
The same denominators away from zero occur for \(z^{n_i}A_i/P\).
Every irreducible factor of \(D\) occurs with at least its full multiplicity in some \(E_i\).

If \(0<m(P)<\delta_{s,A}\), the product of all nontorsion factors of \(P\) with their full multiplicities divides every \(B_i\) in \(\mathbb Z[z]\).
In particular every irreducible \(P\) in (1) with positive measure satisfies \(m(P)\ge\delta_{s,A}\).
For the stronger separation
\[
 q\ge Q_s b^2,\qquad Q_s=\max\{C_s,1,2K_s/\delta_{s,1}\},            \tag{5}
\]
the polynomial \(D\) is a power of \(z\) times a product of cyclotomic polynomials, with repetitions allowed.
This last conclusion uses no smallness assumption on \(m(P)\) beyond \(m(P)\le1\).

<a id="descent"></a>
## Recovering the rational coefficients

Consider all polynomial solutions over \(\mathbb C\) of
\[
           P D_0=\sum_i z^{n_i}B_{i,0},\qquad
           \deg D_0,\deg B_{i,0}\le g.                              \tag{6}
\]
Taking \(D_0\) to be the product of the individual denominators in (1) gives a solution with \(D_0\ne0\).
Each numerator multiplied by the other \(s-1\) denominators has degree at most \(g\).
For a second solution with \(D_1\ne0\), subtraction after cross multiplication gives
\[
           \sum_i z^{n_i}(B_{i,0}D_1-B_{i,1}D_0)=0.
\]
The intervals \([n_i,n_i+2g]\) are disjoint since \(q>2g\).
Each difference vanishes, so all solutions with nonzero denominator give the original functions \(A_i\).
A solution with \(D_0=0\) has every \(B_{i,0}=0\) by the same separation.

The coefficient equations in (6) form a homogeneous linear system over \(\mathbb Q\).
Row reduction over \(\mathbb Q\) gives the same pivot columns over \(\mathbb C\), so a free column gives a nonzero rational solution.
Divide out the common polynomial gcd over \(\mathbb Q\) and scale all entries together to make the denominator \(D\) primitive integral with positive leading coefficient.
The degrees remain at most \(g\).
For any two such reduced presentations, each irreducible power in one denominator divides the other by cross multiplication against a numerator coprime to that irreducible.
This proves uniqueness with the stated normalization.

Now \(DP\) is integral.
On \([n_i,n_i+g]\) its coefficients are precisely the shifted coefficients of \(B_i\), proving their integrality.
Write \(e=\operatorname{ord}_0 D\).
Since \(P(0)\ne0\) and \(e\le g<q\), the identity (6) gives \(\operatorname{ord}_0 B_1=e\).
Thus \(D/z^e\) clears the shifted terms, since \(n_i\ge q>e\) for \(i>1\).
The unshifted \(A_i\) can still have a pole at zero.

<a id="length"></a>
## Bounding the coefficient sums before cancellation

Each \(A_i\) has at most \(2b\) distinct finite nonzero zeros and poles.
Use \(F=P\) and \(K=2b\) in [C1007 v1, (1)](Yin_C_G1007_v1.md#statement) to obtain
\[
             I(A_i/P)=\int\log^+|A_i/P|\,d\nu\le U.
\]
The [circle formula for linear factors](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives integrable logarithms also for roots on the circle, and a power of \(z\) contributes zero there.
Consequently
\[
 \int\log\max(|B_i|,|DP|)\,d\nu
     =m(D)+m(P)+I(A_i/P)\le m(D)+1+U.                                \tag{7}
\]
Indeed \(B_i/(DP)=A_i/P\) off the finite exceptional set.
The left side dominates \(m(B_i)\).
For a polynomial \(F=a\prod_j(z-\alpha_j)\) the triangle inequality for the product gives
\(\ell(F)\le |a|\prod_j(1+|\alpha_j|)\le 2^{\deg F}\exp(m(F))\).
Hence
\[
              \log\ell(B_i)\le g\log 2+m(D)+1+U.                    \tag{8}
\]

<a id="places"></a>
## Evaluating the last surviving coefficient at every place

Let \(f\mid D\) be irreducible with \(f\ne z\), let \(x\) be a root of \(f\), and write \(d_f=\deg f\).
The common gcd condition gives a largest index \(i\) for which \(f\nmid B_i\).
Then \(B_i(x)\ne0\) and every later coefficient vanishes at \(x\).
Evaluating (6) at \(x\ne0\) and dividing by \(x^{n_i}\) gives
\[
                  B_i(x)=-\sum_{j<i} x^{n_j-n_i}B_j(x).             \tag{9}
\]
In particular \(i>1\).
The same \(i\) works at every place.

Use the [product formula and height normalization of C147 v322](Yin_C_G0147_v322.md#places) on \(\mathbb Q(x)\).
Count each complex embedding separately, including both members of a conjugate pair, and at finite primes use
\(\log|y|_{\mathfrak p}=-\operatorname{ord}_{\mathfrak p}(y)\log\mathrm N\mathfrak p\)
for \(y\ne0\).
Thus the sums over these indices satisfy
\[
         \sum_v\log|B_i(x)|_v=0,\qquad
         \sum_v\log^+|x|_v=d_f h(x)=m(f).                            \tag{10}
\]
Here \(h\) is the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
For a nonmonic \(f\) the finite terms in the second sum supply the logarithm of its leading coefficient.

Put \(L=\max_j\ell(B_j)\), and let \(M_v=sL\) at each embedding and \(M_v=1\) at finite primes.
When \(|x|_v\le1\), direct evaluation gives \(|B_i(x)|_v\le M_v\) by integrality at the finite primes and the coefficient sum at infinity.
When \(|x|_v>1\), each \(B_j(x)\) has modulus at most \(L|x|_v^g\) at an embedding and at most \(|x|_v^g\) at a finite prime.
For every \(j<i\) we have \(n_j-n_i\le-q\) in (9).
The ordinary triangle inequality at infinity and the ultrametric inequality at finite primes therefore give, in both ranges,
\[
           \log|B_i(x)|_v\le\log M_v-(q-g)\log^+|x|_v .
\]
Summing by (10) and then applying (8) yields
\[
  (q-g)m(f)\le d_f\log(sL)
       \le d_f\bigl(g\log 2+\log s+1+U+m(D)\bigr).                  \tag{11}
\]

By [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) the primitive \(D\) is the product of its normalized irreducible factors with multiplicities.
The factor \(z^e\) contributes zero to \(m(D)\).
Summing (11) with the multiplicities of all remaining factors gives
\[
 (q-g)m(D)\le(\deg D-e)\bigl(g\log 2+\log s+1+U+m(D)\bigr).
\]
Replacing \(\deg D-e\) by \(\deg D\) and collecting the terms in \(m(D)\) gives the first upper bound of (2), also when \(D=1\).
For the second use
\[
 q-g-\deg D\ge (1-2s/C_s)q>0,\qquad
 U\le c_s b(1+2/C_s),\qquad \deg D\le sb.
\]
This proves (2) with the indicated dependence on \(s\).

<a id="poles"></a>
## Applying the height bound to each primitive divisor

Over \(\mathbb Q\) the finite part of \(T(B_i,DP)\) is
\(\sum_p\log\max(\|B_i\|_p,\|DP\|_p)\), where the norms are coefficient maxima for \(|p|_p=p^{-1}\).
Every summand is nonpositive by integrality.
The archimedean part is exactly (7), even when the pair has common factors.
Using \(b^2/q\le1/A\) in (2) and (7) proves (3).

Apply [C904 v309, (1)–(3)](Yin_C_G0904_v309.md#statement) with one variable, \(k=\mathbb Q\), \(F=B_i\), \(G=DP\), \(H=H_{s,A}\), and both the number of embeddings used and its upper bound equal to one.
The only embedding is the identity.
In the Laurent ring \(E_i\) represents the reduced denominator, since powers of \(z\) are units there.
Thus the divisibility hypothesis of that result holds for \(E_i\) and for each primitive divisor \(V\) of \(E_i\).
Multiplying the Laurent multiple in its (2) and the corresponding integral Laurent quotient by the same sufficiently large power of \(z\) gives \(W_i\in\mathbb Z[z]\) divisible by \(E_i\) in \(\mathbb Z[z]\), with the same length.
The length bound depends only on \(H_{s,A}\).
Taking \(\delta_{s,A}=\min\{\log 2,\delta(H_{s,A},1)\}\) from its (3) gives (4).
Multiplication of the numerator by \(z^{n_i}\) leaves the orders at nonzero points unchanged.

The divisor gap uses the [bounded length input of C345 v1004](Yin_C_G0345_v1004.md#statement) at its [recorded verification scope](Yin_C_G0345_v1004.md#source), as specified in [C904 v309](Yin_C_G0904_v309.md#descent) and [R2861](../audits/reviews/Yin_R_G2861_v1.md#finding).
This includes the first assertion of [ND26, Theorem A](../audits/literature/ND26/Yin_U005.md#nd26-u005-statement) over \(\mathbb Q\) and the [reported external kernel checks and source correspondence for the two-step input](../audits/literature/Ser26/Yin_U001.md#verification).
The separate [estimate for whole pole classes](Yin_C_G0904_v309.md#orders) alone would leave the selection of an individual factor within one class unjustified.

<a id="factors"></a>
## Multiplicities and the two separation thresholds

For an irreducible \(f\) write \(v_f\) for its exponent in a nonzero polynomial over \(\mathbb Q\).
Reduction gives
\[
 v_f(E_i)=\max\{0,v_f(D)+v_f(P)-v_f(B_i)\}.                          \tag{12}
\]
By the [measure-one criterion](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), every nontorsion \(f\) has \(m(f)>0\).
Under \(0<m(P)<\delta_{s,A}\), each such \(f\mid P\) satisfies \(m(f)\le m(P)\) by additivity and nonnegativity on the integral quotient.
It cannot divide any \(E_i\) by (4).
Consequently \(v_f(B_i)\ge v_f(P)+v_f(D)\) for every \(i\).
Taking the product and using primitivity and Gauss's lemma proves the asserted integral divisibility.

The last shifted block in (6) is nonzero and disjoint from all earlier blocks.
Hence
\[
       \deg P=n_s+\deg B_s-\deg D\ge q-g>g\ge\deg B_i .
\]
A positive measure below \(\delta_{s,A}\le\log 2\) forces \(P\) to be primitive since larger content costs at least \(\log 2\).
For irreducible \(P\) the divisibility just proved would imply \(P\mid B_i\), contradicting the degree inequality.

For every irreducible \(f\mid D\) there is some \(i\) with \(v_f(B_i)=0\), so (12) preserves at least \(v_f(D)\) copies in that \(E_i\).
Under (5) apply (3) and (4) with \(A=1\), fixing the gap independently of the size of \(Q_s\).
If \(f\) were nontorsion, this would give
\[
          \delta_{s,1}\le m(f)\le m(D)
                   \le K_s b^2/q\le \delta_{s,1}/2 .
\]
This excludes all such factors and proves the assertion about \(D\).
For general fixed \(A>0\), the estimate \(m(D)\le K_s/A\) need not be smaller than the available gap.

<a id="limits"></a>
## Boundary cases and the missing implication for records

If \(0\le b<1\), all the \(A_i\) are constants and disjointness makes them integers, so \(D=1\).
For this case apply C1007 v1 to \(P(z^r)\) with degree bound one, \(K=0\) and a positive integer \(r\) with \(rq\ge C_s\).
Probability arclength is preserved under \(z\mapsto z^r\) by periodicity, giving \(I(A_i/P)\le c_s\) and hence the same conclusions.
If zero summands are allowed, discard them first and use the number of remaining terms.
The term with exponent zero must survive since each later rational coefficient has pole order at zero at most \(b<q\).
A single remaining term would allow \(A_1=P\) and yield no degree contradiction.

With \(s=2\), \(b=1\), \(A_1=1\), \(A_2=z^{-1}\) and \(n_2=N\) arbitrarily large, we have \(P=1+z^{N-1}\), \(m(P)=0\) and \(D=z\).
Thus \(P(0)\ne0\) permits \(e>0\).
The factor \(z\) in this example disappears after shifting.

For the role of integrality, take
\[
           P=\frac{2z^N-2^{1-N}}{2z-1}
            =\sum_{j=0}^{N-1}2^{j+1-N}z^j,\qquad N\ge2.
\]
Here \(A_1=-2^{1-N}/(2z-1)\), \(A_2=2/(2z-1)\) and \(n_2=N\).
This monic polynomial has nonzero constant term and all roots of modulus \(1/2\), so \(m(P)=0\).
Its common denominator \(2z-1\) has measure \(\log 2\) for arbitrarily large \(N\).
The first cleared coefficient \(-2^{1-N}\) has \(2\)-adic modulus \(2^{N-1}\), invalidating the coefficient estimate used on the right of (9).

To see why the conclusion for \(P\) uses irreducibility, take any \(R\in\mathbb Z[z]\) with \(R(0)R(1)\ne0\) and \(m(R)\le1\).
For \(b\ge\max(1,\deg R)\) and arbitrarily large \(N\), put
\[
       P=R\,\frac{z^N-1}{z-1},\qquad A_1=-R/(z-1),\qquad
       A_2=R/(z-1),\qquad n_2=N .
\]
Then \(D=z-1\), \(E_1=E_2=z^N-1\) and \(m(P)=m(R)\).
The entire factor \(R\) cancels from both ratios.
This also shows that a nonconstant cyclotomic denominator can persist under (5).

By the [strict record reduction in C933 v35](Yin_C_G0933_v35.md#records), a failure of the unrestricted gap would supply monic irreducible integer polynomials of degree \(d\) attaining the least positive measure through degree \(d\), strictly below the minimum through degree \(d-1\), with measures tending to zero.
Their constant coefficients have modulus one.
For fixed \(s,A\) no infinite subsequence could admit (1), even with varying \(b\).
The first missing step for this approach is to deduce such a representation on a subsequence with \(s,A\) fixed from the record hypotheses.

There is a direct test of the representation for prescribed shifts and \(b\).
Write \(p_j=[z^j]P\), extended by zero outside \([0,d]\).
Form the matrix
\[
 \bigl(p_{t-h}\bigr)_{t,h},\qquad
 0\le h\le g,\qquad
 t\in[0,d+g]\setminus\bigcup_i[n_i,n_i+g],
 \qquad t,h\in\mathbb Z.
\]
Its kernel consists precisely of the coefficient vectors of \(D_0\) of degree at most \(g\) for which \(PD_0\) is supported on the indicated intervals.
Full column rank excludes the prescribed representation.
For a nonzero kernel vector, read the blocks \(B_{i,0}\) from (6) and check that each is nonzero and each reduced \(B_{i,0}/D_0\) has degree at most \(b\).
These checks suffice, and uniqueness in (6) makes their outcome independent of the chosen nonzero vector.
The test supplies no general reason for the required rank deficiency or degree bounds.

## Assessment history

### Decision arithmetic-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:46 |
| status | proved |
| reason | I adopt the rational descent, (2)–(4), the factor conclusions and the prescribed-shift matrix test after R2988. I checked the choice of a last surviving term at each algebraic root, the finite-place normalization and the separate treatment of powers at zero. Linear separation gives (2). The bound for the reduced denominators uses the stronger separation in (1) and the existing verification scope of C904 v309. The hypothesis on the representation of the original polynomial is essential. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1007 v2](#statement) | Arithmetic bounds for a common denominator of a separated rational sum, the measures of primitive divisors after cancellation and a coefficient matrix test. |
| argument | [Rationality](#descent) | Recovering the individual rational functions and primitive denominator. |
| argument | [Coefficients](#length) | Estimate before the common denominator is controlled. |
| argument | [Evaluation](#places) | Product formula using the last nonzero row. |
| argument | [Poles](#poles) | Joint height and bounded length multiple. |
| argument | [Factors](#factors) | Multiplicity and the stronger separation for the common denominator. |
| argument | [Boundary](#limits) | Power at zero and the prescribed-shift rank test. |
| dependency | [C1007 v1](Yin_C_G1007_v1.md#statement) | Integrated positive logarithm. |
| dependency | [C1007 v1](Yin_C_G1007_v1.md#elimination) | Separation constants. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and height convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C147 v322](Yin_C_G0147_v322.md#places) | Normalization by all places. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and content. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Joint height, bounded length and divisor gap. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#source) | Scope of the bounded length factorization input. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record properties. |
| support | [C904 v309](Yin_C_G0904_v309.md#descent) | Rational descent in the earlier divisor result. |
| support | [R2861](../audits/reviews/Yin_R_G2861_v1.md#finding) | Source verification limits for C904 v309. |
| review | [R2988](../audits/reviews/Yin_R_G2988_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arithmetic-denominators)
