---
author: Yin
---

# Independent review of integer completion from interior roots in C1025 v5

## Finding

I found no mathematical gap in (1) through (5) or in the stated consequences under their respective length hypotheses.
I checked the whole argument for the working copy of [C1025 v5](../../claims/Yin_C_G1025_v5.md#statement) with file SHA-256 `3B0986A8F1F3F515BE1BE23F5A669E06875F80267F5C92E60987AF77B1640746`.
This intermediate result estimates the cost of prescribed ends for multiples of a given polynomial.
It leaves the uniform positive Mahler measure question open.

Sheng Yin is the human record author under the key Yin.
I performed this review as a separate Codex agent at `2027-01-01T10:37` UTC in a fresh context with no role in developing the proof.
I formed my initial finding from the fixed candidate and the mathematical portions of its cited inputs with assessment histories withheld.
I then checked the relevant input decisions, earlier findings, source records and the evaluation determinant in C209 v1.
I used no development dialogue or author defense.

### Normalization and the two lower bounds

For a nonzero polynomial with leading coefficient \(c\), the total measure is \(\log|c|+\sum_\alpha\log\max(1,|\alpha|)\) in natural logarithms with multiplicities.
Since \(P\) is monic, reciprocal and has \(P(0)=1\), the exterior roots have positive total log modulus \(\mu\), and their inverses give exactly the interior list.
The interior depths \(r=-\log|z|\) sum to \(\mu\) and have maximum \(\lambda>0\).
Conjugation preserves this list, so \(I\) is real as a rational function, with \(|I(0)|=e^{-\mu}\).
Every factor has boundary modulus one, and replacing \(X-z\) by \(1-\bar z X\) preserves the degree since \(z\ne0\).
Roots on the circle remain in the polynomial.

For any real solution \(F\), cancellation makes \(F/I\) a polynomial.
Integrating monomials against probability arclength gives \(\|F/I\|_2=\|F\|_2\), and division by the unit \(I\) in the Taylor series ring gives the specified low list.
Reversal in length \(N\) preserves this norm and divisibility by \(P\), including when the high entries vanish.
Applying the same argument to the reversal gives the second lower bound with \(B\).
Conversely, multiplying a truncated quotient by \(I\) and truncating again recovers the prescribed block.
The poles of \(I\) lie strictly outside the closed disk, so the geometric series converge uniformly on the circle and integration of the squared polynomial partial sums proves contractivity.
In particular \(T_a\ge\|A\|_2\) and \(T_b'\ge\|B\|_2\), also for equal lengths or one zero block.

### Projection and placement of the two blocks

At \(T=d^2>2\sqrt2\,e^2d\) for large \(d\), C986 v25 gives a single \(C\) for this \(P,L\).
The monic product \(D=PC\) has degree \(h<2d<L\), constant term \(\pm1\) and measure \(\mu\).
Inversion permutes the primitive roots at each order, so \(X^hD(1/X)=\pm D(X)\), allowing order one, repetitions and \(C=1\).
The polynomial \(O=D/I\) has degree \(h\) and \(|O(0)|=e^\mu\).
Equality of the circle moduli gives identical Gram matrices for corresponding shifts of \(O\) and \(D\).
This permits the use of the monic volume estimate on \(D\).

I checked (4) of v4 for arbitrary positive \(t\).
The successive shift distances minimize \(\|DQ\|_2\) over monic \(Q\) of each degree, decrease weakly by shifting and are at least \(e^\mu\) by the geometric mean bound.
For \(u=L-h\) each order-\(u\) minor in a linear multiplication has at most one nonzero permutation since distinct chosen rows from successive pairs must increase.
The intermediate row choices contribute at most \(\prod_{i=1}^{h-1}\binom{u+i}{i}\), and taking the square root of the Gram determinant contributes at most \(\binom Lh^{1/2}\) beyond the maximum final minor.
Together the root factors contribute at most \(e^{u\mu}\), so \(b_L(D)\le u\mu+(h^2/2)\log L\).
Each later log distance is bounded by the average of the first \(u\) log distances, independently of \(t\) and of root separation.

In length \(L+t\) the \(L+t-h\) shifts of \(O\) form a basis.
The low coefficient map has a triangular matrix with diagonal \(O(0)\) on the first \(t\) shifts.
The last \(L-h\) shifts map to zero and span the kernel by dimension.
Taking the orthogonal complement inside the space of multiples, the projected first shifts have volume \(\exp(b_{L+t}(D)-b_L(D))\) by factoring out the kernel volume.
Their images retain the triangular determinant of modulus \(e^{t\mu}\).
Thus the absolute determinant of the restricted map is
\[
 e^{t\mu-b_{L+t}(D)+b_L(D)}
 \ge \exp\!\left(-\frac{th^2\log L}{2(L-h)}\right)\ge e^{-E_t}.
\]
All singular values are at most one, so each is at least their product.
This proves the inverse bound even at \(t=1\).

For either list the inverse gives \(G=OQ\) with \(\deg Q<L+t-h\), hence \(IG=DQ\) has the same norm and fits in length \(L+t\).
Its low block is correct by truncated multiplication.
Writing the two resulting polynomials as \(H_1,H_2\), the sum is \(H_1+X^{N-1}H_2(1/X)\).
The reversed quotient uses nominal degree \(L+b-1-h\), so the second summand remains divisible by \(D\).
It vanishes below \(a\), and \(H_1\) vanishes from \(N-b=L+a\) onward.
The triangle inequality gives the upper bound \(e^{E_a}T_a+e^{E_b}T_b'\).

### The basis at the supplied length and the integer solution

I checked why the bound from C986 v25 holds at the original \(L\).
In C986 v17 the shift lattice at length \(2d\) has a unit minor and the same covolume as its integral orthogonal complement by unimodular completion and duality.
The evaluation determinant uses the distinct roots of \(P\) and \(|\operatorname{disc}P|\ge1\).
Bounding the evaluation rows gives covolume at most \((2d)^{d/2}e^{(2d-1)\mu}\).
A translated cube in rank \(d\) gives \(G_0\ne0\) with \(\deg G_0<d\) and \(\|PG_0\|_2\le H_0=2\sqrt2\,e^2d\).
Removing a power of \(X\) preserves the norm.
At every successful test the product of values of a cofactor avoiding \(\Phi_n\) over primitive roots would be a nonzero integer.
The geometric mean of the evaluation bounds would then force the norm of the multiple to exceed \(T\).
Thus the successive products \(C\) divide \(G_0\), proving termination and \(h<2d\).

Set \(j=L-h\), \(k=\deg(G_0/C)<d\) and \(r=j-2k\ge L-4d\).
For a unit point \(\zeta\), the minimum at width \(u\) is the volume of \(u\) shifts of \(D\) divided by that of \(u-1\) shifts of \((X-\zeta)D\), by projection off the kernel of cofactor evaluation.
This remains valid at a zero of \(D\).
In v25 each added unit linear factor on \(m\) coordinates has product of singular values \(\sqrt{m+1}\) by its maximal minors and smallest singular value at least \(1/m\) by partial sums.
With \(m-u\le2d\), at most \(d\) factors add \(O(d^2\log L)\) to the log volume bound above \(u\mu\) from the evaluation estimate.
The decreasing increments for \((X-\zeta)D\) near width \(j\) are therefore at most \(\mu+O(d^2\log L/L)\), and those for \(D\) are at least \(\mu\).
Shortening by \(2k\) raises the log minimum by at most \(O(d^3\log L/L)=o(1)\) uniformly for \(L\ge d^5\).
Hence all remaining cyclotomic tests at \(r\) are at most \(2T\).

For every remaining noncyclotomic irreducible \(Q\), the factor \(X\) is excluded and \(\deg Q\le d\).
In v19 a violation of \(m(Q)\ge1/(16d^2)\) forces monicity.
For a prime \(4d<p<8d\), the congruent power sums at indices \(l,pl\) for \(1\le l\le d\) differ by at most \(2\sqrt e\,d<p\), hence agree.
The logarithmic derivative then determines the same root multiset after powering, forcing nonzero roots to be roots of unity.
The constant and monomial tests with the leading coefficient included now give \(\log A_r(Q)\le h\log 2+\mu-(r-1)/(16d^3)<0\) for large \(d\).

I checked the finite basis theorem of C986 v17 at equality \(j=r+2k\).
For a divisor of degree \(g\le k\) with leading coefficient \(c\ge1\), the quotient volume estimate at width \(w\ge r+k\) uses \(c^{-(w-g)}\le c^{1-r}\).
Projecting the first tensor factor perpendicular to preceding Vandermonde rows bounds the row distances below by the corresponding Vandermonde distances times the evaluation norms.
The determinant cancels for distinct roots, and continuity of the original volumes and evaluation norms permits repeated roots.
The largest minimizing spaces contain all fitting shifts of the cofactor and embed under both inclusion and shift by the volume inequality for sums and intersections.
Their codimensions are at most \(k\) and nonincreasing, so the codimensions at \(w,w+1\) agree for some \(r+k\le w\le r+2k\).
At this width adjoining the shift gains one dimension, and induction using the inverse image of the intersection under the shift gives consecutive multiples of a primitive divisor.
For positive codimension \(g\), the quotient volume is at most \(g^{g/2}(H/\sqrt k)^g\le H^g\) with \(H\) as in v17, forcing the full space to minimize as well.
Fullness persists, and for \(k=0\) it follows directly from the shifts.
In rank \(s>0\) the quotient covolume bound \(H^s\) gives a nonzero vector of norm at most \(2\sqrt s\,H\) by translating the cube of side \(2H\).
Shortest vectors are primitive, so successive lifts and reverse reduction give an integral basis with norms at most \(2jH\le 2j\max(H_0,2\sqrt k\,T)\le4L\sqrt d\,d^2\).

In C1025 v3 take nominal degree \(W=N-1\) and divisor \(D\).
The quotient length \(N-h=a+b+L-h\) permits disjoint recursions with pivots \(D(0)=\pm1\) and \(1\) at the reversed end.
Zero filling gives an integer reference multiple \(F_0\).
Subtracting it from the real solution gives \(X^aY\) with \(\deg Y<L\) and \(D\mid Y\) because \(D(0)\ne0\).
The integral basis spans this real space of dimension \(L-h\) because all fitting shifts belong to its integer span.
Independent rounding with mean preserved gives errors of variance \(\theta(1-\theta)\le1/4\) for fractional part \(\theta\).
The mixed terms vanish in expectation, so the expected squared change is at most
\[
 (L-h)(4L\sqrt d\,d^2)^2/4\le4L^3d^5\le4L^4.
\]
Some outcome costs at most \(2L^2\), and adding the shifted rounded combination to \(F_0\) affects only positions \(a,\ldots,a+L-1\).
Both feasible sets for \(P\) are now nonempty and closed, with compact bounded norm sublevel sets.
This proves attainment and the first line of (2), including \(M_{\mathbb R}\le M_{\mathbb Z}\).

### Taylor bounds and coefficient costs

The triangular contraction for multiplication by \(I\) on \(t\) entries has determinant of modulus \(e^{-t\mu}\), so its inverse has norm at most \(e^{t\mu}\).
For the other estimate choose \(s>\lambda\), so the entire circle \(|X|=e^{-s}\) lies inside every pole radius of \(1/I\).
For a root of depth \(r\), the numerator squared minus the denominator squared of the inverse factor is the positive phase-independent quantity \((1-|X|^2)(1-|z|^2)\).
Minimizing the denominator aligns the phases and gives the log maximum
\[
 r+\log\!\left(1+\frac{1-e^{-2r}}{e^{s-r}-1}\right)
 \le r+\frac{2r}{s-\lambda}.
\]
Summing uses \(\sum r=\mu\), with no requirement that the maximizing phases agree.
Uniform convergence on the smaller circle permits termwise orthogonality for the mean square.
For \(0\le n<t\) the weight \(e^{-2ns}\) is at least \(e^{-2ts}\), and the input polynomial has mean square at most its squared coefficient norm.
The resulting exponent \(ts+\mu+2\mu/(s-\lambda)\) at \(s=\lambda+\sqrt{2\mu/t}\) equals \(t\lambda+\mu+2\sqrt{2t\mu}\).
This proves both alternatives for both inputs.

Write \(T_{\max}=\max(T_a,T_b')\).
Integrality and the nonzero prescription give \(T_{\max}\ge1\).
When \(q\le L/d^2\), we have \(E_t\le2L\log L/(L-2d)\le3\log L\) for \(t=a,b\).
Consequently \(T_{\max}\le M_{\mathbb Z}\le4L^3T_{\max}\), proving (3).
Under the polynomial length and coefficient bounds, \(N\le2L\) and each input norm is at most \(\sqrt q\,d^K\).
Both expressions defining \(U_t\) increase with \(t\), and (4) makes the second \(O(\log d)\).
Passing to the sum of absolute coefficients costs at most \(\sqrt N\), giving the asserted polynomial bound.

For \(A=B=1\), without (4), the same estimates bound the logarithm of the minimum sum by
\[
 q\lambda+\mu+2\sqrt{2q\mu}+\log(4L^3\sqrt N).
\]
Evaluation at an interior root of modulus \(e^{-\lambda}\) forces \(1\le e^{-a\lambda}\|F\|_1\) because the constant is one and \(f_i=0\) for \(0<i<a\).
Reversal gives the corresponding bound for \(b\), proving (5).
For \(\lambda=\mu\) the first Taylor bound removes the square root loss.
For \(a=b\) and \(a\mu\le\log d\) it gives \(e^{U_a}\le d\), with the two end coefficients fixing the constant term and monicity.
The bound in C986 v19 (5) for \(P\) gives \(a\le16d^2\log d\le L/d^2\) for large \(d\).
Length one leaves no intervening zero to prescribe.

### Sources and limits

I found the local source evidence sufficient for the uses above.
Den09 v1, Section 1, supplies the normalized integral, and the root sum in its audit follows from Hay59, Part I, Section 1.2, formula (1.2), after removing any power of \(X\).
The audited boundary argument permits zeros on the circle.
I used the full circle at the top of Sha23, page 97, and checked orthogonality directly in view of the inconsistent integration limits below (8.1).
C933 v172 supplies only the product convention.
I checked the cited source records for cyclotomic polynomials, resultants, the prime interval and the cube argument at the scopes below.
I used the recorded source evidence without reopening the original publications.
The earlier project reviews served to check the scope of the fixed inputs after my initial finding.
This finding concerns the specified working revision and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v5 statement](../../claims/Yin_C_G1025_v5.md#statement) | I checked the hypotheses, nominal length, order of the high block, both minima and the ranges in (1) through (5). |
| [Finding](#finding) | [C1025 v5 factors](../../claims/Yin_C_G1025_v5.md#factor) | I checked conjugation, the constant term, degree, cancellation, both orientations and the norm contraction. |
| [Finding](#finding) | [C1025 v5 projection](../../claims/Yin_C_G1025_v5.md#projection) | I checked the two Gram volumes, the image determinant, (6), the inverse and the placement of both lifts. |
| [Finding](#finding) | [C1025 v5 integers](../../claims/Yin_C_G1025_v5.md#integer) | I checked existence, the space left after subtraction, unbiased rounding, the loss and attainment. |
| [Finding](#finding) | [C1025 v5 Taylor bounds](../../claims/Yin_C_G1025_v5.md#taylor) | I checked both inverse estimates, the phase maximum, the weighted mean square and the optimizing radius. |
| [Finding](#finding) | [C1025 v5 cost](../../claims/Yin_C_G1025_v5.md#cost) | I checked the logarithmic comparison, polynomial cost, both sides of (5) and the equal length and unit length cases. |
| [Finding](#finding) | [C933 v172](../../claims/Yin_C_G0933_v172.md#statement) | I checked the normalization of the finite product over the open disk with multiplicities. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked the monic distances, the linear factor minors and (4) at length \(L\) for all increments. |
| [Finding](#finding) | [C1025 v4 rounding](../../claims/Yin_C_G1025_v4.md#basis) | I checked the reference solution and the squared error for a general integral basis on the free interval. |
| [Finding](#finding) | [C1025 v3 data](../../claims/Yin_C_G1025_v3.md#statement) | I checked the nominal degree, allowed trailing zeros, unit pivots and quotient length. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked the two integral recursions with disjoint prescribed entries for the divisor \(D\). |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I checked the polynomial class, threshold, common cofactor degree and basis at the supplied length. |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked the resultant obstruction and termination through divisibility of the short cofactor. |
| [Finding](#finding) | [C986 v25 width](../../claims/Yin_C_G0986_v25.md#length) | I checked the evaluation kernel, the unit factor singular values and the uniform change under shortening by \(2k\). |
| [Finding](#finding) | [C986 v25 basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the remaining tests, the equality of widths and the basis norm including a constant residual cofactor. |
| [Finding](#finding) | [C986 v17 theorem](../../claims/Yin_C_G0986_v17.md#statement) | I checked the complex test, leading coefficient power and length in (1). |
| [Finding](#finding) | [C986 v17 volumes](../../claims/Yin_C_G0986_v17.md#volume) | I checked the quotient determinant, the tensor row bound and continuity at repeated roots. |
| [Finding](#finding) | [C986 v17 minimizers](../../claims/Yin_C_G0986_v17.md#cut) | I checked the inclusions, the equal codimensions and the bound forcing the full minimizing space. |
| [Finding](#finding) | [C986 v17 basis](../../claims/Yin_C_G0986_v17.md#basis) | I checked quotient covolumes, primitive lifts and the reverse reduction bound. |
| [Finding](#finding) | [C986 v17 cofactor](../../claims/Yin_C_G0986_v17.md#finite) | I checked the orthogonal lattices at length \(2d\) and the short cofactor in (5). |
| [Finding](#finding) | [C986 v19 other factors](../../claims/Yin_C_G0986_v19.md#other) | I checked the leading coefficient in (4), the power sum proof of (5) and its applicability to \(P\) and the residual factors. |
| [Finding](#finding) | [C986 v1 setting](../../claims/Yin_C_G0986_v1.md#count) | I checked the input polynomial class and discriminant normalization. |
| [Finding](#finding) | [C986 v2 growth](../../claims/Yin_C_G0986_v2.md#growth) | I checked the upper covolume estimate for the original polynomial at the lengths used. |
| [Finding](#finding) | [C209 v1 determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | I checked the distinct root evaluation matrix and the row bound in (2). |
| [Finding](#finding) | [C147 v245 division](../../claims/Yin_C_G0147_v245.md#proof) | I checked primitive divisibility and the nonzero integral determinant including a constant second polynomial. |
| [Finding](#finding) | [C926 v1 volume inequality](../../claims/Yin_C_G0926_v1.md#filtration) | I checked attainment by exterior vectors and the projection and saturation argument for (3). |
| [Finding](#finding) | [C917 v156 averaging](../../claims/Yin_C_G0917_v156.md#fiber) | I checked the fundamental cell averaging argument used for the translated cubes. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm in Section 1 of the 2009 preprint. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with leading coefficient, multiplicities and boundary zeros. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and the treatment of boundary singularities on printed pages 3 and 4. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the full circle convention on page 97 of the May 2023 notes. |
| [Finding](#finding) | [R1835 Fourier evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded discrepancy in the two upper limits below (8.1) and the normalization. |
| [Finding](#finding) | [Bel17 cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the primitive root description, integrality and irreducibility on pages 3 and 6–7 of the April 2017 notes. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention in v1 for the product over roots of a monic polynomial. |
| [Finding](#finding) | [Ked07 prime interval](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 at modulus one with exponent two, which supplies the prime for sufficiently large degree. |
| [Finding](#finding) | [Fuk19 attribution](../literature/Fuk19/readme.md#edition) | I checked the Spring 2019 attribution of the translated cube argument to Section 1.3, Theorems 1.3.1 and 1.3.2. |
| [Finding](#finding) | [R3269 division](Yin_R_G3269_v1.md#finding) | I compared the prior check of the nominal reversal and quotient recursions in v3. |
| [Finding](#finding) | [R3274 growth](Yin_R_G3274_v1.md#finding) | I compared the prior check of the minors and increments in v4. |
| [Finding](#finding) | [R3275 rounding](Yin_R_G3275_v1.md#finding) | I compared the prior check of the basis length, integer reference and rounding in v4. |
| [Finding](#finding) | [R2743 terminal basis](Yin_R_G2743_v1.md#finding) | I compared the evidence for selection, shortening and the terminal basis of C986 v25. |
| [Finding](#finding) | [R2735 finite basis](Yin_R_G2735_v1.md#finding) | I compared the evidence for minimizing spaces, primitive lifts and the starting cofactor of C986 v17. |
| [Finding](#finding) | [R2737 remaining factors](Yin_R_G2737_v1.md#finding) | I compared the evidence for the degree bound and power sum argument of C986 v19. |
