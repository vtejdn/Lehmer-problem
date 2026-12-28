---
author: Yin
---

# Independent review of the Krylov bound for an integral Salem perturbation

<a id="finding"></a>
## Finding on the complete intermediate claim

At 2026-12-28T06:56 UTC I found [C957 v3, (1)](../../claims/Yin_C_G0957_v3.md#statement) proved with an absolute constant for every stated Salem input, real self-adjoint realization, cyclic vector, admissible length and nonidentity orthogonal map.
This includes integral outputs of logarithmic Mahler measure zero.
The negative endpoint in the final paragraph applies to a construction seeking a smaller **positive** logarithmic measure.

I reviewed for Sheng Yin in an isolated agent context and took no part in developing the argument.
I verified the entire undecided file at SHA-256 F750FB22D167C4CF1484B3166029EC2217559FEE92D8617376282A820B627431.
I formed and reported my initial findings from this text and the relevant mathematical passages before consulting dependency decisions, prior reviews or source records.
This review covers the argument and comparisons of this intermediate claim.
It gives no Task completion finding.

### The cut and the integer norm

Failure of a uniform bound forces both summands in (1) to tend to zero.
Since \(l\ge1\), this forces \(m\to\infty\), eventually giving \(\lambda\le2\) and \(l\le m/4\).
Cyclicity at the simple trace spectrum gives strictly positive weights.
The image of \(I-T\) is the orthogonal complement of the fixed space, so \(T\) fixes the tail.
With \(\beta_j=\prod_{a=1}^j b_a\), the \((1,j+1)\) resolvent entry has residue both \(\beta_jQ_{j+1}(t_i)/S'(t_i)\) and \(p_iP_j(t_i)/\beta_j\).
Taking \(j=l-1,l\) gives both identities with \(h=\beta_{l-1}^2\), without dividing by any principal polynomial at a node.

Each minus-one row contributes \(z^2-1\).
The remaining Cayley transformation acts on the left and leaves coupling \(b_lu\) and its transpose at the tail entrance after normalization.
Expansion gives \(K\), also for \(u=0\) or an empty altered head.
Transposition makes the determinant and scalar adjugate even in \(y\), and the leading term of the normalized determinant is \(x^k\).
Monic division followed by successive subtraction of leading reciprocal lifts gives \(K\in\mathbb Z[x]\).
The irreducible \(S\) has larger degree for \(r>0\).
For \(r=0\) a nonzero skew operator gives \(\Delta>1\) by pairing imaginary eigenvalues, so the two monic polynomials differ at 2.
This proves the nonzero integer norm, and substitution of the residues gives (2).
The degree and endpoint argument also follows from the full compression formula when there is no tail.

### The uniform cross difference

Right multiplication of the Schur complement by \(zI-J_1/2\) gives \(L=zDM\) in this order, yielding \(R=(zI-J_1/2)L^{-1}\).
The identities \(D^{\mathsf T}(I-C)=I\) and \(2D^{\mathsf T}D=D+D^{\mathsf T}\) give the asserted scalar resolvent formula.
Subtraction produces \(q_1\) with the stated sign.
Since \(\deg B\le l+k-1\), the power of \(z\) in \(q_1=z^{l+k-1-\deg B}(z^2-1)\mathcal LB\) is nonnegative.
The empty summand gives the same formula.
Writing \(2z(zI-A)^{-1}-I=I+2(zI-A)^{-1}A\) verifies the determinant identity including the leading coefficient \(1+wd_0\).

Scaling the second coordinate makes the off-diagonal entries in each unrotated block equal in magnitude with opposite signs for \(|t|<2\) and equal signs for \(t>2\).
At \(t=2\) the scaled lower entry tends to zero.
Compression allows at most one expanding pair in either head, with expanding modulus at most \(\lambda\).
The orthogonal factors leave singular values unchanged, and the scales fix the vectors in the rank-one formula.
The maximum exterior norm bounds the product of expanding eigenvalue moduli and is submultiplicative, also over the complex numbers.
The perturbed identity has at most one singular value above one since every two-plane meets the fixed hyperplane.
Including the leading coefficient therefore costs at most \(|1+wd_0|+2|w|\|a\|\|b\|\le3/2+2\), also in the scaling limit.

The leading coefficient has modulus at least \(1/2\).
The uniform upper bound on the logarithm on the two circles and the resulting lower bound on its \(z\)-mean give an integrable negative part.
Averaging first in \(w\) gives the log of the maximum almost everywhere, since simultaneous zeros occur at only finitely many \(z\).
The resulting factor two gives exactly \(7e^{2\mu}\) in (3).

### Deletion, discriminant and prime

The retained lifts are distinct roots on the unit circle and \(m\le N\le2m\).
The diagonal energy is \(N\log N+O(N)\) and the ordered off-diagonal upper bound is \(-\log|\operatorname{disc}\Pi|+O(N)\).
The Vandermonde row bound gives \(D_0\ge1\), so Cauchy–Schwarz costs \(O(\sqrt{m\log(2m)(1+\log D_0)})\) in the logarithmic potential.
Moving to radius \(s\) and dividing out up to \(2l+2\) factors costs another \(O(l\log(2m))\).
For both shifts in (4), \(2\sinh v_0\tanh v_0\le\eta\le2\sinh v_0\) gives \(1/N\le v_0=O(m^{-1/2})\).
Thus the radial estimate applies and \(nv_0=O(W)\) for every allowed deletion.

Transporting one root to \(\lambda\) rules out equal powered roots by uniqueness of the maximal modulus and rules out a powered root in the original orbit by \(\lambda^p>\lambda\).
Frobenius and the symmetric divided differences give the two lower bounds on the full orbit.
Against each removed \(\alpha\), the cross factors evaluate \(\Pi\) at \(\alpha^p\) and all \(p\) rotations of a \(p\)-th root of \(\alpha\).
The divided differences use the \(p-1\) nontrivial rotations of \(\alpha\).
Only \(\lambda\) incurs positive radial growth.
The removed pairs cost \(O_p(l^2)\) in logarithms, absorbed in \(O_p(lW)\).
The combined Vandermonde gives \((2m/N)\log p-\log 2-O_p(\mu+lW/m)\) as a lower bound for \(\log D_0\), proving (5) without assuming integrality of a sublist.

### Recovering the weights and finishing the estimate

At each deletion the final survivors were still available.
Each chosen node is consequently at most as far from \(a_0\) as any survivor, so no surviving zero occurs and the factor two in the shifted comparison follows by squaring.
The two removals per zero account exactly for \(P_{l-1}^2\) in (6), including the empty product for \(l=1\).
The ordered distances between distinct surviving traces contribute \(|\operatorname{disc}S_0|\).
The product of the retained endpoint moduli is at least \(\exp(-O(l))\) by the full integral endpoint product and the bounded removed factors.
Factoring the lift into quadratics then gives the claimed upper bound for the trace discriminant.

The resultant uses degree \(2\deg B\) and leading coefficient to power \(2n\), so the cost from (3) after taking square roots is \(7^n\exp(O(m\mu))\).
The nonnegative weights \(p_iP_{l-1}(t_i)^2/h\) have full sum one, hence retained product at most \(n^{-n}\).
Together these give \((14/D_0)^n\) up to the stated exponential error.
For deleted nodes \(D\) and \(I-D\) are contractions, so the normalized determinant and its rank-one coefficient cost \(\exp(O(l))\) even for large \(C\).
The squared minors in Cauchy–Binet sum to one, and each tail product omits at most \(2(l+1)\) retained lifts.
Only the evaluation at the exceptional trace needs the extra \(O(m\mu)\) in logarithms.
This proves (8) with constants independent of the metric and weights.
With \(X=\sqrt{1+\log D_0}\), (8) gives \(X^2\le1+\log14+O(\mu+a_m X+a_m^2)\).
Thus \(X\) stays bounded along the proposed sequence and (5) at \(31\) contradicts \(D_0\le14+o(1)\).

### Comparisons and limits

In the cubic example of v1 the skew term adds \(4(x^2-4)/9\) to \(x^2-13x/9-23/9\) before division by \(13/9\), confirming cancellation.
The Cayley transform on the complement of the minus-one space has the same image as \(I-T_1\) on the altered head.
A nonzero rational vector in the trace field is cyclic by invertibility of field multiplication.
For the displayed pair, \(f\ne0\) and \(q\ge l\) give a nonzero annihilator of degree at most \(q+l-1<m\), excluding that short representation.

For the bounded rank comparison the full unaltered operator is normal in the positive scaled metric since the original traces avoid both endpoints.
It has characteristic polynomial \(P\) and determinant modulus one, and the rank of the perturbation is \(\operatorname{rank}(T-I)\).
In v2 the polar bounds contribute at most \(3\mu\) to the logarithmic quotient norm, and the rank bound \(h_0\) gives arc count discrepancy at most \(2h_0\) by intersecting with the kernel of the difference of Hermitian parts.
The individual boundary arguments have slope \(1/2\) and jump \(-\pi\), so cancellation of slopes and equality of the two centered \(L^2\) norms give the additional \(2\pi h_0\).
For \(\mu\le1\) the fixed bound \(3+2\pi h_0\) and total measure at most \(2\mu\) give the finite binomial quotient by C147 v198 for sufficiently small \(\mu\).
The reversed integral polynomials have constant one and remain coprime since the original lift has no endpoint roots.
The nontorsion factor \(P\) cannot occur in that quotient.
This uses neither a common lattice nor strict decrease for real isometries.

The compressed trace has at most one eigenvalue above two and none at or below minus two.
A surviving eigenvalue above two makes \(R_T(1)<0\), and otherwise the scalar quadratic from a null vector has both roots on the unit circle.
Thus the endpoint condition in the final paragraph is necessary for positive measure.
For mere integrality \(T=-I\) gives \((z^2-1)^m\) and \(R_T(1)=1\), so the endpoint condition cannot be imposed on every integral output.

### Sources and depth

I checked the direct mathematical passages below and compared the applicable dependency reviews after the initial finding.
The centered Jensen formula in Hay59, Part I, §1.2, (1.2), covers boundary zeros, with powers vanishing at the center factored out first.
The Mat96 source record identifies the full-orbit arithmetic in printed (5)–(7) and the selected-prime extension used by C219.
The deleted-list estimate is a local deduction.
I found no unresolved source dependency in these uses.
I used the recorded source inspections and the reviewed comparison theorem of C147 v198 without rereading the original publications or reauditing the harmonic analysis behind that theorem.
I did not inspect development history or evaluate the existence of shrinking Salem sequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 v3 statement](../../claims/Yin_C_G0957_v3.md#statement) | All quantifiers of (1), uniformity and the shrinking sequence consequence. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0957_v3.md#cut) | Jacobi residues, Cayley compression, integral trace polynomial, coprimality and (2). |
| [Finding](#finding) | [Cross difference](../../claims/Yin_C_G0957_v3.md#cross) | Both resolvents, rank-one determinant, scaled exterior norms, circle integrals and (3). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0957_v3.md#energy) | Arbitrary deletions, radial and omitted products, complex evaluations and (4). |
| [Finding](#finding) | [Prime](../../claims/Yin_C_G0957_v3.md#prime) | Full-orbit arithmetic, each deleted interaction and (5) for every fixed prime. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0957_v3.md#norm) | Paired deletions, discriminant, resultant, weights, tail products, (6)–(8) and the limiting contradiction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0957_v3.md#scope) | Rational directions, fixed rank comparison and the positive-measure qualification on the endpoint test. |
| [Finding](#finding) | [C957 v1 matrix](../../claims/Yin_C_G0957_v1.md#strict) | Unaltered matrix and normal metric only. |
| [Finding](#finding) | [C957 v1 test](../../claims/Yin_C_G0957_v1.md#test) | Real block determinant, skew normalization, reciprocal lift and Salem positivity criterion. |
| [Finding](#finding) | [C957 v1 example](../../claims/Yin_C_G0957_v1.md#example) | Nonintegral compression and exact cancellation in the cubic example. |
| [Finding](#finding) | [C957 v2 rank](../../claims/Yin_C_G0957_v2.md#rank) | Finite signed quotient for integral outputs at fixed rank and small measure. |
| [Finding](#finding) | [C904 v154 cut](../../claims/Yin_C_G0904_v154.md#cut) | Positive spectral measure and rank-one expansion only. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Singular products and exterior norms, including complexification. |
| [Finding](#finding) | [C904 v217 energy](../../claims/Yin_C_G0904_v217.md#potential) | Radial logarithmic series and omitted factors only. |
| [Finding](#finding) | [C219 v1 prime](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Degree preservation, nonvanishing, Frobenius and symmetric quotient for the full list. |
| [Finding](#finding) | [C904 v138 discriminant](../../claims/Yin_C_G0904_v138.md#discriminant) | Algebraic identity for a quadratic lift without integrality of the sublist. |
| [Finding](#finding) | [C904 v122 compression](../../claims/Yin_C_G0904_v122.md#signatures) | Cauchy–Binet formula and convex weights only. |
| [Finding](#finding) | [C950 v1 polar estimate](../../claims/Yin_C_G0950_v1.md#polar) | Equation (1) for the two matrices of determinant modulus one. |
| [Finding](#finding) | [C934 v15 phase](../../claims/Yin_C_G0934_v15.md#phase) | Individual arguments and radial convergence in the arc comparison. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Fixed norm, small sum of measures and constant-one integral polynomials in (1). |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Independent coverage of the comparison theorem used in the fixed rank argument. |
| [Finding](#finding) | [R2445](Yin_R_G2445_v1.md#finding) | Fixed rank threshold and binomial quotient in C957 v2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and logarithmic boundary integrability. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Full-list finite determinant normalization and degree-preserving prime only. |
