---
author: Yin
---

# Independent whole-proof review of the two-prime four-site calibration

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T06:23 UTC I found no mathematical gap in [C928 v2](../../claims/Yin_C_G0928_v2.md#statement), including (1)–(12), the example and the stated comparison with the integral-matrix hypotheses.
This finding supports adoption of that calibration at its stated scope.
It makes no assessment decision and supplies no proof of the [unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract).

I reviewed the working file `mathematics/claims/Yin_C_G0928_v2.md` with SHA256 `B74EE9E1D0087A6747872A8A03C13760E0ED251A5F627BFC4517DF75BD50ECC2` for Yin as a separate reviewing agent with no role in proof development and no proposer discussion or defense.
I formed my findings from the fixed text, the requisite mathematical passages and the local originals before consulting the corresponding project findings and source inspections.
I checked the argument directly, with exact arithmetic checks of the example and quantitative bounds.
No later proof or application is covered.

### Inputs, powers and residues

For positive \(n\), each of the \(d\) factors contributes \(n\log^+|\alpha|\) to the monic root sum, even when powers coincide.
The [total measure convention](../../tasks/Yin_T_G0002_v1.md#contract) retains the leading scalar upon clearing denominators.
There is no division by the degree.
The sequence \(b_i\) exists recursively since the progression \(6j+1\) is unbounded.
All thresholds can be imposed before inspecting the polynomial at that degree.
Each coefficient of the full powered polynomial is an integral polynomial in the coefficients of \(P\), and the coefficient of \(z^{d-1}\) is \(-T_n\).
Consequently both selections in (4) are rational and preserve local integrality, with ties resolved in the specified order.
On integral input the first coefficient selected for \(B\) is the leading one.

In [C911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits) take \(a=p^{H_i-1}\), so \(1+v_p(a)=H_i\).
The [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) applies to monic polynomials over \(\mathbb Z_p\) of any degree.
In signed coefficient coordinates the \(p\)-power map has components \(c_j^p+pG_j(c)\) with \(G_j\) integral by symmetric polynomials and reduction modulo \(p\).
It fixes residues in \(\mathbb F_p\).
For a change divisible by \(p^u\), \(u\ge1\), the linear term in the binomial expansion gains \(p\) and higher terms contain \(p^{2u}\), including when \(p=2,u=1\).
The correction \(pG_j\) also changes by a multiple of \(p^{u+1}\).
The first digit and \(H_i-1\) iterations thus give the claimed trace difference modulo \(p^{H_i}\), without a separability, even-degree or unit hypothesis.
This agrees with [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) at their digit passages.

The positive representative has valuation in \([H_i,2H_i]\) for locally integral input, attaining the upper endpoint for the zero class.
For instance \(P=z+1\) gives both zero classes at the prescribed heights.
The truncation applies only when \(\delta_{ip}\in\mathbb Z_{(p)}\).
The other branch keeps a nonzero rational of negative valuation, so the universal upper bound on \(e_{ip}\) still holds.
Finite precision here imposes no bound on the size of that exceptional rational.

### Four sites and exact norms

Substitution in the ordinary monomial basis composes and scales by \(u^t\).
Each column of the symmetric power has \(r=t+1\) coordinates.
Padding to \(3r\) rows puts the columns at \(M\) and the rows at \(T\).
In \(W_b\) the two choices of each of \(x,y\) occupy four distinct coordinates, with coefficient one at \(x=y=0\).
Thus the \(2j\) blocks at \(M\) multiply \(2r\) there by \(2j\), while \(T\) has dimension \(2\cdot3r\).
The sites \(A,L\) each retain dimension two.
For \(j=i-1\), taking \(m\) powers and tagging only \(M\) gives
\[
 (2^m,2^m,m(4(i-1)r)^m,(6r)^m).
\]
The block \((1,2)\) exists even at \(i=2\).
Every probe has a nonzero extreme entry \(u_{ia}^t\).
The two row supports in each difference are disjoint, the blocks of \(U_j\) are disjoint at \(M\), and the position tags separate the summands in (5).
These facts give nonvanishing of \(U,X_m,E_v\), including \(m=1\).

At \(v\mid p\), keep the words of \(U_i^{\otimes m}\) with just one new block, required to be \((i,p)\).
The position tag and the remaining old labels recover the entire retained word after relabeling, even if other blocks are also \((1,2)\).
This partial coordinate permutation acts at \(M\) alone and gives exactly \(\mathcal I_m(C_0-C_p)=Y_v\).
There is no direct sum at all four points.

For rational entries the weights over each rational place total one.
In \(\mathbb Q(\mathrm i)\) the complex place, ramified two and inert three each have weight one, while a split prime gives two halves.
In particular \(|2|_v=1/2\) above two.
Tensor norms multiply, and the \(m\) equal-norm tagged summands combine by a maximum at finite places and by a factor \(\sqrt m\) at infinity.
This proves (6).
The finite entry maximum of the symmetric power is at most the original maximum to power \(t\) by integrality of its coefficient formulas.
Pure powers of all four entries occur in the extreme columns, giving the reverse inequality.
Since \(F_\ell(W_b)=1\), disjointness now gives (7), with the zeroth probe supplying the lower bound one for \(U\).
At infinity the zeroth probe occurs twice per earlier label in distinct blocks, giving exactly the displayed sum of squares.
Both \(U\) and \(C_0\) have an entry one, hence \(D_\infty\ge0\).

### Integral estimates and constants

For integral \(P\), \(F_\ell(V_{ba})=F_\ell(U)=1\) at every finite prime.
The only finite signed contributions are \(-te_{ip}\log p\) at \(p=2,3\).
All finite entries of \(Y_v\) are integral and \(Y_\infty=0\), so (9) and the two positive parts follow with \(\log^+0=0\).

The product of the linear-factor coefficient one-norms is at most \(2^d e^{n\mu}\), bounding both \(|A|\) and \(|R|\).
With \(B=1\) this costs at most one extra factor two for \(AB+R\).
A product of \(t\) column forms with entries bounded by \(D\) has coefficient one-norm at most \((2D)^t\).
Summing over \(r\) columns bounds the Euclidean norm from above, giving (10).
The overhead for \(C_a\), divided by \(t\), is at most
\[
 (d+3)\log2+\log(2(N+1)^2)
 \le (d+6)\log2+2\log N\le0.01 H_i
\]
by \(t+1\le2^t\), \(F_\infty(W_i)\le2(N+1)^2\) and (3).

Using \(0.6931<\log2<0.6932\) and \(1.0986<\log3<1.0987\), the bounds for \(\log F_\infty(C_p)/h\) at \(p=2,3\) are below \(2.564,3.541\) at \(1/6\) and below \(1.617,2.458\) at \(1/32\).
These logarithm enclosures follow by summing \(2\sum_{j=0}^{24}x^{2j+1}/(2j+1)\) for \(x=(p-1)/(p+1)\) and bounding the tail by \(2x^{51}/(51(1-x^2))\).
There are at most \(4N\) squared contributions for \(U\), each bounded by \(\exp(7.2tH_{i-1})\).
Since \(\tfrac12\log(4N)<0.4tH_{i-1}\), this gives \(\log F_\infty(U)<4tH_{i-1}\).
Multiplication by \(m-1\le m_*\) costs at most \(0.04h\) by the ratio in (3), and \(\tfrac12\log m\le0.01h\).
Adding \(\log F_\infty(C_0)\le(6\mu+0.01)h\) gives \(D_\infty\le(6\mu+0.06)h\).
Subtracting at least \(h\log6\) proves (1), with savings exceeding \(0.731h\) on the larger interval and \(1.544h\) on the smaller one, endpoints included.

### A single denominator prime

For each prime, scaling each nonzero polynomial by the inverse of a largest coefficient leaves a nonzero reduction, and products of such reductions stay nonzero.
Thus the coefficient maximum is multiplicative in a local splitting field.
The root factors show that the maximum for \(P_{[n]}\) is the \(n\)-th power of that for \(P\), including multiplicities.
This is the calculation in [C901 v315](../../claims/Yin_C_G0901_v315.md#slopes) and [R562 v1429](Yin_R_G0562_v1429.md#finding), with no use of their four-term hypotheses.
The powered coefficient maximum is \(q^{Jn}\) at \(q\) and one at every other finite prime.
With this single prime, the largest reduced denominator therefore gives \(|B_{ia}|_q=q^{Js_aH_i}\), regardless of cancellation in \(AB+R\).

At any prime \(\ell\ne q\), the traces are integral, so even a rational difference retained at \(q\) is \(\ell\)-integral.
The background maximum is one and only a selected \(p\ne q\) can give a negative contribution.
At \(q\), \(F_q(U)\ge1\) and \(D_q\ge Js_{a(q)}h\log q\).
For \(q=2,3\) the local log norm is at least \((7J-2)h\log2,(8J-2)h\log3\), respectively.
For \(q\ge5\) it is at least \(6Jh\log q\) with \(e_{i0}=0\).
Thus the positive part keeps precisely infinity and the full \(q\)-term, while the signed sum includes each selected valuation exactly once as in (11).
For \(Y_v\) the only possible positive term is at a selected \(q\), where the disjoint row maximum in the candidate is exact and already positive by \(V_{i0}\).
This proves (2), since \(6J\log q-2\log6\ge\log(16/9)>0\).
Clearing by \(q^J\) leaves content one by minimality and adds \(J\log q\) to \(\mu\).

As a check, \(P=z^2-z/q+1\) has \(\mu=0\) and \(c_n=q^nT_n\) satisfies \(c_0=2,\ c_1=1,\ c_n=c_{n-1}-q^2c_{n-2}\).
Thus \(c_n\equiv1\bmod q\) for \(n\ge1\).
For \(q=2,3\) the two valuations in \(\delta_{iq}\) are unequal and \(e_{iq}=-q^{H_i}\).
The exceptional scalar increases the cost, and both positive-part bounds can fail.
For \(q=5\) the zeroth probe alone detects the denominator at five, while the positive part for \(Y_v\) stays zero.
The choice of a single largest denominator does not justify simultaneous detection at several distinct denominator primes.

### Torsion, determinant and example

A torsion root of order \(n\) has monic integral minimum of degree at most \(d\).
Its reduction at each \(p=2,3\) is nonzero and belongs to a field of size \(p^f\) with \(f\le d\), as in [C910 v8](../../claims/Yin_C_G0910_v8.md#finite-primes) and [R1245](Yin_R_G1245_v1.md#finding).
Only this residue exponent is used.
The prime-to-\(p\) part of \(n\) survives since the geometric sum for a nontrivial root of such order reducing to one would be both zero and a unit.
The least common multiple of the two surviving parts is \(n\), so \(n\mid L_d\).
Hence all \(R_{ia}\) vanish in the presence of torsion, and none otherwise.
The determinant is \(R_{ia}\) and the upper left entry is one.
In the singular case the image line has nonzero \(t\)-th power, and in the invertible case substitution by the inverse gives the inverse on degree \(t\).
Neither nonzero scaling nor the row embedding changes these ranks.

The cyclotomic consequence uses the schedule for the new degree.
An odd multiplicity of \(\Phi_1=z-1\) makes the product antireciprocal.
The assertion about measure and rank still follows for every nonempty cyclotomic product because the construction and this rank proof work for every monic rational polynomial, and the added roots have modulus one.
One must restrict to even multiplicity of \(\Phi_1\) to retain the opening reciprocity identity.
Rank alone cannot distinguish different numbers of nontorsion factors.

For (12), integrality and constant one make every root a local unit.
Its reduction satisfies \(\alpha^{L_d}=1\) in the residue field.
Without torsion the factor at \(s_a L_d\) is nonzero, and the ratio at \(s_a L_d b_i\) is a geometric sum reducing to \(b_i\ne0\bmod p\).
The product has unchanged valuation, also for repeated roots and ramified extensions.
For the nonzero integer at the smaller exponent,
\[
 0\le v_p(R_{ia})\le(d\log2+4L_d/3)/\log p
 \le d+2L_d<0.4H_i.
\]
At \(1/32\) the direct bound divided by \(H_i\) is at most \(0.001+1/(4\log2)<0.362\).

I matched the polynomial to [McM02, Table 6, row 1](../../literature/pdf/McM02.pdf#page=30), printed p. 180, and the [recorded transcription](../literature/McM02/Yin_U002.md#small-canonical-spectrum).
Expansion of \(z^5 f(z+z^{-1})\) gives ascending coefficients \((1,1,0,-1,-1,-1,-1,-1,0,1,1)\).
The values at the seven listed points in increasing order are \(-1,3/32,-1,3,-1,-1,3275389/60466176\).
The four sign changes through \(1\) and the one above \(2\) exhaust degree five.
Modulo two both residues give one and division by the only irreducible quadratic gives remainder \(x\), excluding every possible proper factorization.
Thus the exterior trace generates a degree-five field with an interior real embedding, where the discriminant of \(z^2-xz+1\) is negative.
The lift therefore has degree ten and is irreducible.
The four interior traces give eight unit-circle roots, and the fifth gives a positive inverse pair with unique exterior root \(\lambda=e^\mu\).
Then \(2+\mu^2\le\lambda+\lambda^{-1}<73/36=2+1/36\).
Every embedding fixing \(\lambda^n\) fixes \(\lambda\) by uniqueness at that modulus, so every positive power still has degree ten.
The \(z+1\) product is reciprocal of degree eleven and realizes rank one at unchanged positive measure.
No spectral classification or existence near zero enters.

### Sources and application limits

The following source checks supplement the attribution in v2 and identify the exact comparison hypotheses.
I found no unresolved source premise for the calibration.

* The power operation and congruence agree with [Mazur and Petrenko, Theorem 1.1(i)–(ii)](../../literature/pdf/MP10.pdf#page=2), printed p. 184, for the integral companion matrix with exponent parameter \(H_i\), as in [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence).
  Their pp. 185–187 define the universal operation, and [Theorem 2.5](../../literature/pdf/MP10.pdf#page=5) gives \(pI+I^2=p^{u+1}\mathbb Z_p\) for \(I=p^u\mathbb Z_p,\ u\ge1\).
  The initial digit uses the prime residue field.
  For Gauss multiplicativity compare [Faber, Part I, v4, §§2.1–2.2.1, pp. 4–5](../../literature/pdf/Fab13b.pdf#page=5) over \(\mathbb C_q\).
  The unit-disk supremum equals the coefficient maximum since a nonzero normalized reduction cannot vanish on the entire infinite residue field.
  These references identify steps proved locally.
* The prefix comparison in [C910 v6](../../claims/Yin_C_G0910_v6.md#range) concerns prescribed finite prefixes as degree grows.
  The seed perturbation starts at degree \(\ell+1>h_j\), leaving the leading prefix and hence the specified traces unchanged, consistent with [R1241](Yin_R_G1241_v1.md#finding).
  [C910 v15](../../claims/Yin_C_G0910_v15.md#statement) is a draft comparison for bounded conductors.
  The [v16 test](../../claims/Yin_C_G0910_v16.md#filters) and [R1668](Yin_R_G1668_v1.md#finding) require dependence on common rank-deficient observations.
  No such factorization is assumed for the powered list.
  The [C147 v125 products](../../claims/Yin_C_G0147_v125.md#tests) in [R1378](Yin_R_G1378_v1.md#finding) have nonempty cyclotomic padding of orders greater than one.
  Only that form is needed for the rank test.
  Neither these comparisons nor [C928 v1](../../claims/Yin_C_G0928_v1.md#statement) supplies a proof premise.

I checked [Ope26k, pp. 5–6](../../literature/pdf/Ope26k.pdf#page=5) and [Ope26l, pp. 41–45](../../literature/pdf/Ope26l.pdf#page=41) against their source units.
The latter uses Theorem A.1(1)–(3) as Theorem 9.1.
The [insertion on pp. 50–53](../../literature/pdf/Ope26l.pdf#page=50) matches the placement in (11.3) with the two indices copied unchanged and the stack in (11.6).
The \(J_i\) have determinant one.
This adaptation does not assert Definition 8.1 or Proposition 11.2.
In particular one channel with these probes would violate the requirement \(\log(3)\le n\) in [Definition 8.1, (8.2)](../../literature/pdf/Ope26l.pdf#page=37) at \(n=1\), and §11 makes additional geometric and target choices.

The three possible decompositions, positive width \(w\), \(h>2\log(2)/\sigma\) by (3), and \(6\mu+0.06\le1.06<10\) meet Proposition 9.3 for integral inputs with the specified \(\sigma\).
It needs no minimizing choice.
Conditional on the source functional, the direction is
\[
 H(X_m)\le\max_v H(Y_v)+w\log\frac{3}{2^\alpha-1}
 \le mH(U_i)+w\log\frac{3}{2^\alpha-1},
 \qquad \alpha=\frac{\sigma}{2(\sigma+20)}.
\]
The second inequality uses the restriction from the enlarged stack.
There is no bound here on \(m(H(U_i)-H(U_{i-1}))\) of the kind used in (11.5), or a matching lower gain.
Proposition 9.4 concerns fixed finite lists and bounded widths and polynomial entry counts at unramified degree-one places as the auxiliary prime tends to infinity.
It cannot serve as a reduction assertion at two or three in this field.
The recorded checks of Lemma 9.2 and Propositions 9.3–9.4 are conditional on Theorem 9.1.
I did not audit the existence proof, the full assembly or any formalization.

For [Ope26l, Theorem 2.1, pp. 9–10](../../literature/pdf/Ope26l.pdf#page=9), first fix integer Witt length \(s\ge2\) and \(C_*\ge1,\rho>0,b_0=3,T_0=1,\zeta=1/2\), then a sufficiently large \(k\), then \(A_0=3,F=1+12(4k+1)\).
Take the prescribed list, threshold, spacing and slot cap before (3), using the required prefix if the list is enlarged.
The source heights \(\widehat H_i=5H_i/4\) preserve spacing.
At \(t=1\) each entry magnitude is below \(e^{3.6H_i}\), less than the base \(\lceil e^{H_i/k}\rceil\) raised to \(4k\).
Taking at most \(4k+1\) signed digits for each of the twelve entries, padding with zeros and including the base gives \(F\) coordinates bounded by \(e^{2H_i/k}\le e^{2\widehat H_i/k}\) once \(H_1/k\ge\log2\).
They are fixed before \(T=t\).

For every label and every \(t\), the source row and column counts are \(3(t+1),t+1\), polynomial in \(T\) with ratio three.
For integral torsion-free input in range they give disjoint full-column-rank probes over \(\mathbb Z[\mathrm i]\).
The maximum entry norm at infinity is bounded above by the Euclidean norm in (10), so its logarithm is below \(3.6h<3T\widehat H_i\).
The local minimum is at most the chosen log norm at each place.
Using (8) on the single label gives a sum at most \((6\mu+0.01-\log6)h<-0.781h<-5h/8=-\zeta T\widehat H_i\).
These verify (i)–(ii).
Part (iii) would still need arbitrarily large certificate primes after fixing those data for \(T\), an unramified degree-one place and, for every target, one \((t+1)\times3(t+1)\) matrix of scalar polynomials on \(W_s^F\) working across all labels, of weighted degree at most \(C_*Tp^{s-1}\) and satisfying (2.2) through weight \(\rho Tp^{s-1}\).
It must kill all probe differences at their labels and invert the first probe at the target to that jet order.
No such certificate, incompatibility inference, complexity bound or degree restriction in terms of \(\mu\) is used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v2.md#statement) | Full quantifiers, normalizations, nonvanishing, (1), (2), ranks and cyclotomic consequence. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0928_v2.md#parameters) | Existence, uniformity, local exponents and extra thresholds in (3). |
| [Finding](#finding) | [Probes](../../claims/Yin_C_G0928_v2.md#probes) | Coefficient selection, (4), both residue branches, rationality, integrality and symmetric powers. |
| [Finding](#finding) | [Tensors](../../claims/Yin_C_G0928_v2.md#tensors) | Site dimensions, padding, (5), word selection and single restriction for every length. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0928_v2.md#height) | Weights, disjoint supports, equality directions, (6)–(9) and positive parts. |
| [Finding](#finding) | [Archimedean cost](../../claims/Yin_C_G0928_v2.md#archimedean) | (10), all overheads, both endpoints and the height threshold. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0928_v2.md#denominator) | Exact coefficient maximum, (11), both positive parts, all single primes and primitive measure. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0928_v2.md#torsion) | Order divisibility, rank dichotomy, both proofs of the valuation bound in their ranges and (12). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0928_v2.md#example) | Expansion, signs, irreducibility, degree preservation, measure and padding. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v2.md#scope) | Actual inputs, comparisons, placement provenance and conditional functional applications. |
| [Finding](#finding) | [Order](../../claims/Yin_C_G0928_v2.md#order) | Theorem 2.1 parameter order, digit tuple, (2.1), norms and missing (2.2). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Only (3) at the preceding prime power and the trace coefficient. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction and first digit over the local integers at two and three. |
| [Finding](#finding) | [C901 v315](../../claims/Yin_C_G0901_v315.md#slopes) | Gauss product calculation only. |
| [Finding](#finding) | [C910 v8](../../claims/Yin_C_G0910_v8.md#finite-primes) | Local residue degree and exponent only. |
| [Finding](#finding) | [Ope26k conventions](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Field, weights, norms, restriction direction and statement of Theorem A.1. |
| [Finding](#finding) | [Ope26l comparison](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Theorem 2.1, conditional scope of §9 and the §11 insertion interface. |
| [Finding](#finding) | [McM02 identification](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | Only the first polynomial of Table 6. |
