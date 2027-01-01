---
author: Yin
---

# Polynomial cost of completing two integer blocks in C1025 v4

## Finding

The proof of [C1025 v4](../../claims/Yin_C_G1025_v4.md#statement) establishes (1) with both prescribed blocks and the common divisor \(PC\), and establishes (2) for all three norms.
Sheng Yin is the human record author.
At 2027-01-01T10:25 UTC I completed the mathematical review as a separate Codex agent in an isolated context with no role in developing the proof.
I checked the entire working candidate `mathematics/claims/Yin_C_G1025_v4.md` at SHA-256 `BC98B5ABCF2846E225F419E167D6B8B9508B8EA190A3B8199565D2E38320F724`.
The digest identifies the candidate bytes alone.
I formed my initial findings from the candidate and the relevant mathematical arguments in its inputs with assessment histories withheld.
I then checked the applicable decisions, earlier findings and source evidence at the interfaces recorded below.
I received no proof development discussion or author defense.
This review concerns an intermediate claim and makes no Task decision.

### Volume growth

For \(u=s-h\), the \(u\) shifts of \(U\) are independent by their distinct leading degrees.
The distance at shift \(i\), starting with \(i=0\), minimizes \(\|UQ\|_2\) over monic real \(Q\) of degree \(i\), since the preceding shifts allow every lower coefficient.
Multiplication by \(X\) takes each such test to a test for the next distance with equal norm.
Thus the logarithms of the distances decrease weakly and sum to \(b_s(U)\).

With natural logarithms and probability arclength, removing powers of \(X\) before applying centered Jensen gives the total root sum including the logarithm of the absolute leading coefficient and every multiplicity.
Boundary zeros have integrable logarithms and contribute zero to the correction.
Full-circle integration makes every cross term of distinct powers vanish, so the quadratic mean equals the unnormalized coefficient norm.
The quadratic mean dominates the geometric mean \(e^{m(U)+m(Q)}\), which is at least \(e^{m(U)}\) since \(Q\) is monic.
This gives the lower bound even for a zero root or repeated boundary roots.

The \(i\)-th linear multiplication has \(u+i\) rows and \(u+i-1\) columns.
In any nonzero term of a minor, distinct rows picked from the support pairs \(\{j,j+1\}\) must increase with the column indices.
Each size-\(u\) minor therefore has modulus at most \(\max(1,|z_i|)^u\).
At intermediate stage \(i\) the expansion sums over \(\binom{u+i}{i}\) choices, and the final Gram determinant sums the squared moduli of \(\binom{s}{h}\) minors.
The product of the root bounds is \(e^{u m(U)}\), and the exponent of \(s\) after taking the square root is at most \(h/2+\sum_{i=1}^{h-1}i=h^2/2\).
At \(s=h\) the volume is one.
For \(s>h\) every later log distance lies between \(m(U)\) and the preceding average \(b_s(U)/(s-h)\), proving (4) for all integer \(t\ge0\).

### Remainders and the correction

For \(g>0\) the map \(PH\mapsto H\bmod C\) on length-\(s\) multiples of \(P\) has domain dimension \(s-d\) and is onto since \(s\ge L>h=d+g\).
Its kernel has the \(s-h\) shifts of \(B\) as a basis.
The first \(g\) monomials followed by the \(s-h\) shifts of \(C\) give a unit triangular basis in the cofactor coordinates, with degrees from zero through \(s-d-1\).
Multiplication by \(P\) gives volume \(V_s(P)\) for this full list and \(V_s(B)\) for its last group.
Orthogonal projection off the kernel realizes each minimum, gives a Euclidean quotient of dimension \(g\) and leaves volume \(D_s=V_s(P)/V_s(B)\) for the projected first group.

Shifting a minimizing representative by \(a\) fits in length \(L+a\le N\), so multiplication by \(X^a\) contracts \(q_L\) into \(q_N\).
Its coordinate determinant has modulus \(|C(0)|^a=1\), making its metric volume ratio \(D_N/D_L\).
Completing any unit vector to an orthonormal basis bounds that volume ratio above by the length of its image, since each remaining image has length at most one.
Hence \(q_L(v)\le(D_L/D_N)q_N(X^av)\), including \(v=0\).
The logarithm of the multiplier is the growth of \(b_s(B)\) from \(L\) to \(N\) minus the growth of \(b_s(P)\).
Using the upper bound in (4) for \(B\) and the lower bound for \(P\) cancels \((a+b)\mu\) because every factor of \(C\) has measure zero.
The remainder is at most \((a+b)h^2\log L/(2(L-h))\le E\) since \(h<2d<L\).
This uses the entire quotient and allows repeated cyclotomic factors.

For \(F=PQ\), the bound \(q_N(Q\bmod C)\le\|F\|_2\) applies since \(\deg Q<N-d\).
Taking the inverse shift of that residue gives a minimizing \(H\) with \(\deg H<L-d\), \(C\mid Q-X^aH\) and \(\|PH\|_2\le e^E\|F\|_2\).
Thus \(F'=F-X^aPH\) is a multiple of \(B\) with changes confined to indices \(a\) through \(N-b-1\), and the triangle inequality gives the stated factor \(1+e^E\).
For \(C=1\) one keeps \(F'=F\) and \(h=d\).

### Existence of the basis and the integer completion

The monic irreducible reciprocal \(P\) with \(P(0)=1\) and total logarithmic measure \(0<\mu\le1\) meets the polynomial hypotheses of C986 v25.
The free length \(L\ge d^5\) itself is admissible, and \(T=d^2>2\sqrt2\,e^2d\) for large \(d\).
Its strict tests force each selected product \(C\) to divide the initial cofactor \(G_0\) of degree below \(d\), since \(\|P G_0\|_2\le 2\sqrt2\,e^2d<T\).
This gives \(g<d\), and stripping initial powers of \(X\) from \(G_0\) preserves the bound.

For \(k=\deg(G_0/C)<d\) and \(j=L-h\), the width \(r=j-2k\) is positive and \(j=r+2k\) meets the basis theorem of C986 v17 with equality.
The shortening by \(2k\) costs \(O(d^3\log L/L)=o(1)\) in the logarithm uniformly for \(L\ge d^5\), so the remaining cyclotomic tests are at most \(2T\).
For other factors the nonzero constant term excludes \(X\), and the negative term \(-(r-1)/(16d^3)\) in the bound from v19 dominates \(h\log 2+\mu\) since \(r\ge L-4d\).
The v17 bound is therefore at most \(2j\max(2\sqrt2\,e^2d,2\sqrt{k}\,T)\le4L\sqrt d\,T\), with the factor tests omitted at \(k=0\).
In v17 a constant codimension step occurs within \(r+k\) through \(r+2k\) because at most \(k\) strict drops are possible.
At that step a positive codimension \(c\) would give a common divisor of degree \(c\) and a quotient volume at most \(H^c\) by (3) there, contradicting maximality of the minimizing subspace.
The full space remains minimizing at subsequent widths.
Shortest nonzero quotient vectors are primitive, so their lifts extend primitive sublattices by one rank each time.
Reverse reduction bounds the lengths by \(2\sqrt{j}\,H\sqrt{1+(j-1)/4}\le2jH\) in the notation of v17.
Multiplication by \(B\) takes this basis to an integral basis of \(B\mathbb Z[X]_{<j}\), which spans the real space since it contains all \(j\) independent shifts of \(B\).

For the two divisions in C1025 v3 take polynomial \(B\), nominal degree \(W=N-1\) and free length \(L\).
The quotient length is \(N-h=a+b+L-h\), so the forced blocks are disjoint.
The pivots \(B(0)=\pm1\) and the leading coefficient one give integral entries in both directions, including after padding by leading zeros.
Filling the remaining entries by zero gives an integral \(G\) without any squarefreeness requirement on \(B\).
Then \(F'-G=X^aY\) with \(\deg Y<L\) and \(B\mid Y\) because \(X\) is invertible modulo \(B\).

Write \(Y=\sum_{i=1}^{j}y_iU_i\) in the resulting basis.
For a coordinate with fractional part \(\theta\), choosing \(n_i=\lfloor y_i\rfloor+1\) with probability \(\theta\) and \(\lfloor y_i\rfloor\) otherwise gives mean error zero and variance \(\theta(1-\theta)\le1/4\).
Independence cancels all cross terms even for a nonorthogonal basis.
The expected squared error is at most \((L-h)(4L\sqrt d\,d^2)^2/4\le4L^3d^5\le4L^4\).
Some outcome has norm error at most \(2L^2\), unchanged by shifting.
For that outcome \(F_*=G+X^a\sum_i n_i U_i\) preserves both end blocks and divisibility by \(B\).
Since \(F_*-F'=X^a\sum_i(n_i-y_i)U_i\), the estimate in (1) holds for every feasible real \(F\) with no bound needed on \(\|G\|_2\).

### Costs and limits

Feasibility and closedness in finite dimension give all minima by intersection with a bounded norm sublevel set.
A nonzero prescribed integer forces each real minimum to be at least one, and inclusion of the feasible sets gives the lower ratio.
For \(a+b\le L/d^2\) we have \(N\le2L\) and \(E\le 2L\log L/(L-2d)\le3\log L\) for large \(d\).
The Euclidean ratio is at most \(1+L^3+2L^2\le2L^3\).
The inequalities \(M_{1,\mathbb Z}\le\sqrt N M_{2,\mathbb Z}\) and \(M_{2,\mathbb R}\le M_{1,\mathbb R}\) cost a single factor \(\sqrt N\).
For the maximum norm the same factor follows from \(M_{\infty,\mathbb Z}\le M_{2,\mathbb Z}\) and \(M_{2,\mathbb R}\le\sqrt N M_{\infty,\mathbb R}\).
In either case \(2L^3\sqrt{2L}\le L^4\) for \(L\ge8\).
The example \(a=b=d^3,\ L=2d^5\) attains the stated length threshold \(a+b=L/d^2\).
In this range the logarithmic loss is \(O(\log d)\) for any fixed polynomial upper bound on \(L\), independently of the data.

The final comparison takes the two end fractions of \(N\) fixed with sum below one, so \((a+b)/L\) is bounded and \(E=O(d^2\log L)\).
A lower bound on both end fractions alone would allow \(L/N\) to tend to zero.
C1025 v3 applies its cost bounds to \(P\), which is squarefree by irreducibility in characteristic zero.
Its length parameter \(\max(d,a,b)\) is \(O(L)\) here, so its logarithmic losses for \(p=1,\infty\) are \(O(\sqrt d\log L)\).
The corresponding Euclidean comparison also follows from the maximum norm with an additional \(\tfrac12\log N\) in logarithmic cost.
The transfer requires no small geometric means at roots of unity and gives no low-cost real completion or uniform lower bound for positive total Mahler measure.

### Evidence used

After normalizing the end of each pre-assessment body to one line feed, I matched the SHA-256 digests of C986 v25 and C1025 v3 to those recorded in R2743 and in R3268 and R3269, respectively.
I used their selected results at the indicated interfaces and checked the substitutions above.
The qualification in R3269 about two distinct positions in each block concerns a separate example.
I used the recorded source inspections for the integral, Jensen formula and full-circle convention and checked their application here.
The review does not repeat the original source proofs or the entire earlier dependency chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v4 context](../../claims/Yin_C_G1025_v4.md#origin) | I distinguished the earlier cost comparison from the new correction inside the interval. |
| [Finding](#finding) | [C1025 v4 statement](../../claims/Yin_C_G1025_v4.md#statement) | I checked all parameters, the two end blocks, the extra divisor, (1), (2) and the uniform logarithmic consequence. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked the monic distances, the rectangular minors, the empty volume and both increment bounds. |
| [Finding](#finding) | [C1025 v4 quotient](../../claims/Yin_C_G1025_v4.md#quotient) | I checked the quotient dimensions, projected volumes, shift determinant, contraction direction and cancellation in (6). |
| [Finding](#finding) | [C1025 v4 correction](../../claims/Yin_C_G1025_v4.md#correction) | I checked the inverse residue shift, degree, support, norm and the case of the constant cofactor. |
| [Finding](#finding) | [C1025 v4 basis](../../claims/Yin_C_G1025_v4.md#basis) | I checked existence and rank at length \(L\), endpoint feasibility, divisibility after removing the shift and the variance bound. |
| [Finding](#finding) | [C1025 v4 scope](../../claims/Yin_C_G1025_v4.md#scope) | I checked attainment, both directions of (2), the constants, the example and the limits of the comparison. |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I matched the polynomial hypotheses, threshold and common cofactor at the free length. |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked why every selected copy divides the available cofactor and why the added degree stays below \(d\). |
| [Finding](#finding) | [C986 v25 width](../../claims/Yin_C_G0986_v25.md#length) | I checked the shift and minor argument used in (3) and the uniform shortening estimate used for the terminal basis. |
| [Finding](#finding) | [C986 v25 terminal basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the shortened width, remaining factors, constant cofactor case and full integral basis bound. |
| [Finding](#finding) | [C1025 v3 statement](../../claims/Yin_C_G1025_v3.md#statement) | I checked feasibility for monic polynomials with unit constant term and the separate squarefree comparison for the original polynomial. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked both triangular recursions at nominal degree \(N-1\) and the disjoint quotient blocks. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of Section 1. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen with the leading coefficient, roots at zero and all multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, Section 1.2, pages 3–4, formula (1.2), including boundary zeros and the sign of the interior sum. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the recorded full-circle definition at the top of page 97 for the finite polynomial mean square. |
| [Finding](#finding) | [R1835 on Sha23](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the distinction between the definition and the erroneous upper limits below (8.1). |
| [Finding](#finding) | [C986 v17 basis theorem](../../claims/Yin_C_G0986_v17.md#statement) | I checked the width condition, integral inputs and omission of the factor maximum for a constant cofactor. |
| [Finding](#finding) | [C986 v17 quotient bound](../../claims/Yin_C_G0986_v17.md#volume) | I checked the projection and multiplicity argument supporting the basis theorem used in v25. |
| [Finding](#finding) | [C986 v17 minimizing subspaces](../../claims/Yin_C_G0986_v17.md#cut) | I checked the stable codimension step and the full-space conclusion at the required width. |
| [Finding](#finding) | [C986 v17 integral lifts](../../claims/Yin_C_G0986_v17.md#basis) | I checked primitive successive lifts and the norm bound after reverse reduction. |
| [Finding](#finding) | [C986 v17 initial cofactor](../../claims/Yin_C_G0986_v17.md#finite) | I checked the degree and norm in (5) used to start selection. |
| [Finding](#finding) | [C986 v19 other factors](../../claims/Yin_C_G0986_v19.md#other) | I checked the use of (4) and (5) for the residual noncyclotomic factors and the degree parameter in the lower bound. |
| [Finding](#finding) | [C986 v25 decision](../../claims/Yin_C_G0986_v25.md#decision-selection) | I verified the selection of the terminal basis and its width estimate with R2743. |
| [Finding](#finding) | [R2743 on C986 v25](Yin_R_G2743_v1.md#finding) | I checked the reviewed revision and the evidence for the initial cofactor, width change and terminal basis. |
| [Finding](#finding) | [C1025 v3 decision](../../claims/Yin_C_G1025_v3.md#decision-cost-of-two-integer-blocks) | I verified the selected feasibility and cost results and the example qualification. |
| [Finding](#finding) | [R3268 on C1025 v3](Yin_R_G3268_v1.md#finding) | I checked the reviewed revision and the coverage of nominal reversal, integral pivots and feasibility. |
| [Finding](#finding) | [R3269 on C1025 v3](Yin_R_G3269_v1.md#finding) | I checked the second finding on the quotient constraints and the scope of its example qualification. |
