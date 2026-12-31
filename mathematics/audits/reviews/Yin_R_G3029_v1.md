---
author: Yin
---

# Multiplicity bounds for signed determinants at separated scales

## Finding

At 2026-12-31T03:43 UTC I independently reviewed the full working text of [C1008 v2](../../claims/Yin_C_G1008_v2.md#statement) for Sheng Yin as a delegated Codex reviewer in a fresh context.
The SHA-256 of the entire file was `0DEE80BCFE36692F25A050A6A4A545CD2CF3DD98FA06501FEFCBDA8B99F68B42`.
I had no role in developing the proof.
The assignment identified the research context and earlier adoptions.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review coverage and source evidence.
I used no development dialogue or author defense.

I found no mathematical gap in (1)–(10), the two examples or the conditional deduction from (11).
The quantifier in (2) gives one direction in each eligible collection.
The block example rules out a uniform logarithmic upper bound on the largest local order.
The tail estimate (11), the unrestricted bound of order \(n\log n\) and the existence of a sequence with \(k/(n\log n)\to\infty\) remain open here.
This finding covers an intermediate argument and makes no Task determination.

### Measure and the two uses of C147

Subtracting the two minima adds a row term and a column term to each exponent, so the determinant changes by a Laurent monomial.
Since \(P\) has a nonzero root and is irreducible, its constant coefficient is nonzero.
Clearing denominators in a rational factorization and taking primitive parts leaves a primitive product by Gauss's lemma.
The denominator of its remaining scalar must divide every coefficient of that product, so it is one in lowest terms.
This gives rational irreducibility and preserves integral divisibility by each power of \(P\).
Separability and minimality at \(\alpha\) now identify both orders.

In the nonnegative presentation of C1008 v1, zero measure would force a unit leading coefficient and all roots in the closed disk, contradicting Kronecker's criterion after sign normalization.
The integral quotient by \(P^k\) has nonnegative total measure.
On the circle the product of row norms is \(n^{n/2}\), bounding the determinant even at a singular matrix.
Removing the power of \(z\) before the circle formula gives a nonzero center value and permits boundary zeros.
This proves (5) with the leading coefficient included.
All subsequent relation tests concern the original \(w\).

Distinct permutation matrices have squared distance at most \(2n\).
The specialized determinant is nonzero and has at least two terms because it vanishes at \(\alpha\ne0\).
Thus \(2\le\ell(D)\le n!\) after cancellation.
In C147 v308 take one row, dimension \(N=n^2\), target \(\mathbb Z\), diameter \(W=\sqrt{2n}\), logarithmic length bound \(H=\log(n!)\) and \(\epsilon=1/2\).
Its auxiliary bound is \(2C_0N^6W(1+H)U^4\), so multiplying by \(2\sqrt N\) gives exactly (1).
The chosen basis consists of kernel vectors within that radius and saturation makes \(\Gamma\) free.
Consequently \(A\) and every integral \(u\in V(w)\) descend to \(\Gamma\).
For \(A\), positivity of \(m(P)\) gives a parent \(Q\) satisfying \(\operatorname{ord}_Q F^\Lambda=k\) and \(\operatorname{ord}_P Q_{\bar A}=1\).
This order assertion applies without the additional small mass hypothesis for exact products.

The nonzero image \(Q_{\bar A}\) has a nonmonomial divisor \(P\), so two support points of \(Q\) have a difference detected by \(\bar A\).
Evaluate a finite real expression for \(w\) in the collection on a lift of that difference.
At least one member detects it, even if that member has further short relations.
Only \(A\) needs the order comparison.
Under the map adjoining \(y\), evaluation at one recovers the original polynomial.
At each \(y\)-power the distinct group monomials remain linearly independent over \(\mathbb Q\).
Thus the image of \(Q\) has at least two powers and, after a shift, positive degree and nonzero constant coefficient.
Each nonzero root of this image over the algebraic closure of the fraction field has multiplicity at least \(k\) in the image of \(F^\Lambda\).
For \(h\) surviving powers the Euler derivatives of orders zero through \(h-1\) would give an invertible Vandermonde system if this multiplicity reached \(h\).
This works for negative exponents since the root is nonzero and the field has characteristic zero.
Hence \(k\le h-1\le |S(u)|-1\le\Delta(u)\), the last step using integrality.

C147 v301 (2) applies independently with box radius one, dimension \(N\), the actual \(\log\ell(D)\) and the original nontorsion zero.
For \(Z=N\log(2N)\) and \(N\ge4\), one has \(Z/\log(2+Z)\le 3N/2\).
Cubing and using \(\log\ell(D)\le n\log n\) gives (3) with an absolute constant.
The shortening argument allows its zero to change.

### Digits and the two examples

For each tested \(c\), the integer \(c\cdot u_h\) has absolute value at most \(R_n\sqrt N B=nBR_n<T\).
The congruence at the lowest digit forces that integer to vanish even for signed digits.
Dividing by \(T\) repeats the argument through the last digit, including the case \(d=0\).
All digits therefore lie in \(V(w)\) and their real span contains \(w\).
The selected digit has width at most \(2nB\), giving (4) uniformly in \(d\) and a bounded ratio to \(n\log n\) when \(B=O(\log n)\).
For the powers of \(T\), coincident sums simply place ones at several distinct entries of the same indicator array, whose permutation sums lie in \([0,n]\).

Expanding the trace cubic gives \(z^{-3}p(z)\).
Its values at \(1,-1\) are \(-2,2\), and the signs at \(-3,-2,-1,0,2\) are respectively negative, positive, positive, negative and positive.
This gives an irreducible cubic and exactly the three stated real intervals.
The negative conjugate of \(x_0^2-4\) excludes a square, so the quadratic doubles the degree to six.
The reciprocal pair over \(x_0<-2\) and the four unit roots leave \(\alpha<-1\) uniquely largest in modulus.
For every \(m\ge1\) the monic gcd with \(X^m-\alpha^m\) remains \(X-\alpha\) after field extension, placing \(\alpha\) in \(\mathbb Q(\alpha^m)\).

The gaps of at least seven separate all five offsets in different blocks.
Reduction of the last power using the monic polynomial with roots \(z^{b_j}\) gives the coefficient \(+\sum_j z^{b_j}\) on the missing power \(s-1\).
The other powers duplicate earlier rows, giving (7) with the stated sign.
At \(\alpha\) every difference is nonzero and the last sum is one for \(r=1\) and negative otherwise, since all positive \(c_h\) are odd and \(\alpha^7<-1\).
At one the differences have derivatives \(b_j-b_i\ne0\) and the other factors have product \(5r\).
Thus the two orders are one and \(\binom{s}{2}\), respectively.

The Euclidean norm in (8) is at most the sum of the absolute coefficients before collecting coincident coordinates.
This bound is at most \(2s^2+8<R_s\) for \(s\ge5\).
Starting with \(u_{1,0}=0\), the recurrence gives \(u_{1,c_h}=c_hu_{1,1}\).
The offset and row relations then give \(u_{a,b}=ab u_{1,1}\).
The reverse inclusion holds by definition of the tested relations.
The Euler bound at one counts surviving terms, so even after cancellation there are at least \(1+\binom{s}{2}\) powers.
A nonzero scalar preserves the number of distinct permutation sums.

The simple determinant zero gives a nonzero cofactor and one-dimensional left and right kernels.
The chosen \(E\) couples them by \(y_i\alpha^{a_i b_j}x_j\ne0\).
Applying the left kernel vector successively from the last block forces each later kernel component to vanish and leaves the first free along \(x\).
The cyclic predecessor matching avoids both occupied block positions for \(L\ge3\).
Its product of independent signs occurs once with nonzero coefficient at \(\alpha\), and averaging against that product kills every other permutation.
This proves existence of a complement invertible there.
Disjoint supports give the prescribed signs after doubling.
The sum and difference subspaces yield \(2B,2C\), giving the factor \(2^{2Ls}\), order \(L\) and corank one in (9).
Relations of norm \(\sqrt2\) identify duplicate labels and \(R_{2Ls}\ge R_s\) retains (8).
At one the polynomial \(\det C\) contributes nonnegative order, giving the second lower bound \(L\binom{s}{2}\) for \(|S(u)|-1\).

### Local orders and the proposed estimate

Substitution of \(\alpha+t\) sends Laurent monomials to units and the nonzero determinant to a nonzero series.
A minimum-order pivot divides every entry and still divides all entries of the remaining block after clearing.
Invertibility preserves each ideal of minors in both directions, so successive least minor orders recover the diagonal orders by differences.
The determinant valuation is their sum, and the rank at \(t=0\) equals the number of zero orders because the operations remain invertible there.
Thus the second example has just one positive order \(L\), equal to \(n/10\) for \(s=5\).
Both examples satisfy (11) at the specified root with \(C=1\) since the count is one up to the sole positive order, which is at most \(n\), and zero thereafter.
If (11) holds generally, integrality makes the count zero above \(Cn\).
Summing over \(1\le q\le\lfloor Cn\rfloor\) gives \(k\le Cn(1+\log(Cn))\).
Any sequence with the proposed divergent multiplicity ratio would give positive measures tending to zero by (5).
The examples use a fixed factor of positive measure.

### Source scope

I found the source identifications sufficient for these uses.
I checked the selected input decisions and the scope of their recorded reviews at the interfaces below.
I used the established C147 results without repeating their full upstream proofs.
I accepted the recorded Gauss, Kronecker and circle formula evidence at the specified passages and checked the determinant norm estimate directly.
I did not re-audit the original proofs of those external inputs.
I checked Kra99 and Sta16b in the cited local editions.
Transposition preserves the Vandermonde sign, and the series ring is a principal ideal domain, so both cited Smith form statements apply.
The candidate also gives the needed determinant and local reduction arguments directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1008_v2.md#origin) | I checked the scope of the signed determinant question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v2.md#statement) | I checked the hypotheses, scales, quantifiers, bounds and both example families. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G1008_v2.md#measure) | I checked the shifts, orders, positivity and (5). |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G1008_v2.md#quotient) | I checked the radius, saturated quotient, full order in (6) and choice of direction. |
| [Finding](#finding) | [Counting powers](../../claims/Yin_C_G1008_v2.md#orders) | I checked injectivity, the surviving powers, multiplicity and (2)–(3). |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G1008_v2.md#digits) | I checked the strict cutoff, signed reduction, (4) and indicator arrays. |
| [Finding](#finding) | [Reciprocal factor](../../claims/Yin_C_G1008_v2.md#factor) | I checked the trace roots, irreducibility and degree of every positive power. |
| [Finding](#finding) | [Alternant](../../claims/Yin_C_G1008_v2.md#alternant) | I checked (7)–(8), the two orders, the dimension and the support bound. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G1008_v2.md#blocks) | I checked the coupling, sign choice, rank, (9) and repeated lists. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G1008_v2.md#local) | I checked the reduction, uniqueness, (10) and the largest order. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1008_v2.md#limits) | I checked the conditional sum from (11) and the unresolved scope. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The decision identifies the continued individual objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic normalization for context. |
| [Finding](#finding) | [C1008 v1](../../claims/Yin_C_G1008_v1.md#limits) | I checked the conditional signed determinant estimate after translation. |
| [Finding](#finding) | [C147 v308 test](../../claims/Yin_C_G0147_v308.md#statement) | I checked (1)–(3) and the simple parent and equal order assertions for one row. |
| [Finding](#finding) | [C147 v308 lattice](../../claims/Yin_C_G0147_v308.md#greedy) | I checked the original norms of the generators and saturation. |
| [Finding](#finding) | [C147 v308 comparison](../../claims/Yin_C_G0147_v308.md#relative) | I checked the scope of order descent to the given target. |
| [Finding](#finding) | [C345 v330](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked the Euler derivative argument over the characteristic zero field used here. |
| [Finding](#finding) | [C147 v301 bound](../../claims/Yin_C_G0147_v301.md#statement) | I checked (2) with the actual coefficient length and box radius one. |
| [Finding](#finding) | [C147 v301 iteration](../../claims/Yin_C_G0147_v301.md#iteration) | I checked the two order regimes and the use of the shortened zero. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11, pp. 162–163, for products over the integers. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the leading coefficient and invariance under Laurent monomials in the measure input to C1008 v1. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, §1.2, (1.2) for the nonzero center and boundary zeros. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked version 1.0, §3 for the monic closed disk case with nonzero constant term. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the attribution of the singleton Gram matrix bound to Theorem 1.1 in arXiv:1704.05421v2. |
| [Finding](#finding) | [Kra99](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked arXiv v3, p. 5, (2.1) for the determinant and its sign. |
| [Finding](#finding) | [Sta16b existence](../../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) | I checked arXiv v2, p. 2, Theorem 2.1(4) for principal ideal rings. |
| [Finding](#finding) | [Sta16b minors](../../literature/pdf/Sta16b--arxiv-v2.pdf#page=3) | I checked arXiv v2, p. 3, Theorem 2.4 for products of successive diagonal factors. |
| [Finding](#finding) | [R3025](Yin_R_G3025_v1.md#finding) | I checked coverage of the signed determinant estimate and its source inputs. |
| [Finding](#finding) | [R2552](Yin_R_G2552_v1.md#finding) | I checked coverage of the short generators and simple parent assertion in C147 v308. |
| [Finding](#finding) | [R2542](Yin_R_G2542_v1.md#finding) | I checked coverage of the absolute order bound in C147 v301. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I checked the recorded scope for the Euler derivative argument. |
