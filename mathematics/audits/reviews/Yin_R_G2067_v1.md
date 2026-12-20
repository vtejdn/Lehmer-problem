---
author: Yin
---

# Independent review of the first dyadic entry in C147 v247

## Finding

At 2026-12-20T19:32 UTC I found the full [proposition](../../claims/Yin_C_G0147_v247.md#statement) and its proof supported, including the two changes of cofactor condition and the exclusion of a second same-degree preimage.
I found no mathematical gap or unresolved source dependency at this scope.
I checked the entire 303-line working file before any later decision, with SHA-256 `4074ED8498B1A361C702004CDD53DF84857F2968CED34BE6AB4616696B3E7503`.

I reviewed for Sheng Yin as a separate Codex agent with no role in the development or repair of the proof.
I read the Task requirements, the candidate and the relevant mathematical passages of its predecessors without proposer dialogue, defenses or prior review conclusions.
After forming my findings I checked the cited sources and the applicable decisions, findings, relationships and bindings.
The prefixes of v229, v230, v242 and v245 through lines 354, 384, 474 and 497 respectively match the digests in R2046, R2047, R2061 and R2065.
Those reviews cover their original inputs only.

### The two measures

The numerator defining \(P\) has opposite coefficients at complementary indices of sum \(d+1\), so division by \(1-X\) gives a monic reciprocal polynomial in \(\mathbb Z[X]\) of degree \(d\).
At one the two derivative contributions \(8n\) cancel, leaving numerator derivative \(-2\), and at minus one the even exponent gives numerator \(4\).
Reduction modulo two gives \(P(X)\equiv1+X^d\) since the numerator reduces to \((1-X)(1+X^d)\).
For every \(s\ge0\), \(P((1+X)^{2^s})\) is monic, reduces to \(X^{d2^s}\) and has constant coefficient \(2\).
Eisenstein and translation therefore apply to all \(P(X^{2^s})\).

For (4) the nonzero relations are the nonzero multiples of \((-n,1)\), so their minimum sup norm tends to infinity along the required subsequence.
The two-variable polynomial and every specialization along \((1,n)\) have constant term one.
Theorem 14 on page 12 of Deninger's preprint gives convergence of the multiplicative measures even in the presence of torus zeros.
The limit is positive, allowing the logarithm, and \(m(1-X)=0\).
For unit \(Y\), \(A^*(Y)=Y^8\overline{A(Y)}\), and the disks below exclude zeros of \(A\) there.
The linear polynomial in \(X\) has nonzero constant term and its boundary zero contributes zero to the centered Jensen formula.
Subtracting the logarithm from \(\log16\) gives a nonnegative integrand with finite iterated integral by the one-variable formula for \(A\).
This justifies integration in that order and gives the total \(m(A)\).

I recomputed the Taylor coefficients of \(A(z+u)\) by Horner expansion in rational real and imaginary parts for all five listed centers.
In row order, the floors of \(10^6 L_z\) were \(156815936,31103723,21586278,2612547,1342656\).
The ceilings of \(10^6 E_z\) were \(1048330,216466,225183,33638,14423\), and \(10^6 b_0<26\) throughout.
These agree with the table and the integer scaling there, including the factor \(1000^{8-j}\) for the derivative bound.
Conjugation preserves all three tests.
The image of zero has modulus below \(\rho/2\) and the difference quotient has modulus at most \(E_z/L_z<1/2\), so iteration remains in the closed disk and converges to a fixed point.
The least squared center distance multiplied by \(10^{12}\) is \(79393458514>2000^2\).
The eight disjoint disks therefore exhaust the degree.
Comparing squared center moduli with \((1\pm\rho)^2\) puts the four roots from the last two rows inside and the four from the first three rows outside the unit circle.
The first modulus exceeds \(2\), and the product of the four upper bounds is \(15615231/6250000<5/2\).
As the leading coefficient has modulus one, \(\log2<m(A)<\log(5/2)\), strictly inside the required interval.

### All positive powers and both signs of a preimage

In a common embedding of the splitting field into \(\overline{\mathbb Q}_2\), reduction and the two terms of minimum valuation in the translated equation give \(v_2(\alpha-1)=1/d\).
The roots are units, so a ratio of distinct roots with equal positive powers is torsion of depth at least \(1/d\).
Raising the ratio to the largest power of two dividing its order leaves an odd-order element reducing to one.
If its order were \(q>1\), the vanishing sum of \(q\) successive powers would reduce to one.
For order \(2^r>1\) the translated cyclotomic equation gives depth \(2^{1-r}\), including \(r=1\).
Thus \(r\le v+4\) for \(n=2^v\), independently of the original exponent.

At each level before a first dyadic collision, the Galois group acts transitively on the \(d\) distinct images, so \(U_s\) is irreducible.
At the last such level two opposite roots would force this monic even-degree polynomial to equal its reflection under \(X\mapsto-X\).
The squaring identity has positive sign since \(d\) is even and yields (5) up to level \(v\).
At each earlier level evenness would equate the two powers of \(A\) and \(A^*\), which are nonproportional already by their constant and quadratic coefficients.
At level \(v\) the constant signs disappear for even \(n\), and each fixed initial coefficient is a finite binomial expression polynomial in \(n\).
The product recurrence preserves this property for a fixed number of further steps.
I expanded (5) at \(n=2\) and took the even coefficients of \(U_s(X)U_s(-X)\) at each step, recovering the given initial list and the odd coefficients \(-4,-16,64,-1904\) at indices \(1,3,1,1\).
The four nonzero polynomials have only finitely many exceptional \(n\) in total, excluding evenness through level \(v+3\) for all sufficiently large \(n\).
This rules out all collisions with one threshold for every positive exponent.

Consequently \(U_1=F\) is the degree-\(d\) minimal polynomial of the square, with integral coefficients by (1), reciprocal roots and constant term one.
Squaring the full list doubles the total logarithmic measure, and \(F(1)=P(1)P(-1)=4\).
The strict inequalities in (2) put \(P\) below the window and \(F\) in it.
The two preimages of each squared root are \(\alpha\) and \(-\alpha\).
Besides \(P(X^2)\), the polynomial \(P(-X^2)\) is irreducible of degree \(2d\) by the same shifted reduction and constant \(P(-1)=2\).
Every second preimage therefore has degree \(2d\).

### The short multiple and both lower bounds

The multiple \(G_0\) has degree charge \((d+1)/d<\log128\) and length at most \(2\cdot8^2=128\).
Its cofactor has resultant \(4\) with \(F\), which suffices for every odd prime.
For \(Q\ne\pm(X-1)\) the extra absolute resultant is \(|Q(1)|\ge1\).
Evaluation of \(G_0\) at the roots of \(Q\) retains the factor \(|\operatorname{lc}Q|^{d+1}\), giving the asserted numerator bound since \(m(Q)\ge0\) and \(d+1\le d\log128\).
The denominator is positive even for \(m(Q)=0\), and the exceptional linear associates give \(\log4\).
The bound in (3) is one-sided, with value \(-\infty\) for \(Q=\pm F\) under the stated convention.

I checked (6) by multiplication, with \(A+A^*=2Y^2(1+Y^4)\) and \(A-A^*=2(1-Y)^2(1-Y^6)\).
In particular \(U(1)=\ell(U)=48\) and \(m_0=d/16\).
At the first radius the cubed factor is asymptotic to \((16\log d)^{-3}\), the denominator to \(1/(d\log d)\), and the remaining square is bounded.
This gives the positive leading constant \(48/16^3\) in (7).
At the second radius the same numerator involving \(U\) is a fixed positive number and the denominator is asymptotic to \(1/d\).

Modulo two, \(F\) reduces to \((1+X)^d\), so multiplication by \(H\) in the quotient is triangular in powers of \(1+X\) with diagonal \(H(1)\).
For monic \(F\) the determinant is the resultant by evaluation at the distinct complex roots before reduction.
Thus the restriction is exactly oddness of \(H(1)\), even if reduction lowers the degree of \(H\).
For the weaker condition, integrality still gives \(|H(1)|\ge1\).
The factor inequality holds at every interior root after reflection and at every other root after extracting \(-w\), including zero roots in the former case and unit roots in the latter.
The product also holds for a constant cofactor.
The disk maximum bound applies to \(F^a\widetilde H\) with the same boundary modulus as \(F^aH\).
Since \(\deg H=ad(D-1)\), the loss in (8) at the first radius is \((D-1)/(2\log d)\), at most one for \(D\le2\log d\).
Larger \(D\) suffices alone, and at the second radius addition of \(D\) leaves the term \((D+1)/2\).
Both lower bounds are uniform over all pairs.

### Integral upper bounds and order of limits

For the sum, \(a=1\) and \(H=1\) suffice since each of the \(d+1\) coefficients of \(F\) is a partial sum bounded in modulus by \(128\).
For (9), \(T\ge m_0\) eventually and the two end blocks of \((1-X^{m_0})S_T\) have combined length \(2m_0/T\).
The remaining geometric sum has length \(m_0\) and \(\ell(R)=1\), giving exactly the upper estimate in (9).

In (10) the residual starts divisible by \(1-X\).
At step \(i\) the updated residual divided by \((1-X)^i\) takes value \(x_i-z_i-(x_i-z_i)R(1)^{a-i}=0\) at one.
The subtraction from the integral \(J\) preserves \(J(1)=1\) and its decomposition, while \(i+(a-i)M\le aM\).
The final division leaves at most \(aM-a+1\) coefficients to round, also when the intermediate loop is empty for \(a=1\).
After multiplication by \(F^a\), each kept correction is a scalar of modulus at most \(1/2\) times \(G_0^i(FR)^{a-i}\).
Including \((FR)^a\) and the final error gives a prefactor at most \(1+(a-1)/2+(aM-a+1)/2\), within (10).
The resulting \(H\) is integral of degree at most \(aM\) and has value one, ensuring the strongest restriction.

At fixed \(d\) the logarithm of the prefactor divided by \(a\) tends to zero.
The infimum is therefore bounded above by the larger of \(1+M/d\) and \(\log\max(\ell(G_0),\ell(FR))\).
As \(d\) grows, \(1+\tfrac12\log d\) eventually lies below \(\log d-2\log\log d\), and (9) gives the required upper bound on the other term with an absolute additive constant.
The nested admissible sets give both asymptotics for all three conditions without an exchange of limits.

### Source coverage and limits

I checked the cited source records and the relevant statements in the retained editions identified below.
I accept Lawton's specialization theorem at the statement scope of Den09, without re-auditing Lawton's original proof.
For nonmonic \(Q\) I checked the leading coefficient directly in the resultant product, since Lemma 2.2 of JT26 assumes a monic first polynomial.
The disk estimate also has a direct polynomial justification in v245.
The earlier price definitions, valuation convention and comparison example apply at the indicated scopes.
The proof of (10) is local and uses no general interpolation theorem.
I found the source support sufficient for these uses.
I did not audit the original publications in full, the preliminary search for \(A\) or any priority claim.

This is an independent review of one step under the individual and joint contracts.
The example has depth one and \(m(P)>1/2\), with no initial strict record established.
It gives neither a uniform gap for all nonzero integer polynomials nor arbitrarily small positive total logarithmic measures.
This finding makes no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original question and separate key-step and completion obligations only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Unchanged objective and the question about forced factors in short multiples. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure and both alternatives for comparison of scope only. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v247.md#origin) | Predecessor comparison and independence of the proof from the discovery search. |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_G0147_v247.md#statement) | All definitions, quantifiers, normalizations and conclusions in (1)–(3), including both changes of restriction. |
| [Finding](#finding) | [First member](../../claims/Yin_C_G0147_v247.md#proof) | Reciprocity, evaluations, Eisenstein tests, specialization in (4), integrability and logarithms. |
| [Finding](#finding) | [Root disks](../../claims/Yin_C_G0147_v247.md#roots) | Rational table, contraction, disjointness, exhaustiveness and strict measure bounds. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v247.md#powers) | Torsion orders, first collision, (5), polynomial coefficients, four terminal tests, minimality and (2). |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0147_v247.md#bounded) | All odd primes and individual resultants, including nonmonic inputs, associates and zero resultants. |
| [Finding](#finding) | [Lower estimates](../../claims/Yin_C_G0147_v247.md#lower) | Factorization, radii, determinant, reflection and both uniform bounds in (6)–(8). |
| [Finding](#finding) | [Upper estimates](../../claims/Yin_C_G0147_v247.md#upper) | Sum estimate, (9)–(10), integral rounding at exact value one, degree and ordered limits. |
| [Finding](#finding) | [Tower length](../../claims/Yin_C_G0147_v247.md#limits) | Both signs, degree of every second preimage and limitation to one same-degree squaring. |
| [Finding](#finding) | [C147 v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | Definitions of \(B_\lambda\) and \(J_\lambda\) at \(\lambda=1\) only. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | Distinction between one entry and the shrinking-record setting with unbounded level. |
| [Finding](#finding) | [C147 v230 depths](../../claims/Yin_C_G0147_v230.md#depths) | Normalization \(v_2(2)=1\) only, with the depths in v247 checked directly. |
| [Finding](#finding) | [C147 v242 sum](../../claims/Yin_C_G0147_v242.md#statement) | Same cofactor condition and sum for monic irreducible reciprocal \(F\) of positive measure. |
| [Finding](#finding) | [C147 v245 prices](../../claims/Yin_C_G0147_v245.md#statement) | Maximum of the same charges under the prime condition in (1). |
| [Finding](#finding) | [C147 v245 example](../../claims/Yin_C_G0147_v245.md#example) | Earlier family and its dyadic substitution assertion for the ancestry comparison. |
| [Finding](#finding) | [C147 v245 polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Determinant, multiplicativity, leading factor and reduction for the resultant conventions. |
| [Finding](#finding) | [C147 v245 separation proof](../../claims/Yin_C_G0147_v245.md#example-proof) | Only the earlier example's ancestry argument and the two methods compared below. |
| [Finding](#finding) | [C147 v245 substitutions](../../claims/Yin_C_G0147_v245.md#the-polynomial-and-its-powers) | Shifted Eisenstein argument for the earlier family with value two. |
| [Finding](#finding) | [C147 v245 radial estimate](../../claims/Yin_C_G0147_v245.md#radial) | Reflection, polynomial disk bound and conversion of degrees to charges, with both radii evaluated anew. |
| [Finding](#finding) | [C147 v245 filter](../../claims/Yin_C_G0147_v245.md#filter) | Squared average, length after cancellation and order of limits only. |
| [Finding](#finding) | [C147 v245 limits](../../claims/Yin_C_G0147_v245.md#limits) | Earlier exclusion of even a first same-degree ancestor. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total logarithm, leading coefficient and multiplicities, checked against page 1 and the centered formula. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#den09-u002) | Recorded edition and statement-level coverage of Lawton's theorem, with its original proof outside scope. |
| [Finding](#finding) | [Den09 specializations](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for Laurent polynomials with possible torus zeros and the sup-norm relation parameter. |
| [Finding](#finding) | [Deninger, page 12](../../literature/pdf/Den09.pdf#page=12) | Direct check of Theorem 14 in arXiv:0905.0604v1 for \((1,n)\) and convergence of \(M\). |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion only, checked against Conrad's Theorems 2.1 and 4.1 on pages 2–3. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with nonzero center and integrable boundary zeros, checked against PDF page 8. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | General product convention, distinguishing the monic estimate on page 5 of arXiv:2610.33631v1. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Proposition 1.20 and Theorem 1.21 on printed pages 14–15 for positivity, mass and reproduction on the disk. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of the v229 definitions and scope of the record comparison. |
| [Finding](#finding) | [R2047](Yin_R_G2047_v1.md#finding) | Independent coverage of v230 at the cited valuation convention only. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent coverage of the v242 price definitions and setting only. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of the indicated v245 determinant, example, radial argument, filter and ancestry limit. |
