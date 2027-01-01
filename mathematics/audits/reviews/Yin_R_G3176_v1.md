---
author: Yin
---

# Independent review of the discriminant estimate for returns of small residue order

## Finding

I found no mathematical gap in (1)–(16) of [C387 v4](../../claims/Yin_C_G0387_v4.md#statement) under its stated hypotheses.
The optimized second moment gives the asserted restriction on the support of a positive mean.
The Salem calculation establishes the two asymptotics for norms with full valuations and leaves the contribution from split primes undetermined.

I completed this review for Sheng Yin at 2027-01-01T05:04 UTC as a delegated Codex reviewer in a fresh context with no role in developing the proof.
I checked the whole working file with SHA-256 `E72F064223AC34B9329AB95201940F7F3A7AAB20D5F77EFC20C916E1DCCB10E6`, including its applications and qualifications.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
The preface to C376 v2 mentioned earlier checks and the status of its predecessor.
I used the mathematical statement there and formed my findings before consulting any earlier review findings.
I then checked the relevant decisions, the retained arguments that follow decision tables, the cited source evidence and the applicable parts of earlier findings.
I received no development dialogue or separate defense.
This finding concerns the intermediate claim only.

### Normalization and witnesses

Removing factors of \(X\) preserves the circle integral.
Applying Hay59 (1.2) at radius one to the remaining polynomial cancels the interior root logarithms in its value at zero and retains \(\log|a|\).
Boundary zeros have integrable logarithms and zero correction.
Thus the measure is total and additive with the Haar probability convention of Den09.

The roots are units, and a torsion root would force measure zero by irreducibility.
Transitivity on primes of the splitting field and the degree sum give decomposition group order \(ef\).
The residue map is onto a group of order \(f\), so at \(e=1\) arithmetic Frobenius lifts uniquely and conjugation transports the count.
The pair has two distinct members in characteristic zero even at residue orders one and two.
The stabilizing exponents of the pair are multiples \(tj\) of the first period, with signs \(\sigma^t\).
Reduction gives \(r\mid p^j-\sigma\), and \(p^j-\sigma>0\) divides every \(p^{tj}-\sigma^t\).
Thus the first period minimizes the divisibility requirement, and at \(m=rs\) the least multiplier is \(q/\gcd(q,s)\).
This also checks the endpoint \(q=B\) and the test at \(m=r<T\) for the existence of an unwitnessed return.

### The two moments and the support cutoffs

At a fixed prime of \(L\) the product over all embeddings of \(K\) into \(L\) gives the rational norm up to sign.
With \(v_{\mathfrak P}(p)=1\) its valuation is the sum over labels, including coincident reductions.
For \(p\nmid r\), separability of \(X^r-1\) isolates \(\Phi_r\) on the labels of order \(r\).
Unramifiedness gives at least one per such label, hence finiteness of \(\mathcal I\) from the finitely many nonzero \(D_r\).
No index condition is needed.

At determinant size \(J\), the absolute Vandermonde bound on the circle is \(J^{J/2}\).
Applying the maximum principle to the product and its reversal gives the exterior exponent \(\sum_{h<J}h(J-h)=J(J^2-1)/6\).
For \(r\le T\le J/2\), at least \(J/(4r)\) multiples have weight at least \(J/2\).
All discarded logarithmic norms are nonnegative, so dividing by \(J^2/8\) gives the coefficients \(4\) and \(4/3\) in (7).
Here \(2T/\sqrt\lambda\le J\le3T/\sqrt\lambda\), \(\log J\ll\log d\) and \(\mu\le\lambda\), giving \(O(T\sqrt\lambda)\) uniformly.
Disjoint blocks ending at multiples of \(n\) give \(w_T(n)\le1/n\), with equality at \(n=1\).
Since \(p\nmid r\), the indicators of \(rp^i\mid m\) sum to \(1+v_p(m)\) on multiples of \(r\) and vanish elsewhere.
Their weighted sum is at most \(p/((p-1)r)\), including at two.

Full degree makes each power list simple, and the distinct positive measures \(a\mu\) separate the irreducible minima across exponents.
For \(kd\) roots the squared Vandermonde row bound contributes \(kd\log(kd)+2(kd-1)m(F_k)\), giving exactly (9).
At each unramified prime the \(kN_{p,r}\) labels occupy at most \(r\) residues even when powering lowers the residue order.
Subtracting the diagonal from the sum of squared occupancies costs exactly \(kN_{p,r}\).
Each unordered collision supplies two ordered differences of valuation at least one, and disjoint original order groups cannot charge the same pair twice.
This lower bound remains valid when \(kN_{p,r}<r\).
Summing and dividing by \(k^2\) gives (10), since \((kd-1)(k+1)\mu/k\le d(k+1)\mu\).

The diagonal correction is at most \(T/k\) times the first sum in (7), hence \(O(T^2\sqrt\lambda/k)\).
For \(d\ge4\), \(1\le\sqrt{\log d/\lambda}\le k\le T\le d\) and \(\log d\le k^2\lambda\le4\log d\).
Thus both remaining terms in (10) are \(O(d\log d/k)\), uniformly even at \(\lambda=1/d\) and \(\lambda=1\).
In particular \(T^2/k\asymp d\sqrt{\lambda\log d}\) and \(T/k\asymp\sqrt{d\lambda}\).

Write \(E\le C_0T^2/k\) with an absolute \(C_0>0\).
Using \((\log p)/r\) as the common weight gives \(U\le2\sqrt{EQ}\), and restricting to \(N_{p,r}\ge M\) gives \(U\le2E/M\).
At \(M=4C_0T/(bk)\) the latter part costs at most \(bT/2\), so the remaining support has \(Q\ge b^2 k/(16C_0)\) whenever the premise of (4) holds.
The strict complement \(N_{p,r}<M\) suffices for the stated weak cutoff, also for variable \(b\).
If \(M\le1\) the premise is impossible.
These upper estimates allow every return with the specified weight.
For the restricted count one may first remove every pair having no label with \(q>B\) by (1).
For fixed \(b\) and \(\lambda\to0\), the necessary support in (11) grows faster than \(\sqrt{\log d}\) and its multiplicity cutoff is \(o(\sqrt d)\).
After division by \(T\sqrt\lambda\), the respective bounds for small \(Q\) and large \(N_{p,r}\) are \(O(\sqrt{Q/(\lambda k)})\) and \(O(\sqrt d/M)\).
This verifies both smaller-scale conclusions independently of the choice of subsets.

### The Salem family and exceptional orders

In C162 v3 write \(W\) for the construction parameter to distinguish it from the present \(T\).
The lcm bounds give \(\log d=O(W^5)\) for either degree choice, so \(Y\le W\) for the prescribed small \(c\).
At \(p\le W\) every nonzero residue of degree at most \(6W^2+12\) has order dividing \(d\), and \(p^3\mid d\) leaves a zero of \(X^d-1\) even after cancellation of \(H\).
Thus \(S\) takes value one there.
The repeated-root test has degree at most six and constant term \(-1\), excluding multiple roots and making inertia trivial on the splitting field.

The six-term numerator has degree \(d+4\), and the quotient formula gives monicity, reciprocity, constant one and coefficient moduli at most one.
On the circle \(|g|=|f|>0\), so the strict perturbation \(X^nf-\tau g\) for \(0<\tau<1\) has \(n+2\) interior roots and one exterior root.
Continuity bounds the exterior count at the limit, and the signs at each fixed \(x\in(1,\theta)\) and at \(\theta\) give convergence from below.
For a torsion root \(\zeta\) of order \(u\), the exponents \(2,u/2+2,u/2+1\) are coprime to \(u\) in the respective cases of odd \(u\), twice an odd integer and \(4\mid u\).
Writing \(G=g/f\), the conjugate \(\xi\zeta^h\) forces \(G(\xi\zeta^h)=\xi G(\zeta)^h\) since \(n\) is odd.
Clearing denominators gives degree at most \(6h\le12\), and \(G(z)=-1+z+O(z^2)\) distinguishes the two sides by a constant or linear term.
Reduction at two therefore excludes a cyclotomic factor of \(S\).
The unit constant terms force the exterior and interior roots into the same factor, and any remaining integral monic factor with all roots on the circle would be cyclotomic.
Transporting one conjugate to the sole exterior root rules out equality of like powers of distinct conjugates.
These checks give all the required hypotheses and \(\mu=m(F)\to\log\theta\).

In C147 v11 the inputs are length six, \(M=T\), \(A=2\) and \(\epsilon=1/2\), since \(d+4\le T^2\) eventually.
For the small-value argument Hab18 applies to fixed coefficient sublists on compact cubes, with rational angle heights at most \(T\).
The algebraic locus permits descent to a proper subsum, including exact zeros, and the two-term zero set is finite or empty.
A denominator \(t\) from a nonzero exponent difference \(h\) forces the order to divide \(t|h|\le T^3\).
Thus \(O(T^{1/16})\) exceptional tuples cost \(O(T^{1/8})\) orders by the divisor bound.

For the sampling argument take frequency cutoff \(\lfloor T^\rho\rfloor\) with \(\rho=1/256\).
Zero frequency relations match exactly, and summing the normalized Ramanujan bound for each nonzero frequency costs \(T^{o(1)}\) since all frequencies have polynomial size.
The union bound at error \(T^{-1/8}\) costs \(T^{6\rho+1/8+o(1)}\) orders.
At truncation \(t_0=T^{-\rho/3}\) the two Fejér comparison errors are bounded by \(O((T^{-2\rho/3}+T^{6\rho-1/8})\log T)\).
The six imaginary frequencies and a Fourier coefficient of modulus one give circle sublevel mass \(O(v^{1/5})\) by BS13.
Integrating this bound up to \(t_0\) controls the continuous tail, and the surviving pointwise lower bound \(T^{-C}\) costs only \(O(\log T)\) times the sampled sublevel mass.
Hence a uniform power saving survives with at most \(O(T^{1/2})\) exceptional orders for each polynomial, including composite orders.

For \(r\ge4\) there is no primitive zero of \(F\).
Integrality and the bound \(6^{\varphi(r)}\) give \(O(1)\) error per exceptional order after division by \(r\), while all other errors total \(O(T^{1-\delta})\) for some \(\delta>0\).
For a zero of \(H\) of order \(t\mid r\), differentiation cancels just \(\Phi_t\) and leaves magnitude \(r/|\Phi_t'(\xi)|\).
For \(t\nmid r\) the full product has magnitude at most two.
Grouping conjugates makes each nonzero retained product integral in absolute value, including the group of the two primitive cube roots.
This bounds the resultant with \(H\) between one and \(O(r^4)\), at total cost \(O(\log^2 T)\).
At \(r=1,2,3\) one uses \(S\) directly, giving total cost \(O(\log(d+1))\).
The absolute resultant convention therefore gives (12).

### Removing prime contributions

For \(p\nmid s\) the only cyclotomic indices supported by an order-\(s\) label are \(sp^i\).
Factoring successive powers gives the initial valuation and then its successive differences.
With ramification index \(e\) and residue degree \(f\) at a root-field prime, its \(ef\) embeddings each contribute the integral ideal valuation divided by \(e\).
The total is \(f\) times that ideal valuation.
Consequently \(p\nmid r\) selects all primitive ideal contributions at \(r\), even if the rational prime has occurred at other orders.

For \(p\le Y\) the C162 calculation at power \(p\) uses the linear coefficient \(\xi p(-1)^{p-1}\) in \(\xi G(z)^p-G(\xi z^p)\).
It is nonzero modulo \(p^2\) for each required sign.
After dividing the cleared polynomial by \(p\), its degree is at most \(6p\), below every root residue degree.
Here \(f\) and \(g\) have no common root since \(f+g=-X(X+1)\) and \(f(0)=f(-1)=-1\).
Thus \(f(\beta)\) is a unit, and \(H(\xi\beta^p)\) and every nonmatching root factor are units by the residue-degree exclusion and squarefreeness.
The depth of the cleared polynomial at \(\beta\) is therefore the depth of the unique matched difference.
Raising the matching units to \(s\) preserves the difference valuation because \(p\nmid s\).
Subtracting \(\beta^{ps}-1\) of depth at least two leaves depth one for \(\gamma^s-1\) and, at two with \(s\) odd, also for \(\gamma^s+1\).
Frobenius permutes all these labels.
Thus the first squaring has depth two exactly, and each later increment is one by the strict binomial threshold.
For odd small primes the strict inequality holds from the start.
Squarefree reduction permits the bound \(d/x+(x-1)/2\le\sqrt{2d}\) with \(x=\lceil\sqrt{2d}\rceil\) on the sum of counts divided by order.
Summing the geometric weights costs at most a factor two, proving (13) since \(Y\log Y=o(\sqrt{\log d})\).

For every prime the derivative identity has right side of degree at most six with constant \(-n\) and linear coefficient \(-1\) when \(p\mid n\).
Multiplicity \(a\) forces divisibility by the corresponding linear factor to power at least \(a-1\), even if differentiation kills the leading local term.
Thus the multiplicity in \(\bar S\) is at most seven and \(N_{p,s}\le7s\).
A local minimum of degree \(ef\) over a residue orbit of length \(h\mid f\) contributes multiplicity \(ef/h\ge e\) to each residue.
This bounds the ramification index of each individual root field by seven.
Eventually \(p>Y\) gives \(1/e>1/(p-1)\), so only the initial depth can vary and all higher increments equal one.
For layer \(i\ge1\) the weight and the count of \(s<T/p^i\) together give at most \(7T/p^{2i}\) before multiplication by \(\log p\).
The resulting tail \(\sum_{p>Y}\log p/(p^2-1)\) tends to zero.
The two removed sets of contributions are disjoint, and the triangle inequality with (12) proves both parts of (5).

### Constants, comparisons and limits

The triangular mean uses \(w_T(r)\le1/r\), so both replacements in (5) cost \(o(T)\).
The divisor sum of \(\varphi\) gives \(\sum_{m<T}(T-m)m/\binom T2=(T+1)/3\).
Removing \(1/r\) on the specified interval costs at most \(T\), giving \(o(T^2)\).
Summing the Möbius expansion of \(\varphi\) gives main coefficient \(1/(2\zeta(2))=3/\pi^2\) and error \(O(T\log T)\), including endpoint rounding.
The interval factor \(1/4-1/9=5/36\) gives \(5\log\theta/(12\pi^2)\), as claimed.

At an unramified prime, each return contributes at least \(1+v_p(m)\) since initial depth is at least one and the binomial tie at two can only increase the lower bound.
This proves the first inequality in (15) with each root counted once.
The determinant at size \(T\) before discarding factors gives the second after division by \(\binom T2\).
The Salem mean divided by \(T\) tends to \((\log\theta)/3<1/2\) since \(1<\theta<2\).
Its limiting measure is strictly positive, so this test of the general hypotheses leaves the shrinking record case open.

Complete splitting and \(p\nmid\operatorname{disc}P\) imply \(p-1\ge d\), \(j=1\) and \(\sigma=1\).
Since \(BT/d=O(d^{-1/6}\sqrt{\log d})\), eventually no \(\ell m\) in the allowed range can be divisible by \(p-1\).
At \(m=r\) the weight is at least \(1/(T-1)\) since \(r\le T/2\) and \(v_p(r)=0\).
The full weight is at most \(2/r<6/T\) because \(r>T/3\).
This gives (16) with the stated endpoints.
On the Salem family these primes exceed \(Y\) eventually and their label counts are bounded by the primitive norm valuations.
The larger sum in (6) allows all splitting types and excess depth, so it supplies no lower bound for (16).
The Ope26ah comparison assumes the split-prime and diagram data.

For the conditional record reduction, measure at most \(\log 2\) bounds the degree-\(j\) coefficients by \(2\binom ji\), giving attainment in bounded degree.
Strict decreases towards zero exclude removable zero roots and reducible minima by additivity.
The root product bounds the moduli of the leading and nonzero constant coefficients by \(\exp(\mu)<2\), so both moduli equal one.
After making the polynomial monic, Smy71 applies below \(\log\theta\) and gives reciprocity.
For \(E'=\mathbb Q(\alpha^a)\subsetneq K\), the extensions of each embedding of \(E'\) give a common modulus for \(\alpha\).
Thus the unit \(\gamma=N_{K/E'}\alpha\) has total measure \(\mu/[E':\mathbb Q(\gamma)]>0\) in smaller degree, contradicting strict decrease.
This gives the required full-degree tail.
Since \(d\log T/(T(T-1))\to1/2\), the proposed threshold forces \(\mu\ge3\eta-o(1)\).
Already (7)–(8) give \(U(\mathcal I)/T\to0\) on such a sequence, and the proof supplies no positive lower bound there.

### Source scope

I found the cited evidence adequate for these uses.
I used the local source inspections for the stated editions and checked the hypotheses against the actual substitutions.
R1255 records the Dub01 attribution on printed page 283, and R1263 records the moving-exponent source checks.
I rechecked the local deductions and accepted the external statements at their recorded scope without reopening the original publications or independently auditing their proofs.
The Ope26ah overview serves only to compare assumptions.
The review makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0387_v4.md#origin) | The three earlier counts give context for the choice of labels. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0387_v4.md#statement) | The hypotheses and both counting conventions support (1)–(6). |
| [Finding](#finding) | [Witness](../../claims/Yin_C_G0387_v4.md#witness) | The first pair period attains the least multiplier. |
| [Finding](#finding) | [Exact orders](../../claims/Yin_C_G0387_v4.md#orders) | Both (7) and (8) retain the original embeddings. |
| [Finding](#finding) | [Power collisions](../../claims/Yin_C_G0387_v4.md#powers) | The diagonal correction in (10) fits the optimized bound. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0387_v4.md#support) | The heavy part and both sparse regimes obey the stated estimates. |
| [Finding](#finding) | [Salem norms](../../claims/Yin_C_G0387_v4.md#salem) | The exceptional orders and removal of the fixed factor preserve (12). |
| [Finding](#finding) | [Primitive ideals](../../claims/Yin_C_G0387_v4.md#primitive) | The small primes and higher layers give the disjoint errors in (13)–(14). |
| [Finding](#finding) | [Weighted windows](../../claims/Yin_C_G0387_v4.md#means) | Both changes of weight in (6) preserve the required error scales. |
| [Finding](#finding) | [Lower-bound test](../../claims/Yin_C_G0387_v4.md#scope) | The two tests in (15)–(16) leave the lower bound open. |
| [Finding](#finding) | [C387 v3 test](../../claims/Yin_C_G0387_v3.md#scope) | The parameter choices and threshold match the earlier test. |
| [Finding](#finding) | [C387 v3 returns](../../claims/Yin_C_G0387_v3.md#returns) | The count requires the return separately from (10) and includes each label once. |
| [Finding](#finding) | [C387 v3 determinant](../../claims/Yin_C_G0387_v3.md#norms) | The determinant applies at common power one. |
| [Finding](#finding) | [C904 v57](../../claims/Yin_C_G0904_v57.md#statement) | The comparison concerns a single power and its local blocks. |
| [Finding](#finding) | [C901 v262](../../claims/Yin_C_G0901_v262.md#sum) | The comparison concerns local contributions to one global discriminant. |
| [Finding](#finding) | [C345 v735](../../claims/Yin_C_G0345_v735.md#local) | The comparison concerns disjoint residue counts for trace components. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The probability integral uses natural logarithms in arXiv v1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The deduction retains the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) supplies the centered formula with the stated boundary convention. |
| [Finding](#finding) | [C933 v5](../../claims/Yin_C_G0933_v5.md#orbits) | Transitivity and the degree sum give the required stabilizer order. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED apply to the value groups and residue lifts used here. |
| [Finding](#finding) | [C265 v1 layers](../../claims/Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Equations (2)–(3) retain repeated labels and primitive ideal multiplicities. |
| [Finding](#finding) | [C265 v1 increments](../../claims/Yin_C_G0265_v1.md#old-layer-exception-threshold) | Equations (4)–(5) account for equality at the binomial threshold. |
| [Finding](#finding) | [C256 v1](../../claims/Yin_C_G0256_v1.md#finite-exact-local-cyclic-table) | The depth sums in C265 use all original labels. |
| [Finding](#finding) | [C147 v6](../../claims/Yin_C_G0147_v6.md#harmonic) | The complete determinant and its harmonic truncation give the two bounds used here. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | The finding records Dub01 §3, printed page 283, and the full weight before truncation. |
| [Finding](#finding) | [C376 v2 divisibility](../../claims/Yin_C_G0376_v2.md#automatic-lift-average-capacity) | The indicator identity remains valid with triangular weights. |
| [Finding](#finding) | [C376 v2 capacity](../../claims/Yin_C_G0376_v2.md#good-prime-short-order-capacity) | The primes in (13) meet the squarefree hypothesis of (3). |
| [Finding](#finding) | [C147 v279](../../claims/Yin_C_G0147_v279.md#transfer) | Positive measure separates the full-degree minima. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 (33) applies to the monic product by the squared row bound. |
| [Finding](#finding) | [C162 v3 family](../../claims/Yin_C_G0162_v3.md#statement) | The degrees and prime range tend to infinity with the stated measure limit. |
| [Finding](#finding) | [C162 v3 construction](../../claims/Yin_C_G0162_v3.md#choice) | Both admissible degrees give (3), residue avoidance and squarefreeness. |
| [Finding](#finding) | [C162 v3 irreducibility](../../claims/Yin_C_G0162_v3.md#salem) | The exterior limit and torsion exclusion give the required irreducibility and power degrees. |
| [Finding](#finding) | [C162 v3 valuations](../../claims/Yin_C_G0162_v3.md#unit-depth) | The first displacement has depth one for both allowed signs at two. |
| [Finding](#finding) | [R387 v4](Yin_R_G0387_v4.md#salem-local-review) | The recorded inspection covers the precise family and local sign calculation. |
| [Finding](#finding) | [Hir06](../literature/Hir06/Yin_U001.md#hir06-u001) | The comparison identifies the Salem–Boyd construction used in C162. |
| [Finding](#finding) | [C147 v11 estimate](../../claims/Yin_C_G0147_v11.md#orders) | The exceptional set in (1) may depend on the input polynomial. |
| [Finding](#finding) | [C147 v11 small values](../../claims/Yin_C_G0147_v11.md#small) | Fixed-list descent bounds exceptional composite orders as well. |
| [Finding](#finding) | [C147 v11 sampling](../../claims/Yin_C_G0147_v11.md#sampling) | The union bound and both logarithmic errors admit a common power saving. |
| [Finding](#finding) | [R1263](Yin_R_G1263_v1.md#finding) | The recorded evidence covers the moving input and its source interfaces. |
| [Finding](#finding) | [Hab18](../literature/Hab18/Yin_U001.md#hab18-u001) | The preprint inputs are Theorems 2 and 8 and the subsum argument of §8. |
| [Finding](#finding) | [Hab18 counting](../literature/Hab18/Yin_U001.md#counting) | The rational vectors have degree one and the required height bound. |
| [Finding](#finding) | [Hab18 distance](../literature/Hab18/Yin_U001.md#lojasiewicz) | The modulus is real and definable on each fixed compact cube. |
| [Finding](#finding) | [Hab18 subsums](../literature/Hab18/Yin_U001.md#subsum) | The algebraic locus permits descent to a proper subsum. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 applies to six imaginary frequencies on one period. |
| [Finding](#finding) | [C147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | The Ramanujan divisor expansion gives the frequency sum used here. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | The monic product formula preserves absolute resultants under interchange. |
| [Finding](#finding) | [C901 v260](../../claims/Yin_C_G0901_v260.md#discriminant) | The multiplicity per residue in each local minimum bounds the ramification index. |
| [Finding](#finding) | [C147 v13](../../claims/Yin_C_G0147_v13.md#prefix) | The totient sum has sufficient precision at both endpoints. |
| [Finding](#finding) | [Ope26ah](../literature/Ope26ah/readme.md#specialization) | The comparison in VII.B, Theorem 1.1, presupposes split primes and diagrams. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | The strict minima cover all integer competitors and force full power degrees. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on printed page 169 applies to the record tail. |
| [Finding](#finding) | [Smy71 source scope](../literature/Smy71/Yin_U001.md#smy71-u001) | The qualification at the constant-function endpoint leaves this use intact. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The relative norm in (17)–(19) counts each embedding with its full multiplicity. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | The cited self-review covers the norm descent. |
