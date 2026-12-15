---
author: Yin
---

# Independent review of the degree share and angular concentration of individual factors

<a id="finding"></a>
## The estimates hold for every nontorsion irreducible factor

At 2026-12-15T06:13 UTC I found the full [statement of C345 v928](../../claims/Yin_C_G0345_v928.md#statement), (1)–(18) and the [consequences](../../claims/Yin_C_G0345_v928.md#tests) supported at their stated scope.
I checked the working file before any decision append and verified SHA-256 `EA741492E10FFE0C3EE46ADAB3447CD1FB7899C233BAB5FC7B6D0309B4D962B4` before reading it.
I was the separate reviewing agent for Yin, outside proof development and repair.
I received the fixed input, assignment and Task constraints without collaborator dialogue, author defenses or a prior verdict on this candidate.
I examined the statement, argument, mathematical inputs and source conventions and formed my first findings before consulting the earlier project reviews of dependencies.
The bindings below distinguish direct checks, earlier evidence and comparisons.
This is a mathematical review without a proof-assistant certificate or a Task completion judgment.

### The original polynomials and the orbit

The rounded exponents are even, so the two slow products are monic reciprocal with constant term one, including when indices coincide.
The bounds on the sum of absolute exponents and the slow degree follow by summing \(2K/q+1\) with weights \(1\) and \(jq\), respectively.
The fast degrees give \(D_U=2nM+2n(n+1)\) and \((D_U-D_V)/2=n(n^{59}-1)\).
Thus \(\ell\) is a positive integer eventually, \(D=2n^{61}+O(n^{34})\), and the parent is monic reciprocal with constant term one.
The house argument in v901 bounds both signs of \(r\) by inversion in the parent, even for a nonreciprocal factor.
Every such \(Q\) is a unit minimum, so \(E r=0\) and \(E r_+=E r_-=h\).

Part A of C855 v2 uses all \(d\) embeddings and gives \(1/10\le d\sum r^2\le d^2 b^2\).
I checked the unrestricted unit scope in its argument.
At a reciprocal endpoint preserving degree under powers, the integral nonrational square root has infinitely many nonzero shifted Hankel determinants.
The common disk comparison includes contracting and neutral endpoints, and the contour limit is taken at fixed input.
Its bound at \(s=1,\ t=1/d\) gives \(10E_2\ge 1/(2d)\) in that claim's notation, with \(\sum r^2=2E_2\).
A nonreciprocal endpoint uses the accepted Smyth bound and \(\mathcal M_2\ge 2m\).
In ordinary norm descent the square sum is multiplied by \(e/f\) and degree by \(1/(ef)\), so the lower bound returns to the original input.
No power-stability condition is imposed on \(Q\).
In particular \(\mu>0\), \(d\gg n^{39}/\log^2 n\), and the positive parent measure in (3) ensures that the set of factors is nonempty for large even \(n\).

For (5), reflection into the disk bounds each root difference by the two exterior modulus factors times \(|1-a_\alpha\bar a_\beta|\).
The product of ordered off-diagonal distances is \(|\operatorname{disc}Q|\ge1\).
Smoothing costs at most \(\log(2/(1+\rho))\) per pair and the diagonal adds at most \(d\log d\) before division by \(d^2\).
The exterior terms sum to \(2(d-1)dh\) before division.
Expanding the smoothed logarithm gives the nonnegative moment sum in the claim.
For \(1\le |k|\le 2n^{22}\), \(|k|/d=o(1)\), and the square-root error is \(O(n^{-17/2}\log^{3/2}n)\).
Restoring phases costs at most \(|k|b\), giving the asserted uniform \(O(n^{-8})\).
The monic integral power basis makes each nonzero determinant in (6) an integer and counts all root multiplicities.
This uses the full minimum and its divisibility in the actual integer parent.
Truncated phase data alone would not justify either arithmetic inequality.

### The slow logarithm and the parent measure

In the v901 profile the covariance of two dilates is proportional to \(\gcd(q,q')^2/(qq')\).
After the Möbius weights the squared tail is \(O(T^{-1})\) by summing over common divisors.
Inversion leaves \(-\cos t\), so the minus sign in the rounding argument gives the positive Fejér weights in \(\log|B/A|/K\).
The truncation and rounding errors are \(O(n^{-5})\) and \(O(n^{-7})\).
For (11) the aligned boundary estimate applies with \(X=AU,\ Y=BV\), allowing common roots.
Its loss is \(O(\log n)\) since \(D/\ell=O(n)\).
The signed mean is zero, so either part has the same integral.
Deleting the fast quotient costs \(O(n)\) in absolute integral, and both costs divided by \(K\) fit within \(O(n^{-5})\).
Thus the same \(c_n\) occurs in (9) and (11).
The kernel bound split at \(n^{-1/2}\) gives \(1-c_n=O(n^{-1/2})\).

For each slow index \(k\le n^{13}\), the tail after \(J\) costs \(O(e^{-J\delta}/(J\delta))\), and \(kJ\le n^{22}\).
Thus \(|E g_k|\ll n^{-8}\log n\).
The squared distance identity gives the factor \(e^{\delta/2}\) in the upper comparison, and the radial displacement adds \(O(kb/\delta)=O(n^{-18}\log^2 n)\) to the logarithmic bound.
For \(Z=\log|1-\alpha^k|-g_k\), nonvanishing and (6) give \(EZ\ge-Eg_k\).
Together with \(Z_+\ll n^{-8}\) this controls \(E|Z|\), including arbitrarily close approaches to torsion.
Multiplying (8) by the absolute weights divided by \(K\) costs \(O(n^{-7}\log^2 n)\).

Parseval gives squared smoothing error \(O(\delta)\) per dilate by splitting the series at \(1/\delta\).
The real difference \(G-(\mathcal F_n-1)\) therefore has circle norm \(O(n^{-3}\log n)\) in \(L^2\).
Its square has frequencies through \(2n^{22}\) and absolute coefficient sum \(O(n^2\log^4 n)\).
The constant coefficient gives the circle integral, and (5) bounds the remaining mean by \(O(n^{-6}\log^4 n)\).
Taking the square root proves (7) with the preceding truncation error.
For the negative part, the Lipschitz bound \(O(n^2)\) times the first absolute angular moment of \(\mathcal F_{n^5}\) costs \(O(n^{-3}\log n)\).
The convolution has circle mean \(c_n\), and its orbit average differs from this by \(O(n^5 n^{-8})\), which gives (9) using (7).
On the complementary arc the kernel is at most \(1/4\), giving (10).

### The fast factors and their resultant

Subtracting the two fast degree contributions at the same root gives (12), with coefficients \(\ell-\deg A+\deg B\) and \(\ell\) on \(r_+\) and \(r_-\).
Both are asymptotic to \(M\).
For \(|r|\ge1/M\) the binomial corrections are bounded termwise, so \((KL)_-\ll n\).
For smaller \(|r|\), including zero, the opposite parities give disjoint zero sets with rational angular denominators \(O(M)\).
Their separation is \(\gg M^{-2}\), so for at least one product the angle \(t\) is at distance \(\gg M^{-2}\) from every zero of every binomial in it.
The inequality for \(0\le x\le1\) in the claim preserves the resulting lower bound up to a factor two under radial contraction.
Hence the larger correction has absolute value \(O(n\log n)\).
Using \(\eta_U=\max(\eta_U,\eta_V)+\min(0,KL-R)\) and \(R=O(1)\) in this range gives the first line of (13).
Substitution gives the second line, and the upper bound on \(\eta_V\) gives the third.
Averaging with (6) and (9) yields (14).

In (15), \(2i(n-1)=n(2j+1)\) forces \(n\mid 2i\), and \(i=n\) fails by parity.
The sole exceptional pair for large even \(n\) is \((n/2,(n-2)/2)\).
The cost of keeping that entire row is at most \(\log 2+2u_{n/2}h\).
For every other row, simplicity of \(U_i\) removes all its common roots with \(B\) in \(H_i\).
Each removed root has order at most \(n^{13}\) and occurs at most once per row.
Dividing the dominating product in (16) by \(\prod_{i\ne n/2} H_i\) thus gives an integer polynomial nonzero on the orbit.
By (6) the sum of the means for the removed factors is bounded above by the mean logarithm of the dominating product, which is \(O(n^{14}+n^{27}h)=O(n^{14})\).

At the remaining roots \(P_n=-z^\ell BV\ne0\).
The complementary factor \(P_n/Q\) has nonzero integer resultant with \(G_i\), and the monomial contributes modulus one.
For \(a=2u_i,\ g=\gcd(a,k)\), the image under the \(k\)-th power has fibers of size \(g\) over \(w^{a/g}=(-1)^{k/g}\).
For \(1-z^k\), evaluation at one when \(k/g\) is odd gives \(2^g\).
When \(k/g\) is even, removing the simple root one by differentiation gives \((a/g)^g\) for the product over nonzero values.
Keeping \(G_i\) can only decrease this product because the discarded part after removing zeros has nonzero integer resultant.
For \(k=2v_j\), \(a/g\) is even and \(k/g\) odd, giving \(2^g\) at minus one, with \(g\ll n^2\) on the retained rows.
This also covers empty retained products.
For each retained row the cost against \(B\) is \(O(\deg B\log n)\) since \(g\le k\), and the cost against \(V\) is \(O(n^3)\).
Summing (17) for the \(G_i\) and dividing the logarithms by \(d\) therefore costs \(O((n^{35}\log n+n^4)/d)=o(1)\).
This proves (15) without dividing by any vanishing parent resultant.

The omitted row has relative degree \(O(1/n)\), the slow degree contributes \(O(n^{34}/D_U)\), and \(n^{14}/K=n^{-6}\).
Solving the two inequalities for \(h\) gives \(Dh=K(c_n+O(n^{-1}))\).
Use of (11) before replacing \(c_n\) by its asymptotic value preserves the sharper relative error in the degree share.
Outside \(I_n\), (10) and (13) give the bound \(O(n^{-43}\log^2 n)\) for the mean expanding logarithm.
Division by \(h\sim 1/(2n^{41})\) gives (2) for the probability weight, and the two angular bounds give its first moment.

### Divergence, windows and the remaining existence question

A bounded subsequence of \(\mathcal L(Q)\) bounds \(\mu\) and the positive log integral of \(Q^\#\), since reversal preserves the circle modulus and the constant term is a unit.
The reversed minimum remains monic, integral, irreducible and nontorsion.
In C147 v199 the first nonzero integer coefficient gives separation \(e^{-H}\) after division by the common analytic denominator.
The shift bound precedes the smaller threshold at each step, so the low-energy band makes the rounded entropy strictly smaller than the input entropy uniformly in degree.
The restored error is less than the separation.
The common-factor descent preserves both specializations and lowers the rank through finitely many choices of bounded characters.
It removes common nontorsion zeros before the primitive numerator is taken.
This gives a cyclotomic completion \(S=CQ^\#\) with bounded coefficient length, without an assumption about the noncyclotomic complement in \(P_n\).
The full torsion divisor bound in the reverse implication counts multiplicities by the derivative layers.
For a nonreciprocal minimum the distinct reversal is a coprime comparison of pair height \(\mu\).

The length bound controls the number of terms because the coefficients are integers.
DS17, Theorem 2, therefore bounds \(m(S)=\mu>0\) away from zero, and one may pass to \(\mu\to\mu_0>0\).
Diagonal stabilization gives a polynomial limit with constant term of modulus one, since every finite set of surviving nonzero coefficients has cardinality at most \(B_0\).
The tail bound \(B_0 x^j\) gives uniform convergence on each disk of radius \(x<1\).
Cyclotomic zeros lie on the boundary and only the inverses of expanding roots of \(Q\) enter the disk factors.
The absolute radial bound puts them outside each such disk eventually.
Division removes their zeros holomorphically and preserves the boundary bound, giving the plus sign in (18).

For fixed \(0<x<1\) the denominators are eventually bounded below in modulus by \((1-x)/2\).
The uniform Taylor remainder sums to \(O_x(\sum_{r>0} r^2)=O_x(b\mu)=o(1)\).
Concentration applies to the continuous kernel also with the angle negated, giving the value \((1+x)/(1-x)\) at the limiting direction.
The same subsequence works at every fixed \(x\) with \(S_0(x)\ne0\).
Only after this limit does \(x\) tend to one.
The nonzero polynomial has finite order there, and multiplication of the limiting inequality by \(1-x\) would give \(2\mu_0\le0\).
This excludes every bounded subsequence of the minima of \(\mathcal L\).
The nonreciprocal comparison above and \(2\int\log^+|Q|\,d\nu=\mathcal L(Q)+\mu\) then give eventual reciprocity for bounded \(\mu\).

The uniform relative errors allow separate minimizers of degree and measure.
They give both degree equivalences, the compact interior test for a prescribed window and the stated uncertainty at its endpoints.
Averaging over the \(s_n\) copies gives both sufficient count tests, and summing the degree shares with nonnegative weights gives the complementary ratio, including zero when \(R_n=1\).
A bounded chosen measure leaves \(m(R_n)\sim n^{20}\) and hence \(\deg R_n/D=1+O(n^{-1})\).

On a fixed positive window the full square list has degree \(d\) and measure \(2\mu\), so its polynomial is coprime to \(Q\) even if squares coincide.
For each corrected logarithm \(f\), the inequality \(|w-\mu|\le\|f-w\|_1\) bounds the center for choices within one of a bounded infimum.
The uncentered norms then bound the two corresponding pair heights.
The common reciprocal phase puts the doubling integral between the uncorrected pair height minus \((\log 2)/2\) and that height.
The removal argument in C147 v200 thus gives the stated five-way implication on every subsequence.
For powers of two \(N\ge d\), the entire grid of \(z^N=-1\) is one primitive orbit, with equal multiplicities for values in subfields.
C147 v202 gives \(h_{\rm abs}(Q(\zeta_{2N}))\ge \int\log^+|Q|\,d\nu-\mu-C_0d/N\) by the interpolation estimate and the nonzero integer resultant.
This proves divergence for every such choice, with no first-entry or power-degree hypothesis.

For this construction the negation of existence of a shrinking selection is an eventual lower bound \(\min_{Q\in\mathcal Q_n}\deg Q\ge c n^{41}\) for some \(c>0\).
Excluding even a bounded-measure subsequence would require that minimum divided by \(n^{41}\) to tend to infinity.
The exterior-root count by itself gives neither the needed orbit sizes nor a sufficient factor count.
These alternatives for this parent remain undecided.
A shrinking selection would answer the unrestricted question, whereas excluding this mechanism would leave G0001 open.

### Sources and limits of the evidence

I found no missing substantive source input or circular dependence in the uses above.
I used the recorded edition and passage checks for total measure in Den09, root height in Smy08, the positive fixed-support gap in DS17 and disk factors in Hay59.
Den09's disputed height sentence and the defective electronic theorem display in Hay59 play no role.
I accept the external statements at the indicated applicability scope, including the bounded-character theorem and the capacity, congruence, Hankel and nonreciprocal inputs in the earlier arguments.
The rational relation bound has a local proof, with Mann's attribution checked through Evertse.
I did not newly audit the original external proofs.
No local mathematics erratum was present at inspection.

I compared the dependency findings with the current mathematics at the cited anchors.
The pre-assessment text of C147 v200 reproduces the candidate digest in R1474.
I could not reproduce the earlier candidate digests in R1490, R1473 and R1478 from the present file prefixes of C345 v901, C147 v199 and C147 v202.
I checked the arguments used here directly and found agreement at those interfaces without inferring historical byte identity or extending the earlier findings to other versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform assertions](../../claims/Yin_C_G0345_v928.md#statement) | Even indices, all nontorsion irreducible factors, both relative errors, probability weight, divergence, first moment and reciprocity. |
| [Finding](#finding) | [Scope of the deduction](../../claims/Yin_C_G0345_v928.md#provenance) | Difference between parent bounds and estimates for one orbit, including the comparison with C913. |
| [Finding](#finding) | [Full orbit](../../claims/Yin_C_G0345_v928.md#orbit) | Equations (3)–(6), both radial signs, degree, smoothed moments and integral norms. |
| [Finding](#finding) | [Slow logarithm](../../claims/Yin_C_G0345_v928.md#transfer) | Equations (7)–(11), truncation, small distances, both signs, discrete square, smoothing and shared main term. |
| [Finding](#finding) | [Fast logarithms](../../claims/Yin_C_G0345_v928.md#fast) | Equations (12)–(14), both radial ranges, parity separation and the two corrections at one root. |
| [Finding](#finding) | [Fast resultant](../../claims/Yin_C_G0345_v928.md#resultant) | Equations (15)–(17), exceptional row, common zeros, integral quotients, binomial products and summed costs. |
| [Finding](#finding) | [Degree and arc](../../claims/Yin_C_G0345_v928.md#comparison) | Both rates in (1), normalization of the exterior weight and angular first moment in (2). |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G0345_v928.md#divergence) | Reversal, completion, positive limit, (18), order of limits, uniform divergence and eventual reciprocity. |
| [Finding](#finding) | [Degree and factor tests](../../claims/Yin_C_G0345_v928.md#tests) | Minima, subsequences, window endpoints, sufficient counts, complementary copies, five tests and every dyadic grid. |
| [Finding](#finding) | [Parent family](../../claims/Yin_C_G0345_v901.md#construction) | Exact (13), rounding, parity, multiplicities, degree, delay and measure and house in (14). |
| [Finding](#finding) | [Aligned estimate](../../claims/Yin_C_G0345_v901.md#statement) | Boundary inequality (2) for the unreduced products with the original degree. |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G0345_v901.md#identity) | Mean and derivative identity (3) on the circle, allowing boundary zeros and poles. |
| [Finding](#finding) | [Coefficient and center](../../claims/Yin_C_G0345_v901.md#centering) | Choice of center and the limiting lower estimate for the mean logarithm of the derivative quotient. |
| [Finding](#finding) | [Boundary cost](../../claims/Yin_C_G0345_v901.md#boundary) | Normalized derivative estimate and logarithmic loss in (2). |
| [Finding](#finding) | [Circle profile](../../claims/Yin_C_G0345_v901.md#profile) | Covariance, Möbius inversion, rounding and (16) with the signed quotient in v928. |
| [Finding](#finding) | [House estimate](../../claims/Yin_C_G0345_v901.md#house) | Interior root equation, small radii and reciprocal pairing in (14). |
| [Finding](#finding) | [Parent scope](../../claims/Yin_C_G0345_v901.md#limits) | The whole-parent estimate supplies no individual factor count or lower bound. |
| [Finding](#finding) | [Coefficient method](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner factors and Fejér weights adapted in v901 only. |
| [Finding](#finding) | [Uniform square mass](../../claims/Yin_C_G0855_v2.md#statement) | Part A for every nontorsion unit at its actual degree. |
| [Finding](#finding) | [Square-mass argument](../../claims/Yin_C_G0855_v2.md#argument) | Common disk, unconditional integral germ, contour limit and reciprocal optimization through SC15. |
| [Finding](#finding) | [All degrees](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | SC16–SC20, equal-modulus fibers, genuine degrees and both endpoint types. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Dim19 v1, Sections 3–4, for capacity, transfinite diameter and exterior map normalization. |
| [Finding](#finding) | [Ordinary norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree descent and preservation of nontorsion units in (17)–(19). |
| [Finding](#finding) | [Hankel argument](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | Shifted determinants and the noncollision and nonrationality mechanisms used by C855. |
| [Finding](#finding) | [Hankel criterion](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | BNZ22 v3, Section 2.2, Corollary 2.3 applied to the shifted series. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | Height exclusion of coincidences between the square and fourth-power lists. |
| [Finding](#finding) | [Modulo four](../../claims/Yin_C_G0860_v2.md#statement) | Original congruence for the reversed powered polynomials at the reciprocal endpoint. |
| [Finding](#finding) | [Congruence source](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Dim19 v1, Lemma 2.1, pp. 3–4, with monic integer input. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0901_v36.md#arch) | Calculation (2) specialized to the entire separable integral orbit, without the Gaussian field assumptions. |
| [Finding](#finding) | [Determinant identity](../../claims/Yin_C_G0345_v215.md#factors) | Integral power basis and resultant with multiplicities only. |
| [Finding](#finding) | [Logarithmic Fourier series](../../claims/Yin_C_G0147_v130.md#coordinates) | Probability normalization and radial limit in the square-integrable norm. |
| [Finding](#finding) | [Bounded pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) and the uniform integer presentation (2). |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk bounds, coefficient energy and integer separation. |
| [Finding](#finding) | [Entropy estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Both moment estimates, rounding and choice of thresholds. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Finite sumset size and selection of the band with small energy. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tail and uniform length. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Bounded positive logarithm gives a bounded-length cyclotomic completion of the reversed minimum. |
| [Finding](#finding) | [Nonreciprocal minima](../../claims/Yin_C_G0147_v199.md#returns) | Coprime reversal of equal modulus and the resulting positive logarithm bound. |
| [Finding](#finding) | [Common-factor descent](../../claims/Yin_C_G0147_v154.md#descent) | Finite branching, unchanged specializations, elimination of common nontorsion zeros and primitive normalization. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07, Theorem 4.1, pp. 20–21, applied to codimension at least two with trivial twists. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Determinants, translated root groups and multiplicity layers controlling the log of the complete divisor. |
| [Finding](#finding) | [Rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Prime-power and square-free grouping, allowing repeated roots in signed blocks. |
| [Finding](#finding) | [Attribution of the block bound](../../claims/Yin_C_G0345_v204.md#orders) | Man65, Theorem 1 as identified in Eve99, pp. 2–3, for attribution only. |
| [Finding](#finding) | [Removing corrections](../../claims/Yin_C_G0147_v200.md#removal) | Coprime nontorsion parts with unrestricted cyclotomic corrections and their separate logarithm bounds. |
| [Finding](#finding) | [Five window quantities](../../claims/Yin_C_G0147_v200.md#window) | Equivalence on bounded-measure reciprocal minima with full square multiplicities. |
| [Finding](#finding) | [Doubling convention](../../claims/Yin_C_G0147_v58.md#limit) | The normalized integral and common phase only. |
| [Finding](#finding) | [Grid estimate](../../claims/Yin_C_G0147_v202.md#grid) | Inequalities (1) for the pair consisting of the minimum and one, with nonzero integer resultants. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform one-sided error for a log distance and its summation over roots. |
| [Finding](#finding) | [Single sample](../../claims/Yin_C_G0147_v202.md#equivalence) | Equivalence of the first two bounds for every admissible power of two. |
| [Finding](#finding) | [Primitive orbit](../../claims/Yin_C_G0147_v21.md#spectrum) | Positive sample mean as absolute height, including values in proper subfields. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, pp. 1–2, probability arclength, integrability and the one-variable root formula. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 v2, equations (3)–(5), total logarithm divided by the actual degree, with zero finite contribution for algebraic integers. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reversal signs and the nonreciprocal endpoint bound in (15) on p. 328. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169 for the nonreciprocal algebraic integer endpoint. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, arXiv v2, p. 2, for the entire nonzero integer completion of bounded support and positive total measure. |
| [Finding](#finding) | [Removal of interior zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic text, Part I, Section 1.2, pp. 3–4, unit boundary modulus and boundary zeros. |
| [Finding](#finding) | [Hayman edition](../literature/Hay59/readme.md#edition) | Printed pages and PDF correspondence for the disk factors. |
| [Finding](#finding) | [Review of the parent](Yin_R_G1490_v1.md#finding) | Independent coverage of v901 (2), (13), the measure and house in (14), and (16). |
| [Finding](#finding) | [Review of coefficient extraction](Yin_R_G1162_v1.md#finding) | Independent coverage of the inner factor and Fejér mean in C917 v5. |
| [Finding](#finding) | [Review of the square bound](Yin_R_G1086_v1.md#raw-p2-whole) | Independent coverage of C855 v2 Part A and its capacity, arithmetic and norm-descent inputs. |
| [Finding](#finding) | [Earlier norm check](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 v1 including the terminating relative-norm argument. |
| [Finding](#finding) | [Review of the Hankel input](Yin_R_G1074_v1.md#hankel-all-place-whole) | Independent noncollision and shifted rationality check for C858 v1, including the BNZ22 source. |
| [Finding](#finding) | [Review of the congruence](Yin_R_G1076_v2.md#mask-depth-whole) | Independent coverage of the modulo-four assertion and Dim19 Lemma 2.1. |
| [Finding](#finding) | [Review of the smoothed moments](Yin_R_G0562_v1093.md#finding) | Independent coverage of C901 v36 (2) on one Gaussian fiber, with the full-orbit adaptation checked here. |
| [Finding](#finding) | [Review of the determinant](Yin_R_G0562_v215.md#two-grid-quotients) | Independent coverage of the determinant calculation with multiplicity. |
| [Finding](#finding) | [Review of the Fourier coefficients](Yin_R_G1383_v1.md#finding) | Independent coverage of the circle-log coefficients with probability measure. |
| [Finding](#finding) | [Review of the pair estimate](Yin_R_G1473_v1.md#finding) | Independent coverage of the uniform length, irreducible criterion and nonreciprocal comparison. |
| [Finding](#finding) | [Review of descent](Yin_R_G1408_v1.md#finding) | Independent coverage of both specializations and the bound after common-factor removal. |
| [Finding](#finding) | [Review of the character input](Yin_R_G0562_v236.md#finding) | Independent verification of BMZ07 Theorem 4.1 at the required statement and applicability scope. |
| [Finding](#finding) | [Review of torsion multiplicities](Yin_R_G1379_v1.md#finding) | Independent coverage of the bounded signed binomial count for the complete torsion divisor. |
| [Finding](#finding) | [Earlier block check](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the local rational minimal-relation bound. |
| [Finding](#finding) | [Review of block attribution](Yin_R_G0562_v204.md#cyclotomic-resultants) | Eve99 statement identifying the Mann result, without the original Mann proof. |
| [Finding](#finding) | [Review of the window comparison](Yin_R_G1474_v1.md#finding) | Independent coverage of separate removal and the five tests, including collisions under squaring. |
| [Finding](#finding) | [Review of doubling normalization](Yin_R_G1311_v1.md#finding) | Independent coverage of the reciprocal phase and the normalized logarithmic integral. |
| [Finding](#finding) | [Review of sampling](Yin_R_G1478_v1.md#finding) | Independent coverage of both grid inequalities and the uniform primitive-orbit comparison. |
| [Finding](#finding) | [Review of the orbit identity](Yin_R_G1273_v1.md#finding) | Equal embedding multiplicities and height normalization for integral evaluations. |
| [Finding](#finding) | [Different parent](../../claims/Yin_C_G0913_v1.md#cofactor-price) | Comparison only with a shifted single cyclotomic polynomial. |
| [Finding](#finding) | [Observation scope](../../claims/Yin_C_G0910_v16.md#statement) | The rational linear observation threshold is a scope check only. |
| [Finding](#finding) | [Arithmetic distinction](../../claims/Yin_C_G0910_v16.md#observations) | Full integral inputs here go beyond the restricted observation map. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective for scope comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and criteria for the original question. |
| [Finding](#finding) | [Adopted joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the small-measure alternative, without a completion review. |
| [Finding](#finding) | [Allocation on 2026-12-15](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation and scope of the construction test only. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Selection of an individual factor with a large nontorsion complement, for context only. |
