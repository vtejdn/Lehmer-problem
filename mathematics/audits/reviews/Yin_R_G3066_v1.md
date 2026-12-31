---
author: Yin
---

# Exceptional roots in integral finite free products near four

## Finding

I found no unresolved mathematical gap in (1)–(4) or in the full argument of [C1011 v9](../../claims/Yin_C_G1011_v9.md#statement).
For two nonscalar inputs with both rank fractions bounded below by a fixed positive constant and integral output, bounding the number of distinct roots of either input gives the uniform separation in (1).
The arithmetic conclusion (4) uses its own boundedness, mean and variance assumptions and allows any fixed positive integer of concentration.
The upper estimate (23) remains open for general moving exceptions.
This intermediate review makes no Task determination.

At 2026-12-31T07:28 UTC I reviewed the entire working file `Yin_C_G1011_v9.md` for Sheng Yin as a separate Codex agent in a fresh isolated context.
Its whole-file SHA-256 was `42791CB56E3A91AFA5E70E6683A60CBD27901818457D1463BF22B98A718C9E3A`.
I took no part in developing or repairing the proof.
The delegation supplied the fixed target, the mathematical scope and prior adoption metadata for other results.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review evidence, source passages and construction context.
I used no development dialogue, author defense, other working candidate or private guidance.

### Bounds and bounded exceptional counts

The permutation average gives the stated coefficient at every index by uniform sampling of an image subset.
If a whole list vanishes, the product is \(X^n\).
Otherwise the real pencil in v4 allows both replacements by \(-T\) in the averaging argument.
At the averaged largest root the value after these replacements is nonnegative by monotonicity.
Dividing by \(T^2\) gives the sign of the mixed coefficient, and restoring the original pair subtracts its product with one quarter of the squared difference.
The variance decrease gives convergence to the common mean on the chosen sublist.
The product of the positive entries of each integral list is at least one, so (5) bounds both maxima at the prescribed ranks.
Consequently \(c_n\max b_i\le4+o(1)\), which justifies division for each fixed \(X>4\) before monotone convergence in (6).
For \(c=1\) and \(a_*>1\) the arcsine component would give a divergent integral at four.

For a bounded number of distinct roots the monic squarefree part is integral by primitivity and has bounded coefficients.
The determinant bound in C1003 v4 gives the same finiteness on any fixed interval of length below four.
With fixed \(b\)-values and bounded \(k\), removing the guaranteed conjugate groups of multiplicities \((v_\beta-k)_+\) leaves an integral quotient of degree at most \(k\) times the number of possible entries in the second list.
Its bounded roots give only finitely many possible quotients, so the possible maxima cannot approach four strictly from above.

For fixed exceptions, expanding the selected labels gives (7) even for \(i<k\).
For \(k\ge2\) and \(0\le t<k\), each \(C_i(t)\) has leading coefficient \(e_k(d)\ne0\) as a polynomial in \(i\).
For fixed \(i\ge j_0\), reducing modulo each \(n-t\) bounds the valuation of \(\gcd((n)_k,c^{i-k}C_i(n))\) by the sum of the valuations of the fixed nonzero \(c^{i-k}C_i(t)\) at every prime.
This gives the common divisor \(D_n\gg n^k\) of the stated \(B_i\).
The truncation controls the logarithmic derivative through degree \(2m-2\), so descending column operations give \(m-j_0\) factors of \(D_n\).
Choosing \(k(m-j_0)>m\) forces the determinant to vanish.
Positive weights and interpolation then bound the number of distinct positive roots by \(m-1\), with at most one additional value zero.

For \(k=1\), the interval bound covers \(c\ge2\), and at \(c=1\) a zero exception gives the integral derivative \(Q'/n\) after removing \(X\).
The upper bound on the roots of \(Q\) meets v5 at order one.
For a positive exception above one, monic division of \(F/Q\) at infinity gives the integer moments with weight \(d_1x\).
On the selected atoms the contribution to \(d_1\int xW\,d\nu\) is below \(1/2\), and the omitted mass contributes less than \(16d_1/(32d_1)\).
Vanishing of this integer forces \(xW^2=0\) almost everywhere in the limit.
The nonnegative integer for \(xW^2\) therefore vanishes eventually on the finite lists, even if some entries exceed four.
This gives a fixed finite set on every tested subsequence.

### Translated minors

For \(p>4k\) in (8) the one relevant numerator factor is \(n-t_p\).
All indices \(t_p<i\le J<p\) have exactly the same binomial valuation \(e_p\).
The total loss through \(4k\), divided by \(k\log N\), is \(O(1/\log k+1/\log N)\).
If the fraction in (4) tends to zero, the proposed \(L\) tends to infinity, is \(o(k)\), and makes the weighted exceptional count \(o(Lk\log N)\).

I expanded (9) first in the number \(i\) of selected \(b\)-entries and then in \(w\).
For \(i\le t_p\) the factor \(n-t_p\) survives in the translation binomial.
For \(t_p<i\le J\) coefficientwise integrality gives \(p^{e_p}\mid B_i\) whenever \(p\nmid A_i\).
Each remaining index contributes one outer product, including its zero columns for \(j<i\).
Multilinearity therefore gives \(v_p(\Delta)\ge e_p(L-h_p)_+\) for every nonzero full minor, with no restriction on the valuations at those exceptional indices.
Summing gives (10).

The pigeonhole approximation of \(\mu\) controls the mean of the translated list by \(O(N^{-1/4})\) on the \(w\)-circle.
At radius \(N^{-3/4}\) both the summed linear real part and the quadratic bound are \(O(n/N)\).
Coefficient extraction gives the two exponents in (11), with \(3J/4\le27k/32\) and total row cost \(O(L^2\log N)\).
The factorial and exponential factors contribute \(o(Lk\log N)\).
For any nonzero full minor the resulting upper bound with constant \(27/32\) contradicts the lower bound with constant one.

### The scaled derivative and the moving zero

For the centered roots the expansion of the logarithmic derivative at \(T\) has zero linear correction and error \(O(nV/T^3)\).
Here \(T\to\infty\), \(\alpha>0\), and the logarithmic derivative crosses \(1/\alpha\) at \(T\) to the right of all roots.
The \(n-J\) applications of MSS15 (18) preserve the real-root and leading-coefficient hypotheses, including repeated zeros.
Both \(JT/n\) and \(V/T\) equal \(\sigma\), so reflection gives a common compact interval for the scaled roots.

In (12) the ratio at index \(i-m\) is \((J-i+m)_m/(n-i+m)_m\) before the shift.
Conjugation on each fixed truncation sends \(D_z/J\) to \(D_z/J+U\).
The denominators in (13) converge to the identity there.
The second power sum is \(nV\) and the higher terms vanish by \(J/(nV)\to0\), including when \(V\to0\).
The resulting equation for \(U_\infty\) gives \(G^2-xG+1=0\) with the stated Cauchy transform sign.
Continuation on the upper half-plane and \(|G|^2\le |x||G|+1\) preclude the \(w/s\) growth of the negative imaginary part at an atom of mass \(w\).

A row relation gives a nonzero polynomial in \(n-\Theta\) since the binomial polynomials have distinct degrees.
Translation contributes the factor \(u^j\) in (9).
Differentiation sends the missing degrees to \(0,\ldots,J-k\), and intertwines the operators on each monomial.
The falling factorial basis change and the scaling in (14) are invertible.
In particular the required vanishing order is \(J-k+1\), asymptotic to \(J/9\).

For \(H=h/g\) the labeled reciprocal products give \(\exp(O_K(L))\) on compact sets off the interval, including infinity.
On the reciprocal disk all \(R_r\) stay within \(1/3\) of one by interlacing.
Evaluation at \(-\sigma/\mu\) recovers each \(c_r\), and the boundary lower bound on \(|\mu w+\sigma|\) bounds the next supremum by a fixed multiple of the current one.
The normalization thus gives \(\exp(-O(L))\) as a lower bound for the initial supremum and excludes an identically zero \(h\).
The annulus argument propagates exponential smallness in \(J\) between disks of radius \(r\) whose centers are at most \(r\) apart, using the bound \(\exp(o(J))\) on the disk of radius \(4r\).
A compact path in the domain requires only finitely many such steps at a sufficiently small fixed radius.
The coordinate change near infinity preserves an open disk for the last steps.

If \(y_0\) escapes, division at \(1/y_0\) gives the factor \(2^{-(J-k+1)}\) on a disk containing a fixed neighborhood of zero in that coordinate.
For \(y_0\to y_*\in\mathbb R\), the unit disk bound on \(h\) is uniform before choosing \(\tau\).
On the displaced disk the distances to \(y_0\) are at most \(3\tau\), and the distances to real roots are at least \(\tau\).
Atomlessness puts at most \(\eta J\) roots near \(y_*\) for fixed \(\eta<1/10\).
The remaining distances have a positive lower bound independent of small \(\tau\).
Thus \(J^{-1}\log|H|\le C_\eta+(1/10-\eta)\log\tau\) there.
Fixing a sufficiently small \(\tau\) yields the same contradiction.
Full row rank now completes (4).

### Exceptional indices in the modular zero count

After passage to limiting multiplicity ratios, the remaining positive exceptions number \(e=o(k)\).
Zero entries contribute no factor.
For \(t_p\ge k-e\) the entire \(p^{e_p}\) occurs in the numerator of \(\binom{n-k+e}{e}\) with unit denominator.
Even counting \(J\) possible zeros per discarded prime gives \(o(k^2\log N)\), since \((e/k)\log(k/e)\to0\) for positive \(e\).
The discarded set is empty for \(e=0\).

For every other prime the exponent of \(1+cz\) reduces to \(p+t_p-k\) through degree \(J<p\).
Even a collision with the entire residual polynomial leaves its order below \(p\) by \(t_p<k-e\).
Every retained order is at least a fixed positive multiple of \(k\) and is less than \(p\).
The residual coefficients admit the same reduction by division at constant term one.
The bounds \(p-k\le d_0\le p+t_p\) put \(J\) inside the invertible range of (15) and give \(-p<i-s-d_0<0\) at each required step.
A vanishing state would leave at most \(t_p+s\) occupied residues of \(U\), contradicting its order at \(-1/c\).

For fixed offsets the step range starts at \(i-e\ge t_p+s\) and ends at \(i+B\le J\).
Clearing every step before evaluation preserves the identities even at singular integer indices outside this interval.
A singular polynomial row matrix would give a relation of degree \(O_{s,B}(e+1)=o(k)\) on all integer indices.
The highest power of the Euler operator then has a nonzero falling factorial at every retained root, forcing its leading polynomial to vanish at all of them.
The distinct positive evaluation points give an invertible matrix of the prescribed powers after column signs and denominator clearing.
For each fixed \(B\) only finitely many determinants need survive reduction.
For each offset set the nonzero row determinant bounds the number of qualifying starts by its degree because the tested indices are distinct modulo \(p\).
Summing over the fixed offset sets gives \(O_{s,B}(e+1)\) exceptional blocks.
The end losses are \(O_s(e+B+1)\), and the other blocks have at most \(s-1\) zeros each.
Taking \(k\to\infty\) before \(B\to\infty\) gives the uniform estimate needed for (23) in this case.
A subsequence with a vanishing proportion outside any fixed set is therefore impossible under (4).

### A bounded alphabet in the second list

Fixing the positive alphabet of \(b\) along a subsequence gives an integral \(D\) by conjugacy.
The first exclusion forces the number of distinct \(a_i\) to diverge.
In (16) each selected centered pair contributes \(-S/(n-1)\) times the remaining mean factors.
For \(h\ge3\), a nonzero partition term has \(1\le j\le\lfloor h/2\rfloor\) blocks and size \(O_M((nV)^j/n^h)=O_M(V/n^2)\).
The pairwise difference identity gives the required coefficient bounds even with vanishing variance.
Only \(r\le M\) enters each truncation, so the elementary symmetric factors cost a fixed power of \(k\).

The integral series \(R\) allows successive inversion at a nonzero integer linear coefficient.
If that coefficient vanishes, \(h_2=-\sum d_i^2/2<0\) and the two-label mean gives \(q=\mu^2-V/(n-1)\) bounded away from zero.
The positive branch gives constant terms \(h_2(\mu+\sqrt q)\) and \(2h_2\mu\) bounded away from zero for the scaled divided difference and derivative.
At fixed order the rational heights grow at most polynomially in \(k\), and the conjugate product gives the same inverse-power lower bound for a nonzero combination in the quadratic case.
Dividing (16) by the scaled divided difference costs at most one extra order.
Replacing it by the scaled derivative costs \(O_M(k^C V^2/n^2)\), absorbed in (17) since \(V\) is bounded.

In (18) the polynomial \(D^2T\) contributes no negative coefficient.
The logarithmic derivative has real poles with positive multiplicities.
After cancellation at the poles of \(T\), the remaining finite residues are \(m_\omega D(\xi)^2S(\xi)/T'(\xi)\le0\).
Their sum gives the coefficient at infinity even when a polynomial part remains.
Unbounded distinct counts force an irreducible factor of growing degree.
The discriminant bound applied to the finitely many forbidden neighborhoods leaves two distinct roots in one complementary interval.
Reciprocation about \(c\) and Rolle's theorem give a derivative zero in a compact set avoiding the forbidden values.
The appropriate exterior branch of \(T_\infty\) yields \(\xi\ne0\) away from every zero of \(D\), including those whose proportions tend to zero.
Uniform convergence there gives nearby solutions with bounded \(|T'|\), and the pairwise formula gives \(S(\xi_n)\gg V\).
This proves (19) with no cancellation.
On a subsequence of superpolynomial growth, (18) would give a nonzero fixed integral combination of size \(O(k^C V/n)\), contradicting the inverse-power bound.

Now \(n\) and \(v\) have polynomial growth in \(k\), and \((n-v)/k\to\infty\) follows from the variance bound.
In (7) the factor \(c^{i-k}\) is a unit at the tested primes even for \(i<k\).
Unless \(p\mid e_k(d)\), the degree \(k\) polynomial forces the support of the \(B_i\) into at most \(k\) residue classes.
Removing the full \(p\)-blocks of the chosen root preserves each occupied residue class by injectivity.
The residual multiplicity in \([k,p-1]\) then contradicts the support bound, proving (20).

For separated frequencies the normalized limiting weight is the integral of \(x^{-1}(1-x^{-1})\) on the fixed window.
Failure of separation gives a bounded combination after division by \(k\) on a subsequence.
The positive limiting ratio and \((n-v)/k\to\infty\) force \(0<a_0/b_0<1\).
The single frequency \(n/b_0\) qualifies and the strip of width \(1/(b_0x)\) keeps the second phase strictly between \(1/x\) and one for sufficiently large fixed \(A\).
Both regions have null boundaries.
The strip alone contributes \(\log(B/A)/b_0\) in the limit.
Taking \(B\) large after fixing the subsequence contradicts any bounded normalized weight.
By (20) the nonzero integer \(e_k(d)\) would have to contain all those primes despite its log modulus being \(O(k)\).
This excludes a bounded second alphabet.

### Two concentrations and the endpoint

Only disjoint exceptional sets contribute to (21) after division and evaluation.
The remaining product is a nonzero integer of size at most \(C^{k+l}\), with arbitrary signs of the differences.
For comparable diverging counts the two length \(s\) numerator intervals are disjoint and have joint diameter below each prime \(p>h+s\).
The uncancelled denominator has logarithm at least \((1-o(1))s\log(n/s)\), whose ratio to \(k+l\) tends to infinity.

Bounded degree gives finitely many integral outputs in the bounded interval.
For growing degree v4 applies after ordering the ranks and removing the power of \(X\).
The integer of concentration can be fixed on a subsequence by boundedness.
Nonscalarity gives \(k\ge1\) and the bounded case gives \(k\to\infty\).
Suppose either alphabet is bounded along this subsequence.
Any further subsequence with \(nV/k\to\infty\) violates the arithmetic exclusions.
Hence \(nV=O(k)\) and \(V\to0\).
The positive mean bound and exact conjugate masses give a subsequential point mass at a positive integer \(d\) with \(l=o(n)\) exceptions there.
Cauchy–Schwarz on the \(l\) differences and their nonzero integral product give (22) and \(l=O(k)\).
The bounded and comparable cases leave \(l=o(k)\).
Applying (22) to the first list now permits the reversed arithmetic exclusion.
This proves divergence of both distinct counts, hence (1) by contradiction for fixed \(\delta,D\).
Concentration at \(c\ge2\) confines the other list to an interval of length below four and is therefore excluded on any subsequence above four.

Ordering by exceptions at one gives \(k=o(n)\), and a subsequence with \(k/l\) bounded below would again be comparable.
A bounded subsequence of \(nV/k\) would force \(O(k)\) exceptions at a positive integer which must be one, contradicting \(k=o(l)\).
Both maxima have lower limit at least four by interval finiteness.
Equation (6) yields (3) and pure atomicity.
Without mass at zero the limiting mean is at least one, so the tangent at one and strict convexity force the point mass there.
Exact multiplicities give \(l=o(n)\) and (5) bounds both maxima from above.
With only zero and \(\beta>0\) as atoms, conjugacy forces \(\beta\) integral, finiteness excludes four, and (3) gives \(\gamma\le(4-\beta)/(3\beta)\).

The exceptional three meets a two with probability \(r/n\), giving the final root \(2+4r/n\).
The choices \(r=s,s+1\) give four and \(4+4/n\), respectively.
For \(n>4\) the latter is nonintegral.
The lift has a double unit root at either endpoint and one exterior root per \(x>4\), counted with multiplicity.
The terms \(Z^j(1+Z)^{2(n-j)}\) recover the coefficients triangularly, so a clearing scalar is integral and its \(\log|u|\) cost is at least \(\log 2\) in the perturbed example.
The unscaled exterior sum there is \(\operatorname{arcosh}(1+2/n)\to0\).
For the input on zero and one the factor \(X^k\) leaves exactly the normalized derivative in v6.
The conclusions concern whole integral products and lifts.
They leave open (23) for general moving exceptions, including the possibility \(k=o(l)\) with \(l=o(n)\) at the level of the limiting laws.
They supply no gap for a separately extracted integral factor or for the unrestricted contract.

### Input and source scope

I checked the selected decisions of C1003 v4 and v5 and C1011 v1, v2, v4, v5 and v6.
I inspected the arguments at the cited anchors, using the existing findings for the concentration theorem, the derivative theorems and the prime distribution at their fixed scopes.
I checked the hypotheses in each new use and the changes of range in the modular argument.
I did not repeat the full proofs of those earlier theorems.

I checked the local source records for the multiplication convention, primitive products, the Cauchy transform and the Mahler formula.
I also read the retained MSS15 arXiv v2 pages 10 and 22 and Sha23 pages 69 and 88.
I accept the stated derivative inequality, identity theorem and maximum principle at the uses above.
The disks, annuli and upper half-plane are connected, and the functions used for maxima extend to the required boundary circles.
The Haar normalization comes from Den09, and the centered Jensen calculation with boundary zeros comes from Hay59.
I did not independently audit the original source proofs.

One attribution remains to be checked separately.
The inequality at radii \(r,2r,4r\) is the equally spaced case in logarithmic radius of Hadamard's three-circles theorem.
The cited Sha23 corollary supplies the maximum principle.
On the annulus the integer powers used in the candidate are holomorphic even for negative exponents, and rational approximation of the balancing exponent gives the geometric mean bound.
This proves the needed case locally.
A separate source locator for the three-circles statement remains unverified within the assigned passages.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1011 v9 origin](../../claims/Yin_C_G1011_v9.md#origin) | I checked the construction context and the scope of the test. |
| [Finding](#finding) | [C1011 v9 statement](../../claims/Yin_C_G1011_v9.md#statement) | I checked all quantifiers and hypotheses of (1)–(4) and both exceptional root exclusions. |
| [Finding](#finding) | [C1011 v9 inputs](../../claims/Yin_C_G1011_v9.md#inputs) | I checked (5), finiteness, pair averaging, the limit in (6) and loss of the arcsine component. |
| [Finding](#finding) | [C1011 v9 bounded](../../claims/Yin_C_G1011_v9.md#bounded) | I checked (7), the common divisor, the moment determinant and both one-exception cases. |
| [Finding](#finding) | [C1011 v9 matrix](../../claims/Yin_C_G1011_v9.md#matrix) | I checked (8)–(11), the exceptional outer products, prime powers and circle estimates. |
| [Finding](#finding) | [C1011 v9 derivative](../../claims/Yin_C_G1011_v9.md#derivative) | I checked centering, the scale, (12)–(13) and atomlessness for every limit. |
| [Finding](#finding) | [C1011 v9 rank](../../claims/Yin_C_G1011_v9.md#rank) | I checked (14), the reciprocal recursion and both limits of the varying real zero. |
| [Finding](#finding) | [C1011 v9 zeros](../../claims/Yin_C_G1011_v9.md#zeros) | I checked the discarded weight, reduction, (15), singular steps and uniform block count. |
| [Finding](#finding) | [C1011 v9 sampling](../../claims/Yin_C_G1011_v9.md#sampling) | I checked the exact pair term and the variance factor in the remainder of (16). |
| [Finding](#finding) | [C1011 v9 inverse](../../claims/Yin_C_G1011_v9.md#inverse) | I checked both inverse branches, coefficient heights and the shifted division in (17). |
| [Finding](#finding) | [C1011 v9 poles](../../claims/Yin_C_G1011_v9.md#poles) | I checked (18)–(19), the residue signs, forbidden values and polynomial growth. |
| [Finding](#finding) | [C1011 v9 primes](../../claims/Yin_C_G1011_v9.md#primes) | I checked (20), the multiplicity after removing full blocks and both frequency regimes. |
| [Finding](#finding) | [C1011 v9 two](../../claims/Yin_C_G1011_v9.md#two) | I checked (21) and the denominator for comparable divergent counts. |
| [Finding](#finding) | [C1011 v9 finish](../../claims/Yin_C_G1011_v9.md#finish) | I checked (22), reversal of the two inputs, separation and the limiting laws. |
| [Finding](#finding) | [C1011 v9 example](../../claims/Yin_C_G1011_v9.md#example) | I checked equality, the changed root and the nonintegral coefficient. |
| [Finding](#finding) | [C1011 v9 limits](../../claims/Yin_C_G1011_v9.md#limits) | I checked the whole lift, clearing cost, derivative specialization and the scope of (23). |
| [Finding](#finding) | [C1003 v4 edge](../../claims/Yin_C_G1003_v4.md#edge) | I used the Vandermonde bound for the integral squarefree part. |
| [Finding](#finding) | [C1003 v4 large](../../claims/Yin_C_G1003_v4.md#large) | I used the elementary prime count and the factorial floor bound. |
| [Finding](#finding) | [C1003 v5 support](../../claims/Yin_C_G1003_v5.md#support) | I checked the simultaneous approximation argument with the additional weight \(x\). |
| [Finding](#finding) | [C1011 v1 lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked the quadratic factors and triangular recovery for the full degree. |
| [Finding](#finding) | [C1011 v2 reduction](../../claims/Yin_C_G1011_v2.md#reduction) | I checked common reduction and the exact multiplicity bound on residue classes. |
| [Finding](#finding) | [C1011 v2 recurrence](../../claims/Yin_C_G1011_v2.md#recurrence) | I checked the two extreme coefficients and the changed interval of invertibility. |
| [Finding](#finding) | [C1011 v2 shifts](../../claims/Yin_C_G1011_v2.md#shifts) | I checked cleared row identities at every integer and the minor degree bound. |
| [Finding](#finding) | [C1011 v2 leading](../../claims/Yin_C_G1011_v2.md#leading) | I checked the lowest local power and invertibility for every fixed offset set. |
| [Finding](#finding) | [C1011 v4 statement](../../claims/Yin_C_G1011_v4.md#statement) | I used (2) with the smaller rank first and the full output integral. |
| [Finding](#finding) | [C1011 v4 bounds](../../claims/Yin_C_G1011_v4.md#bounds) | I checked real specialization, monotonicity and the mean bounds. |
| [Finding](#finding) | [C1011 v4 atoms](../../claims/Yin_C_G1011_v4.md#atoms) | I checked compactness, exact conjugate masses and the discriminant estimate. |
| [Finding](#finding) | [C1011 v4 integral](../../claims/Yin_C_G1011_v4.md#integral) | I used the decomposition in (7) for a bounded integral input law supported on the trace interval. |
| [Finding](#finding) | [C1011 v5 statement](../../claims/Yin_C_G1011_v5.md#statement) | I checked confinement at order one for the exceptional zero. |
| [Finding](#finding) | [C1011 v6 statement](../../claims/Yin_C_G1011_v6.md#statement) | I checked the normalized derivative formula and the sublinear order range from two onwards. |
| [Finding](#finding) | [C1011 v6 distribution](../../claims/Yin_C_G1011_v6.md#distribution) | I checked (7) on fixed windows for two frequencies and for the single real frequency. |
| [Finding](#finding) | [MSS15 edition record](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the record of the inspected arXiv edition. |
| [Finding](#finding) | [MSS15 U001 finite free definitions](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.4, equation (4), at dimension \(n\). |
| [Finding](#finding) | [MSS15 U001 rationality divisibility and denominators](../literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | I checked the exact coefficientwise criterion (3). |
| [Finding](#finding) | [MSS15 arXiv v2](../literature/MSS15/readme.md#yin-arxiv-v2) | I verified the selected edition for the derivative inequality. |
| [Finding](#finding) | [MSS15 p. 10](../../literature/pdf/MSS15--arxiv-v2.pdf#page=10) | I checked the polynomial class and the operator in §1.5. |
| [Finding](#finding) | [MSS15 p. 22](../../literature/pdf/MSS15--arxiv-v2.pdf#page=22) | I checked Lemma 4.4, equation (18), at positive parameter. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 for monic rational factors. |
| [Finding](#finding) | [AP16 U001 transforms](../literature/AP16/Yin_U001.md#transforms) | I checked the Cauchy transform convention of arXiv v2, §2.3. |
| [Finding](#finding) | [Sha23 p. 69](../../literature/pdf/Sha23.pdf#page=69) | I checked Theorem 7.16 on the upper half-plane. |
| [Finding](#finding) | [Sha23 polynomials](../literature/Sha23/readme.md#polynomials) | I checked the recorded maximum principle and disk application. |
| [Finding](#finding) | [Sha23 p. 88](../../literature/pdf/Sha23.pdf#page=88) | I checked Corollary 7.52 for the holomorphic functions used in the rank proof. |
| [Finding](#finding) | [Den09 U001 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of arXiv v1. |
| [Finding](#finding) | [Den09 U001 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of circle zeros. |
| [Finding](#finding) | [R3056](Yin_R_G3056_v1.md#finding) | I checked coverage of the v4 concentration conclusion at two positive rank fractions. |
| [Finding](#finding) | [R3057](Yin_R_G3057_v1.md#finding) | I checked coverage of the varying input and integer in v4. |
| [Finding](#finding) | [R3059](Yin_R_G3059_v1.md#finding) | I checked coverage of the order-one conclusion in v5. |
| [Finding](#finding) | [R3054](Yin_R_G3054_v1.md#finding) | I checked the v6 distribution scope and the verified clarifications. |
| [Finding](#finding) | [R3055](Yin_R_G3055_v1.md#finding) | I checked the v6 order range and fixed-window boundary argument. |
| [Finding](#finding) | [S75 construction](../../strategies/Yin_S_G0075.md#mechanism) | I compared the product with the construction after removing zero roots. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted normalization and the boundary of this intermediate result. |
