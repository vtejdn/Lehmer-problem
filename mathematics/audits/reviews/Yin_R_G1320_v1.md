---
author: Yin
---

# Review of Salem pairs with opposite dyadic residue orders and matching critical heights

On 10 December 2026 at 23:15–23:17 UTC a reviewing agent independently examined all five sections of the candidate for G0147 v67 on behalf of Yin.
The reviewer took no part in developing this candidate and read its text and cited mathematical interfaces without seeing its proof-generation discussion, author explanations or another review of it.
The reviewer had previously contributed to the independent preceding results G0919 v1 and G0147 v61 and had reviewed the Pisot-completion input G0147 v26.
This review checks their precise uses here and takes the fixed literature estimates at their recorded scope.

<a id="finding"></a>
## Residue concentration, joint sampling and actual heights

The five sections establish the stated opposite residue-order distributions, the common joint laws with simultaneous primitive sampling, the height error (4), and the fixed-seed and diagonal moving-seed conclusions for positive delay increments \(L\).
For the first existence statement both delays must tend to infinity.
The reviewer requested an explicit sign for \(L\) and verified the positive-multiple hypothesis in the final candidate.

### The two completions

The quadratic Pisot minimum is monic, irreducible and nonreciprocal up to a scalar.
The cited completion proof bounds every torsion order by \(32\cdot2^2=128\) and gives a simple real exterior root converging to the seed.
Each delay is prime to all odd primes through 128, and is divisible by every power of two through 128 once \(u\ge7\).
Reduction in characteristic two takes each primitive root to a root of exact odd-part order, so (1) leaves only odd parts one and three.
In the first case evaluation gives \(-2z\).
In the second case \(\eta=z^h\) has order three, and the root equation is \((\eta-1)(z^2-1)=(\eta+1)z\).
Since \((\eta+1)^2/(\eta-1)^2=-1/3\), it contradicts the integrality of \((z-z^{-1})^2\).
Thus the complete polynomial is the Salem minimum, and its sign at \(\gamma\) places its unique exterior conjugate above \(\gamma\).
Transitivity carries one member of any putative power collision to the unique dominant conjugate, excluding collisions.

In characteristic two the factor \(X^{n'}+1=(X^s+1)^{2^v}\) has exact residue-order multiplicities \(2^v\varphi(m)\) for \(m\mid s\), by separability for odd \(s\).
For \(n\) the order-one block has multiplicity exactly \(n\), and the order-three factor has two distinct roots.
The upper bound (2) follows by summing \(\varphi(m)\le T\) over divisors of \(s\) through \(T\).
With the growing least common multiple, \(\log L=2\psi(Y)\sim2Y\) follows from the \(\psi\)-estimate at modulus one, and \(2^v=2^{2\lfloor\log_2Y\rfloor}\le Y^2\).
Thus \(L=o(n)\), \(v<u\) eventually and the proportion in (2) through \(d_{n'}^{1-\delta}\) tends to zero.
For \(a,m\le Y\), all \(a\)-th preimages of an \(m\)-th root have order dividing \(am\mid L\), giving exact equality of the two polynomials there.
For any monic \(P\) of degree \(d\) the product of \(P\) over those \(a\) preimages is \((-1)^{(a-1)d}P_{[a]}(z)\), so the equal even degree parities give equality before taking absolute values.

### Simultaneous sampling and the height error

Writing \(h=r+Ak_h\) gives \(X^h=X^{r\bmod a}Z^{\lfloor r/a\rfloor}(Z^{k_h})^{A/a}\) on \(X^a=Z\).
The resultant product in (3) uses the same \(Z,U\) across all powers.
Each conditional factor has two terms of the same modulus, bounded below by \(\min_{|X|=1}|f(X)|>0\).
For Haar \(U\), requiring one such factor to have modulus at most \(v^{1/a}\) restricts its argument to arcs of measure \(O_f(v^{1/a})\).
A union over the \(a\) factors suffices for the product, without an independence assumption.
On each circle graph, taking the rotated product gives integral coefficients of length at most \(6^a\) and the measurable-set Turán bound gives a uniform positive sublevel exponent.

For frequencies through \(H=\lfloor M^\beta\rfloor\), \(k_h>H\) excludes every nontrivial relation \(i+jk_h=0\), and every nonzero frequency has polynomial size in \(M\).
Summing the Ramanujan estimate over \(O(H^2)\) frequencies and the two graphs discards \(O(M^{2\beta+\epsilon/4+o(1)})\) conductors for the required character accuracy.
The small-value lemma applies separately to the finitely many polynomials of bounded length and degree \(O(M^2)\), and hence can use the same final exceptional set.
At clipping threshold \(t=M^{-\beta/3}\) the two Fejér errors have sizes \(O(M^{-2\beta/3}\log M)\) and \(O(M^{2\beta-\epsilon/4}\log M)\).
Both save a power for the chosen \(\beta\), for the clipped logarithms, their coordinatewise maximum, and the small-value cutoffs.
At any threshold \(t\le v\le1/2\) the cutoff Lipschitz cost is bounded by the same \(O(1/t)\).
Layer integration therefore bounds the primitive log-moment tails by the integrable power-law tail of the Haar target plus \(O(M^{-\kappa}(\log M)^p)\), using the pointwise lower cutoff \(M^{-C}\).
The integrable tails on the two continuous spaces follow by their own sublevel bounds.
Weak convergence for fixed clips, followed by uniform integrability of each coordinate's \(p\)-th power, gives the claimed Wasserstein convergence for finite \(p\).
For the particular two-coordinate maximum the moving clip and tail estimates themselves give the stated power-saving error.
There are finitely many residues \(r\bmod A\), so varying \(r\) does not require a single residue-independent limiting law.

All power minima retain degree and have distinct positive total measures for distinct exponents, so the Sylvester resultant for the selected pair is nonzero.
The projective height subtracts the normalized log common ideal norm from the primitive archimedean average.
The open lower end of \((M/2,M]\) ensures that no two conductors have a prime-power ratio, and the Chinese remainder bound charges the whole weighted ideal loss once to \(\log|\operatorname{Res}(F,G)|\).
Each Sylvester row has Euclidean norm bounded by the corresponding coefficient length, giving the stated \(d_h(a+b)\log6\) bound.
The orbit average of the maximum lies in \([0,\max(a,b)\log6]\) by the nonzero integer norm in one coordinate and the length bounds.
The torus target is bounded as well, by integration of the tail estimate or by the circle convergence.
Consequently the exceptional contribution is \(O(M^{\epsilon-1})\), and the normalized ideal loss is \(O_c(1/\log d)\).
Fixing one admissible \(\epsilon\) gives (4) with the displayed dependencies.
Nonnegative absolute errors give its restriction to even orders.
The divisor expansion for \(q/\varphi(q)\) gives \(\sum_{M/2<q\le M}1/\varphi(q)=O(1)\).
Cauchy–Schwarz then gives totient mass \(\gg M^2\) even on the even orders of the band, and bounds the count of any subset of weight \(\eta M^2\) by \(O(\sqrt\eta M)\).
Markov's inequality gives the two exceptional proportions after a union over the fixed finite pairs and both delays.

### General seed and moving seed

After canceling \(J\), the numerator and denominator of \(R\) are coprime of degree \(D_0>0\) and take nonzero values at zero.
For \(R=S_0^t\) of maximal permitted dyadic depth, \(t\le D_0\) since rational-map degrees multiply.
For odd \(u\), \(W(0)\ne0\).
For even \(u\), the vanishing of \(W\) would put \(S_0\) in the square subfield and contradict maximality.
Differentiating a reduced rational function of degree \(D_0/t\) shows that \(W\) has numerator degree at most \(2D_0/t\).
At a zero of \(X^u-S_0\) of order \(b\) the derivative identity forces \(W\) to vanish to order at least \(b-1\), also when formal differentiation annihilates the leading term.
Poles supply no additional roots of the cleared numerator.
Restoring the \(t\)-th power and \(J\) bounds the multiplicity by \(\deg J+t+2D_0\le3D\), which also bounds monic factors after reduction.
For symmetric reduction the normalization by \(f(0)=\pm1\) gives a nonzero first coefficient difference of modulus at least two.
The reflected outer polynomial can be normalized at zero to \(e^{m(f)}\), and common circle zeros cancel in both bounded quotients.
Dividing at the first discrepant coefficient and applying the rotation-average coefficient bound gives \(2e^{-m(f)}\le2(1-e^{-2m(f)})\).
The positive root yields \(M(f)\ge\gamma\), with equality for the displayed quadratic.

For \(D=2^s\) the Rouché perturbation has \(D\) roots inside the circle and its one remaining root outside.
In the limit the identity \(|z+1|=|z-3|\) on the circle holds only at \(z=1\), which is removed by \(X-1\) since \(f_D(1)\ne0\).
The sign change before \(3\) then gives one simple exterior root and proves that all other roots of \(f_D\) lie strictly inside.
Its integral unit constant excludes any factor supported strictly inside, and the expression at fixed \(1<x<3\) gives the exterior limit \(3\).
Modulo two \(\bar f_D=(X+1)^D\), and the choice of delays using \(32D^2\) forces any possible torsion order to be dyadic and to divide the delay.
The nonzero sum at one and the geometric sum of odd length \(D-1\) at the other dyadic roots exclude every candidate.
At fixed \(D\) the sampling proof has fixed length, strictly positive minimum seed modulus on the circle and heights controlled with the corresponding constants.
The diagonal may impose the concentration estimate through \(d^{1-1/s}\), the desired measure accuracy, and the finitely many sampling and height tolerances at stage \(s\) before choosing the delay.
This gives the asserted common density-one conclusion for every fixed pair with measures tending to \(\log3\).
The resulting comparison concerns these actual sequences and leaves the universal interval hypothesis in G0147 v62 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Golden Salem pairs](../../claims/Yin_C_G0147_v67.md#pairs) | Torsion exclusion, positive delays, measures, full degrees, cutoff multiplicities and exact preimage equality. |
| [Finding](#finding) | [Primitive and circle joint laws](../../claims/Yin_C_G0147_v67.md#sampling) | Common parametrization, small-value and character exceptions, tails, joint Wasserstein convergence and the power saving for maxima. |
| [Finding](#finding) | [Actual height comparison](../../claims/Yin_C_G0147_v67.md#heights) | Coprimality, archimedean and finite contributions, Sylvester bound, (4), and exceptional weight and count on either band. |
| [Finding](#finding) | [Fixed seed obstruction](../../claims/Yin_C_G0147_v67.md#seed) | Derivative in characteristic two, repeated roots, and the reciprocal-reduction measure threshold. |
| [Finding](#finding) | [Moving Pisot seeds](../../claims/Yin_C_G0147_v67.md#moving) | Pisot proof and endpoint, removal of all torsion, fixed-seed constants and diagonal choices. |
| [Finding](#finding) | [Pisot completions](../../claims/Yin_C_G0147_v26.md#seed) | The full \(32D^2\) bound on torsion orders proved in the leaf, uniqueness of the Salem factor and convergence to each fixed Pisot seed. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0919_v1.md#summable) | Odd order of the residue of a primitive root in characteristic two. |
| [Finding](#finding) | [Dyadic residue counts](../../claims/Yin_C_G0147_v62.md#weight) | Multiplicity convention and quotient height on the two examples. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one von Mangoldt estimate in the specified Siegel–Walfisz leaf and its implication for the least common multiple. |
| [Finding](#finding) | [Full-power preimages](../../claims/Yin_C_G0147_v15.md#powers) | All preimages and the monic resultant sign when comparing exact evaluations. |
| [Finding](#finding) | [Primitive sampling](../../claims/Yin_C_G0147_v11.md#sampling) | Short Ramanujan sums, torus Fejér comparison and measurable-set Turán estimate. |
| [Finding](#finding) | [Very small values](../../claims/Yin_C_G0147_v11.md#small) | Uniform pointwise cutoff outside \(O(M^\epsilon)\) orders for each bounded-length polynomial of polynomial degree. |
| [Finding](#finding) | [Finite height term](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Primitive projective height and finite common ideal. |
| [Finding](#finding) | [Doubled interval](../../claims/Yin_C_G0919_v1.md#interval) | Total ideal norm over the half-open band. |
| [Finding](#finding) | [Height criterion](../../claims/Yin_C_G0147_v62.md#depth) | Scope of the sufficient uniform condition in comparison with two constructed sequences. |
| [Finding](#finding) | [Disk coefficient bound](../../claims/Yin_C_G0147_v61.md#factors) | First coefficient under division by the outer function and rotation-average Schwarz–Pick bound. |
