---
author: Yin
---

# Independent review of the mean square test with arbitrary torsion factors

## Finding

I found no mathematical gap in the [equivalence](../../claims/Yin_C_G0345_v982.md#statement) or its conditional consequence for shrinking strict records.
The rational construction preserves each prescribed triple \((P,q,h)\) and can replace the auxiliary divisor \(D\).
The constants are uniform over the family, including unbounded \(q\).

I reviewed the entire working file `Yin_C_G0345_v982.md` for Sheng Yin at `2026-12-27T07:10` UTC.
Its SHA-256 was `94B61367F4076C487F1E13916A094B5D317D8AB3AA2CBFF3B818060062EBA65D`.
I worked in a separate Codex context outside proof development and repair.
The assignment identified v981 as selected.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, before consulting decisions, source inspection findings or earlier reviews.
I received no proof development dialogue or author defense.
This review covers the intermediate argument and its input interfaces and gives no Task verdict.

### From all embeddings to one polynomial

Put \(F=P(z^q)^h\) and \(S^\sharp=z^mS(z+z^{-1})\), where \(m=\deg S\).
Monicity gives \(S^\sharp(0)=1\), so \(S^\sharp=FD\) forces \(D(0)=1\) and \(2m=qh\deg P+\deg D\).
In fact \(D\) is reciprocal by cancellation and has even degree.
Removal uses only the normalization of \(D\) and its torsion zeros.

In v981 the quotient used for \(U_\sigma\) is the polynomial part \(J^\sigma\) of the fraction.
The trace nodes are integral, so monic division gives integral quotient coefficients.
In a cyclotomic extension containing the lifts of the roots of \(A\), the residue parameters \(-S(y)/A'(y)\) transform with the nodes, including zero residues at common roots.
Every embedding of \(K\) has equally many extensions, and replacing a lift by its inverse preserves the symmetric powers.
Thus the moments, quotient and residue estimates use precisely the given average, even if the nodes lie outside \(K\).

I checked the uniformity needed for v981 (6).
The ordered frequency inequality and the nonzero integral norms of the coefficients bound the quotient support by the harmonic sum in v981 (5).
The coefficient integral gives \(|\sigma q_j|\le U_\sigma\), so each quotient coefficient has conjugate mean square at most \(C\).
The expansion of \(J-S/A\) gives integral power moments, including the total residue parameter \(b\).
The symmetric periodic sum has Fourier norm at most \(B_\sigma\) at each embedding, also when the characters coincide at a trace endpoint.
The bound \(|\sigma b|\le B_\sigma/2\) and the mean square representation therefore apply with constants depending only on \(C\).
In that representation the density of the matched sums has second moment bounded by the product of \(1+4k_0^4/p^2\) over the large primes for a fixed induction cap \(k_0\).
Cauchy–Schwarz against the product law uses only second moments in one chosen congruence class, and multiplication by the complement of an integer-valued indicator in the descent costs at most one plus its Fourier norm at every embedding.

The exponent denoted by \(h\) in v981 is the shift \(m-\deg A\), which can have either sign for a positive prescribed power in v982.
Clearing the positive progressions gives \(WA^\sharp=(1-z^2)VFD\), with at most \(k(C)\) monomials weighted by signed roots of unity in \(W\) before collection.
Both \(A^\sharp\) and the right side have constant term one, so their orders at zero force \(W\) to be a polynomial with \(W(0)=1\) even for a negative shift or a zero quotient.
This construction precedes the small-measure argument of v981.

### Multiplicities and logarithms

Every factor of \(A^\sharp\) from a node is \((z-\xi)(z-\xi^{-1})\), with both copies present at \(\xi=\pm1\).
Every zero of \(V,D,1-z^2\) is torsion.
Since a torsion point has torsion \(q\)-th power, \(F\) has no torsion zero.
At every nonzero nontorsion point \(w\), even on the circle, the identity gives \(\operatorname{ord}_w W=\operatorname{ord}_w F\).
At torsion points the remaining orders are nonnegative because \(W\) is a polynomial.
Consequently \(W=FT\) with \(T(0)=1\) and \(T\) the entire torsion divisor of \(W\), allowing all cancellations and repetitions.

After collection let \(s\le k\) be the support size of \(W\).
The nonconstant \(P(z^q)\) has a zero, necessarily nonzero, of multiplicity at least \(h\) in \(W\).
Order at least \(s\) there would annihilate the first \(s\) Euler evaluations starting at order zero, contradicting invertibility of the Vandermonde matrix on the distinct exponents.
Hence \(h\le s-1\), also for repeated roots of \(P\).

The divisor lemma of C147 v126 applies to complex coefficients.
The coefficient of each nonpivot power in its bordered minor is the nonzero pivot determinant up to sign.
The signed minimal relations for these minors give bounded unions of translated root groups, and intersections for successive Euler derivatives count every multiplicity layer.
Inclusion–exclusion therefore gives at most \(J_s\le J_k\) signed binomials after normalization.
Each contributes at most \(L(1-z)\) to the triangle bound by rotation and the positive power map.
The logarithms are integrable even at circle zeros, and the signed identities hold almost everywhere.
The circle formula gives \(m(W)\ge\log|W(0)|=0\), and the uncollected sum gives \(|W|\le k\).
It follows that
\[
 hL(P)=L(F)\le L(W)+L(T)
 \le 2\log k+J_kL(1-z).
\]
Here \(L(W)=2\int\log^+|W|\,d\nu-m(W)\), and \(z\mapsto z^q\) preserves Haar probability for every \(q\ge1\).
Together with \(h\ge1\) this proves condition 2.
The example \((1-z)^{2n}\) has \(m=0\) and \(L=2nL(1-z)\) with \(L(1-z)>0\), confirming the distinction needed in this step.

### The reverse construction

The integral pair \(F,1\) is coprime, \(F(0)=1\), and its joint height is \(h\int\log^+|P|\,d\nu\le hL(P)\).
The separate common multiplier assertion v953 (4) allows the second entry to be constant.
In its proof the series \(1/F\) is integral and reduced with normalized denominator \(F\).
The two truncations obtained from the outer function have combined squared norm at most \(2\exp(2hL(P))\) for every truncation order.
Thus C934 v12 (2) on the point torus supplies a single multiplier for both entries.
Removing the common signed Laurent monomial preserves both lengths and leaves the monic cyclotomic product \(C_0\).

For \(a=\deg C_0\) and \(c=C_0(0)=\pm1\), the reversal has constant term one and leading coefficient \(c\).
Thus \(D=C_0C_0^*/c\) is integral, monic and reciprocal of degree \(2a\), with constant term one and only torsion zeros.
This includes the empty product and the sign \(c=-1\).
Reversal preserves length, so convolution of \(C_0^*/c\) with \(C_0\) and with \(FC_0\) bounds both lengths by \(M^2\), where \(M\) bounds \(\ell(C_0)\) and \(\ell(FC_0)\) uniformly.
For \(2m=\deg(FD)\), the symmetric Laurent polynomial \(z^{-m}FD\) has top coefficient one.
The recurrence starting with \(2,X\) expresses each sum \(z^j+z^{-j}\) for \(j\ge1\) as a monic polynomial of degree \(j\) in \(X=z+z^{-1}\), and the constant coefficient enters separately.
This yields the required integral monic \(S\).
With \(K=\mathbb Q\) and \(A=1\) we get \(B=0\) and \(U=\int|FD|\,d\nu\le M^2\), so \(M^4\) suffices in (1).
This proves condition 3 and verifies the return to condition 1.

### Strict records and source scope

For shrinking strict degree records a zero root could be removed without changing the measure, contrary to strict decrease.
Below \(\log 2\) the root formula bounds the absolute values of both nonzero extreme coefficients by a number less than two.
A proper factorization would give a lower-degree integer factor of positive measure at most the record value by additivity and nonnegativity.
The resulting irreducible polynomial has no torsion zero, since an irreducible monic polynomial with such a zero is cyclotomic and has measure zero.
Once \(\exp m(P)\) falls below the real root of \(x^3-x-1\), Smyth's theorem implies that the monic polynomial is reciprocal with constant term one, and inversion has no fixed roots, giving even degree.
For \(q=h=1\) a uniform bound along any infinite subsequence would give products \(PD\) as in condition 3.
They are nonzero integer polynomials with support bounded by their coefficient length, and \(m(PD)=m(P)>0\) tends to zero since \(D\) is monic with torsion roots.
This contradicts DS17, Theorem 2, at a single fixed support bound.
Simultaneous bounds on the actual records and strict interlacing remain outside this conclusion.

I found the source evidence sufficient for the uses below.
I used the cited source units at their recorded statement and applicability scopes without reauditing the original source proofs.
I checked the selected decisions and applicable independent findings for the clearing identity, divisor lemma, common multiplier and record hypotheses.
The mathematical bodies before the assessment histories in v981, v953 and C934 v12 match the respective hashes recorded in R2275, R2112 and R1948.
I relied on the established inputs at these interfaces without repeating all earlier proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v982 question](../../claims/Yin_C_G0345_v982.md#origin) | I checked the scope of the comparison with the earlier torsion removal argument. |
| [Finding](#finding) | [C345 v982 statement](../../claims/Yin_C_G0345_v982.md#statement) | I checked the family quantifiers, allowed fields, powers, substitutions, divisors and uniform bounds in all three conditions. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_G0345_v982.md#removal) | I checked the identity, full divisor, multiplicity bound and absolute logarithmic estimate (3). |
| [Finding](#finding) | [Rational return](../../claims/Yin_C_G0345_v982.md#return) | I checked the common multiplier, reversal, trace polynomial and mean square bound for the same triple. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v982.md#boundary) | I checked the torsion example and the contradiction on a shrinking subsequence with unit powers. |
| [Finding](#finding) | [C345 v981 data](../../claims/Yin_C_G0345_v981.md#statement) | I checked (1), the polynomial quotient, simple trace nodes, zero residues and averaging over all embeddings. |
| [Finding](#finding) | [Mean square representation](../../claims/Yin_C_G0345_v981.md#mean) | I checked the common field, length cap and conditional second moment. |
| [Finding](#finding) | [Matched sums](../../claims/Yin_C_G0345_v981.md#matching) | I checked the uniform density estimate, coefficient recovery and decrease of the induction cap. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0345_v981.md#quotient) | I checked the ordered frequencies and the bounds on the number and lengths of integral coefficients. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0345_v981.md#moments) | I checked integrality, lifting, conjugation and the Fourier bound including endpoint nodes. |
| [Finding](#finding) | [Clearing identity](../../claims/Yin_C_G0345_v981.md#clear) | I used (6) with trace lift \(FD\) and checked the constant term and count before collecting powers. |
| [Finding](#finding) | [C934 v12 removal](../../claims/Yin_C_G0934_v12.md#necessity) | I compared the full divisor step with the earlier integral case and checked the new normalization. |
| [Finding](#finding) | [C147 v126 bounds](../../claims/Yin_C_G0147_v126.md#coefficient) | I checked the nondecreasing choice of the binomial counts. |
| [Finding](#finding) | [Complex torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the single-polynomial lemma for arbitrary complex coefficients and all multiplicity layers. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked that signed blocks with repeated roots satisfy the rational relation bound used for the minors. |
| [Finding](#finding) | [C345 v953 height](../../claims/Yin_C_G0345_v953.md#statement) | I checked the definition of joint height with Haar probability and natural logarithms. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0345_v953.md#short) | I checked (4) for a coprime integral pair with constant second entry and the same multiplier for both lengths. |
| [Finding](#finding) | [C934 v12 minima](../../claims/Yin_C_G0934_v12.md#statement) | I checked the point torus and the simultaneous conclusion (2) for the reduced series. |
| [Finding](#finding) | [C345 v953 records](../../claims/Yin_C_G0345_v953.md#rotations) | I checked the hypotheses on the shrinking records at the start of this application. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), irreducibility, positive measure and reciprocity on a tail. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the complex root formula and integrability with circle zeros in Section 1 of arXiv v1. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 on page 2 of arXiv v2 for bounded univariate integer support with unrestricted degrees and multiplicities. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible records. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked Theorem 1.1(i) and the period normalization on pages 3–4 of arXiv v2 for complex coefficients. |
| [Finding](#finding) | [Lox72 U001](../literature/Lox72/Yin_U001.md#mean-square) | I checked the conjugate mean square inequality on printed page 82 for the length bounds. |
| [Finding](#finding) | [R2275](Yin_R_G2275_v1.md#finding) | I checked the independent coverage of v981 through the cleared identity. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | I checked the independent coverage of the complex divisor lemma and the small supports. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | I checked the independent coverage of v953 (4) and the strict record assumptions. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | I checked the independent coverage of the simultaneous completion and the earlier full divisor argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of the strict minimum and reciprocity argument. |
