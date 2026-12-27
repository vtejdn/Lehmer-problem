---
author: Yin
---

# Independent review of the Mahler gap for cyclic shifts of integral blocks

## Finding

I find the proof of (1) and the stated shear, two-edge and paired-sign consequences mathematically sufficient for the complete polynomials and the indicated uniformity.
The constant may depend on the channel count and the entire finite collection.
The proof gives no bound for an individual factor carrying only part of the positive measure, or for families with varying local data.
This is an intermediate proof review and makes no Task decision.

I performed this review for Sheng Yin at 2026-12-27T06:48 UTC as an isolated agent with no role in developing the proof.
I reviewed the entire working copy of [C889 v3](../../claims/Yin_C_G0889_v3.md#statement) with SHA-256 `F2359C205D55326CDC8483694D6AA5532E48804A554194FE20971E842570B5DF`.
I formed my initial findings from the candidate and the mathematical bodies of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and source inspection evidence.
I checked the supplied formulas independently and used the earlier records to verify the scope of the inputs.
The comparison with the paired continuant question in D24 covers the statement reproduced in C889 v3 and the fixed sign data in v2.
I excluded drafts as instructed, so the exact wording and any additional requirements in D24 remain unchecked.

### Cutting the cycle and accounting for all roots

For \(b\ge2\), multiplication by \(S\) moves an output of a block only within the block or to the first site of its successor.
For each determinant term, the columns of block \(j\) occupy \(rL_{i_j}-c_j\) rows there and the preceding block fills the remaining \(c_{j-1}\).
The permutation condition forces all the \(c_j\) to coincide, including for two blocks and for adjacent singletons.
A positive common count requires at least \(b\) factors of \(z\), since every crossing uses an entry of \(-zSB\).
The terms with zero crossings are exactly those of the cut product with \(O_i=T_iB_i\).
For \(b=1\) only the constant terms need agree.
Thus \(F-Q\) is divisible by \(z^b\) and both degrees are bounded by \(d=r\sum_j L_{i_j}\le rLb\).

The identity \(F=z^dP_A(1/z)\) uses the full dimension even when the degree of \(F\) drops.
For a nonzero eigenvalue the contribution to \(m(F)\) is \(\log|\alpha|+\log^+(1/|\alpha|)=\log^+|\alpha|\).
A zero eigenvalue supplies \(t\) in \(P_A\) and the unit factor in \(F\).
This also covers \(F=1\) and the corresponding calculation for every cut block.
All multiplicities are algebraic.

### Cancellation, height and support

In the comparison lemma both inputs are primitive integral polynomials because their constant terms are one.
Clearing a rational gcd and using primitivity gives integral cofactors and permits the normalization \(G(0)=1\).
The inverse of \(G\) modulo \(z^N\) preserves the full agreement of \(X,Y\), with the original upper degree bound \(D\) and \(N\ge\lambda D\).
Nonnegativity and \(m(V)=0\) force \(m(G)=m(Y)=0\), hence \(m(X)=m(U)>0\).
Coprimality over the rationals excludes a common complex root by a Bézout identity.
It is at this stage that the resultant has absolute value at least one, including value one for \(Y=1\).

For \(m(U)\le1\) the quotient \(X/Y\) agrees with \(1\) to order \(N\).
In C917 v94 (1) the approximant \(1/1\) has zero height and degree, the two power parameters are one, and \(j=4D\) gives \(4(j-1)/N\le16/\lambda\) and \((\deg X+\deg Y)/N\le2/\lambda\).
The upper bound for \(\log\rho_j(X^\#/Y^\#)\) therefore depends only on \(\lambda\).
In v87 (2) one entry of weight one on each side gives coefficient at least \(3/4\) on the mean log Euclidean norm after division by \(j\).
That mean dominates \(h(X,Y)\ge m(X)\), the energy is nonnegative, the denominator loss is \(m(Y)=0\), and the resultant term is \(\log|\operatorname{Res}(X,Y)|/(8D)\).
Doubling and weakening the height coefficient gives C345 v953 (3) and hence \(h(X,Y)\le C_\lambda\).

For C345 v953 (4) the boundary maximum is positive everywhere by coprimality.
Its logarithm has a Poisson extension majorizing each log modulus, with the boundary-root case justified by the radial limit of the logarithm series in \(L^2\).
With \(O\) as in that proof, the polynomial truncations of \(O(0)X/O\) have constant term one and give the corresponding truncations of \(O(0)Y/O\) upon multiplication by the integral series \(Y/X\).
Parseval bounds the combined squared coefficient norm by \(2e^{2C_\lambda}\) at every length.
C934 v12 (2) thus applies with no coefficient variables, \(H=C_\lambda+\frac12\log 2\) and reduced denominator \(X\).
The same multiplier works for both members, and removal of a signed Laurent monomial preserves the lengths and the measure.
The resulting \(CX\) is nonzero and integral, so its support size is bounded by its coefficient one-norm and \(m(CX)=m(U)\).

I accept the univariate consequence of Dobrowolski and Smyth, arXiv:1606.04376v2, p. 2, equation (3) and Theorem 2, at the statement and applicability depth documented in DS17 U001.
It bounds positive total logarithmic measure uniformly for at most a fixed number of terms with arbitrary exponents and coefficients.
Here \(CX\) has nonzero constant term and positive degree, so no single-monomial height estimate is involved.
Taking the minimum with one covers \(m(U)>1\).
When none of the chosen cut blocks has an expanding eigenvalue, \(m(Q)=0\), and \(N=b,\ D=d,\ \lambda=1/(rL)\) satisfy every hypothesis even when \(Q=1\).

### Separation of the expanding eigenvalues

The formal logarithm on series with constant term one preserves agreement modulo \(z^b\), giving exactly the powers \(1\le k<b\).
When expansion occurs, the list of distinct nonzero cut eigenvalues has fixed size \(s\ge1\).
For \(b>s\) the last \(s\) indices are \(b-s,\ldots,b-1\), all positive.
Evaluation on \(s\) distinct points is injective on polynomials of degree less than \(s\), so the transpose of the evaluation matrix is invertible.
The absolute row sums of its inverse bound each \(u_j\beta_j^{b-s}\) in modulus by \(K\max_k|p_k|\) on this interval, including in the presence of zero multiplicities for unused types.
For an expanding eigenvalue present in the word, the modulus is at least \(\rho^{b-s}\).
Monicity gives \(\log^+|\alpha_\ell|\le m(P_A)\), whence \(\max_k|p_k|\le rLb\,e^{(b-1)m(P_A)}\).
This proves (4), whose right side tends to \(\log\rho>0\) uniformly over the words in this case.
The finitely many words below the resulting threshold include all \(b\le s\).
Only their positive measures enter the minimum, and an empty such set requires no additional bound.
If there is no expanding type, the comparison already covers the entire collection.

### Shears and the complete two-edge determinant

The order of the factors agrees with L462 v5, whose sampling law additionally requires balanced signs.
A cyclic reorder after an inactive edge and grouping the two channels at each site preserve the characteristic polynomial.
A run of \(h\) active edges uses \(h+1\) sites, isolated sites give identities, and both shears preserve every resulting interval.
Their product therefore uses a fixed finite collection for bounded \(h\), with the \(DE\) term included.
Fully active cycles in this range have \(g\le H\), hence finitely many sign choices in total.
Any bounded subsequence of longest runs would contradict convergence of strictly positive measures to zero.

For two-edge clusters I multiplied the three-site \(D,E\) in v2 and checked the four scalar internal equations against \(z u_{j+1}=(Bu)_j\).
I also expanded the pivot and column-replacement determinants as polynomials in \(z\) for each of the sixteen sign assignments.
Using the two basis inputs for \(u_1\) gives the internal numerators in (13) and both columns of \(\Delta B_{31}+L\operatorname{adj}(K)C=z^2N(z+z^{-1})\) in the notation of v2.
I obtained \(\Delta=z^2(z^2+\kappa)\) and the determinant of this numerator is \(\Delta(1+\kappa z^2)\), since \(\alpha\beta-\rho(1+\kappa)=\kappa\).
The counts for \(\kappa=4,2,0,-2\) are respectively \(2,2,6,6\).

Disjoint supports allow independent pivots even with no neutral site between clusters.
Reordering pairs of rows or columns has positive sign.
With \(h=g-2n\) and \(\Pi=\prod_j\Delta_j\), elimination of \(h-1\) forward steps contributes \(z^{2(h-1)}\), which cancels the scale in the final two-dimensional determinant.
The remaining expression is \(\Pi\det(z^h I_2-F_n\cdots F_1/\Pi)\) with the local numerators \(F_j=z^2N_j\) of v2.
Its three terms have leading prefactor \(z^{2h+2n}=z^{2g-2n}\), trace prefactor \(-z^{h+2n}=-z^g\) and complementary product \(\prod_j(1+\kappa_jz^2)\).
The identity first holds at generic \(z\) and then holds polynomially at all pivot roots.
It covers \(h=1\) and gives \((z^g-1)^2\) for the empty list.
Reversal in degree \(2g\) interchanges the outer terms and fixes the trace term, so \(P_A=F\) here.

The trace in v2 (15) has Laurent exponents in \([-2n,2n]\), giving (5) with \(N=g-2n\ge g/3\).
When all \(\kappa_j=0\), the comparison with \(1\) uses \(\lambda=1/6\).
When some \(\kappa_j\ne0\), set \(q=\lfloor(N-1)/4\rfloor\).
For \(q\ge1\) the index \(4q\) is positive and strictly less than \(N\).
The log coefficients at \(4q\) are \(-\sum_\ell\alpha_\ell^{4q}/(4q)\) and \(-\sum_j\kappa_j^{2q}/(2q)\).
Thus the eigenvalue sum is real and at least \(2\cdot2^{2q}\), while its modulus is at most \(2g\,e^{4q m(P_A)}\).
This gives exactly \(\frac12\log2-\log g/(4q)\) as a lower bound.
Since \(4q\ge N-4\), the loss tends to zero as \(g\) tends to infinity, and the general gap covers the short cases with \(q=0\).

### Paired signs and scope

The type \((s,s,-s,s)\) gives \(\kappa=0,\ \rho=-1,\ \alpha=s,\ \beta=-s\) and sign sums \((2s,0)\).
Thus balance for these types is precisely equal counts, forcing even \(n\) for a nonempty balanced word.
The displayed trace polynomial has middle exponents from \(g-2n\) to at most \(g+2n<2g\), so its constant term is one and its degree is \(2g\) for every \(g\ge3n\) in the stated range.
The comparison with \(1\) gives the gap for arbitrary signs, including the balanced words with even \(n\ge2\).
For \(x=z-z^{-1}\), \(t^2-3=1+x^2\) and \(-(2+t)(2-t)=x^2\) give both off-diagonal entries \(sx\) after the common conjugation.
The resulting matrices are \(H_s^2\), each of determinant one.
Trace invariance in the given order and the two-dimensional characteristic identity give the displayed determinant, with equality of Laurent polynomials retaining \(z=\pm1\).

### Source evidence and limits

I checked the selected decisions of C345 v953 and C889 v2 and the relevant portions of R2112 v1 and R1115 v2 against these uses.
The earlier internally balanced bound and the example where trace positivity fails supply context only.
For the scalar multiplier, the short presentation in C934 v7 applies on the point torus.
In C934 v12 a primitive common factor of positive measure in one variable has a nonzero nontorsion root.
The powers of that root give a common zero of the residual coprime Laurent pair on a component of codimension at least two.
BMZ07, Theorem 4.1, gives a bounded nonzero character annihilating the exponent vector, since the base has infinite order.
The initial pairs form a finite list, and each primitive relation lowers rank with finitely many choices per pair.
After termination the common multiplier with its scalar content removed has measure zero, giving the required product up to a signed monomial by Boy81, §5.
I used the recorded source evidence for the integral conventions, the cyclotomic factors and the external statements employed in that descent.
I found no missing mathematical premise at these interfaces.
I did not re-audit the original external proofs or the foundations of DS17 Theorem 2.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C889 v3, statement](../../claims/Yin_C_G0889_v3.md#statement) | I checked uniformity in the word, singular blocks, total natural logarithms and the degree used in reversal. |
| [Finding](#finding) | [Cutting the shift](../../claims/Yin_C_G0889_v3.md#cut) | I checked row conservation, the one-block case, the cut order and the dimension bound in (2). |
| [Finding](#finding) | [Comparison at zero measure](../../claims/Yin_C_G0889_v3.md#contact) | I checked gcd cancellation, both height estimates, the term bound and application to the cut product. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0889_v3.md#powers) | I checked (3), the fixed inverse matrix bound, (4) and the minimum over the short words. |
| [Finding](#finding) | [Rotating shears](../../claims/Yin_C_G0889_v3.md#shears) | I checked the interval decomposition, singletons, full cycles and the conclusion for a shrinking sequence. |
| [Finding](#finding) | [Two-edge estimate](../../claims/Yin_C_G0889_v3.md#two-edge) | I checked the full polynomial, reciprocity, (5), the admissible powers and the lower limit. |
| [Finding](#finding) | [Paired-sign word](../../claims/Yin_C_G0889_v3.md#paired) | I checked the stated balanced subfamily, the stronger sign range, the common conjugation and the determinant identity. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0889_v3.md#origin) | I checked the limits of the whole-polynomial conclusion and the distinction from the earlier balanced case. |
| [Finding](#finding) | [C345 v953, conventions](../../claims/Yin_C_G0345_v953.md#statement) | I matched the definitions of joint height, probability arclength and total logarithmic measure. |
| [Finding](#finding) | [C345 v953, (3)](../../claims/Yin_C_G0345_v953.md#contact) | I checked the coprime comparison after cancellation and the sign and divisor of the resultant contribution. |
| [Finding](#finding) | [C345 v953, (4)](../../claims/Yin_C_G0345_v953.md#short) | I checked the common multiplier for the pair with normalized denominator and a bound depending only on height. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked the applicability of Theorem 2 to the nonzero univariate integer product with uniformly bounded support. |
| [Finding](#finding) | [L462 v5, (1)](../../ledger/Yin_L_G0462_v5.md#rotating-symplectic-law) | I matched the difference and sum vectors, shear order and additional balance conditions of the sampled law. |
| [Finding](#finding) | [C889 v2, statement](../../claims/Yin_C_G0889_v2.md#statement) | I checked the three-site separation, cyclic order, sign convention, local matrices and complete reversal. |
| [Finding](#finding) | [C889 v2, (1)–(3)](../../claims/Yin_C_G0889_v2.md#cluster-data) | I checked the cross term and the orientation of the three local equations. |
| [Finding](#finding) | [C889 v2, (4)–(13)](../../claims/Yin_C_G0889_v2.md#complete-local-transfer) | I checked the pivot, the four numerator entries, the complementary determinant and the powers of the spectral variable. |
| [Finding](#finding) | [C889 v2, sign table](../../claims/Yin_C_G0889_v2.md#sixteen-signs) | I checked all sixteen local choices and the least nonzero absolute value of the parameter. |
| [Finding](#finding) | [C889 v2, (14)–(15)](../../claims/Yin_C_G0889_v2.md#cluster-composition) | I checked the scalar factors, neutral steps, empty list, product order and extension through the pivot zeros. |
| [Finding](#finding) | [C889 v2, paired types](../../claims/Yin_C_G0889_v2.md#remaining-type-control) | I matched the two matrices and their contributions to the two global sign sums. |
| [Finding](#finding) | [C889 v2, (19)](../../claims/Yin_C_G0889_v2.md#cluster-word-gap) | I checked the restriction to internally balanced types for the historical comparison. |
| [Finding](#finding) | [C889 v2, scope](../../claims/Yin_C_G0889_v2.md#return-boundary) | I checked which mixtures lie outside the earlier trace argument. |
| [Finding](#finding) | [C889 v1, (8)](../../claims/Yin_C_G0889_v1.md#local-transfer) | I checked the determinant of the contracted two-coordinate cycle with rational weights. |
| [Finding](#finding) | [C917 v94, (1)](../../claims/Yin_C_G0917_v94.md#statement) | I checked the two independent lengths, constant approximant and reflected power parameters. |
| [Finding](#finding) | [C917 v87, reflection](../../claims/Yin_C_G0917_v87.md#statement) | I checked the normalization at zero and the boundary moduli. |
| [Finding](#finding) | [C917 v87, weighted lists](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked the degree parameter, constant denominators and actual resultant. |
| [Finding](#finding) | [C917 v87, (2)](../../claims/Yin_C_G0917_v87.md#energy) | I checked the lower bound with nonnegative energy and the upper bound by the finite minimum. |
| [Finding](#finding) | [C147 v199, analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the two disk majorizations and the coefficient bound by Parseval. |
| [Finding](#finding) | [C934 v12, (2)](../../claims/Yin_C_G0934_v12.md#statement) | I checked the point torus, every truncation and the common multiplier with a uniform length bound. |
| [Finding](#finding) | [C934 v7, (1)–(2)](../../claims/Yin_C_G0934_v7.md#statement) | I checked the half logarithm and the dependence of the bounded presentation on the uniform minimum bound. |
| [Finding](#finding) | [C934 v12, bounded relation](../../claims/Yin_C_G0934_v12.md#relation) | I checked the character bound on the common zero set when the target lattice has rank one. |
| [Finding](#finding) | [C934 v12, termination](../../claims/Yin_C_G0934_v12.md#termination) | I checked rank decrease, the common integral factor and removal of scalar content. |
| [Finding](#finding) | [C345 v236, BMZ07](../../claims/Yin_C_G0345_v236.md#source) | I checked the codimension and infinite-order conditions in the untwisted use of Theorem 4.1. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the normalized integral, root formula and invariance under Laurent monomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention and logarithmic integrability at circle zeros. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the definition, integrality and torsion roots of the monic cyclotomic factors. |
| [Finding](#finding) | [R2112 v1](Yin_R_G2112_v1.md#finding) | I compared the prior checks of (3) and (4) with the two estimates used here. |
| [Finding](#finding) | [R1115 v2](Yin_R_G1115_v2.md#adjacent-cluster-transfer-review) | I compared the prior local and cyclic determinant checks with the transfer used here. |
| [Finding](#finding) | [R1948 v1](Yin_R_G1948_v1.md#finding) | I checked the recorded source scope for BMZ07 and the measure-one characterization in Boy81, §5, p. 459. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | I checked the recorded source scope of the character bound for each geometric component. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the degree range and quantifiers with the individual question. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the normalization, zero roots, multiplicity and unrestricted domain of the joint question. |
