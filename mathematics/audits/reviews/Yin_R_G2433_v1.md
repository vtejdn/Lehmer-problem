---
author: Yin
---

# Independent review of the five trace values and their applications

<a id="finding"></a>
## Finding on the entire argument

I found the full argument of [C345 v1018](../../claims/Yin_C_G0345_v1018.md#statement) valid, including the two applications.
There are common positive constants for the five open disks and the lower bound, with no degree or coprimality restriction.
For each nonexceptional pair one disk works for **every** complex parameter in it.
The proof gives neither numerical constants nor a gap for arbitrary factors of the products.

At 2026-12-28T05:23 UTC I reviewed the working text with SHA-256 `03908942AAF17503D4D8A6A59760211BEEB81652B2A0E3397652ABE2A1D709D4`, before any assessment decision.
Sheng Yin is the record author.
I was a separate AI reviewer in an isolated context with no role in developing the argument.
I formed and reported my initial conclusions from the fixed text and its mathematical inputs before consulting prior review findings and source evidence.
The end of the excerpt of the auxiliary v905 proof included its own assessment, which concerns the earlier half-plane theorem.
I received no prior verdict on v1018, proposer discussion or defense.
I checked the mathematical comparisons in the opening, leaving draft history, strategy and authorization outside the review.
This finding makes no adoption or Task completion decision.

### Quantifiers and first discrepancy

Failure for radii and thresholds both \(1/i\) supplies one nonexceptional pair at each \(i\) with five simultaneously cheap samples.
All five measures lie in \([0,1/i)\) since the constant terms are one.
The primitive integral gcd divides both rows integrally by Gauss's lemma and its constant term divides one.
Normalizing that term to one preserves \(b\), subtracts a common nonnegative measure and removes every common complex zero.
For the exceptional quotient the polynomial identity gives \(D=uB/z^b\) integral with \(D(0)=1\) and \(A=D(1+z^{2b})\).
Invariance under \(z\mapsto z^b\) gives the asserted measure, including double roots for the endpoints of the real interval.

Changing \(A\) to \(C=A-MB\) preserves the absence of common zeros with \(B\).
In the unit case \(B=MC\) would give the excluded trace, so the first difference has finite order \(J>b\) and integral coefficient of modulus at least one.
In the zero model that modulus is at least two.
Common power substitution multiplies both orders by the same integer and preserves all measures, the coefficient and the exclusion.
This justifies taking \(J\to\infty\) before considering the limiting ratio of orders.

### The two radial estimates

Any three limiting parameters have pairwise positive separation, so the determinants of the corresponding pairs of constant forms stay bounded away from zero.
I checked the fixed-form estimate (A) in v904 for these two coordinates.
In its rescaled contradiction argument every pair yields the same limiting maximum of harmonic parts, since the Green potential errors are small in local \(L^1\) and the matrix norms are bounded.
At each point at least two of the three limits attain the finite maximum, so a pair agrees on an open set and hence throughout the disk.
The maximum for that pair is harmonic, contradicting the normalized mass on the unit disk.
The change from \((A,B)\) to \((C,B)\) and its inverse are uniformly bounded on the unit disk.
Testing the bounded difference of log norms against the Laplacian of a cutoff on the doubled disk costs \(O(1)\), yielding (3) with dilation sixteen.

The Poisson majorant bounds both normalized rows by one, and division by \((z/R_0)^J\) gives the order estimate in (4).
The bound \(|M-t_a|\le4\) makes \(W_a\) nonnegative, with its asserted mean by centered Jensen.
There are eventually no sample zeros through \(7/8\), since even one would cost at least \(\log(8/7)\).
The mass bound through \(3/4\) then bounds the difference of the means at \(3/4\) and \(1/2\) by that mass times \(\log(3/2)\).
Harnack gives the lower factor \(1/5\) for the differences from the harmonic majorant plus \(\log5\).
Inverting two forms therefore bounds the mean at \(3/4\) and the central weighted mass.

The enlarged disks have bounded overlap and each zero they count costs at least \(0.84t\) by Jensen.
This pays for their constant terms as well as their counts, while the layers \(1/4\le Jt\le K\) cost \(O(1+\log K)\).
For \(Jt>K\), the bad disks each use \(\gg t^2Jt\) of an area integral bounded by \(O(t(1+H_0))\), leaving weighted cost \(O((1+H_0)/(Jt))\) per layer.
On the good double disks the Harnack upper factor \(9/7\) suffices for \(W_a\le Jt/8\).
Writing \(g_B=Mg_C+(g_B-Mg_C)\) gives the factor at most five on \(g_C\) and error at most \(8e^{1-0.98Jt}\).
Thus \(C\) is zero-free there and \(\log^+|B/C|\le|B/C-M|\ll e^{-Jt/2}\).
The same cutoff now gives an exponentially small mass per disk.
The geometric sum of the bad costs permits absorption for a fixed large \(K\).
With \(H_0\) bounded, Harnack through \(5/8\) and (4) make \(U-\log|C|\) exponentially small there with \(C\) zero-free.
Jensen at \(5/8\) controls both the weighted integral and the mass through \(1/2\), so the central contribution tends to zero.
For fixed large \(S\), the remaining layers have \(Jt\ge S/4\) eventually, giving the second bound of (2).

### The lift and the order of limits

The rectangle exclusions cost \(O(\mu L^2)\) by the Jensen weight \(1/(JL)\) and angular width \(2L/J\) per visible zero.
The dyadic exclusions cost \(O(S_0^{-1/2})\) by (4).
Three distinct limits give convergent nonsingular normalizing Möbius maps, so Montel applies on each fixed inner rectangle.
Hurwitz at a finite hit of any of the five limiting values forces constancy.
Harnack on the disks of radius \(3s/4\) gives the factor five through radius \(s/2\).
These intervals overlap along the ray, where the error \(2e^{1-\Re w}\) divided by the lower bound for \(|g_C|\) gives (5) at each fixed sufficiently large real point.

Consequently \(Y\) approaches infinity or the regular value \(v+v^{-1}\), excluding a constant in \(E\).
At poles the ratio \((Y-2)/(Y+2)\) extends with value one.
The nonvanishing ratio has a holomorphic square root on the simply connected half-plane, and the two inverse branches near the limiting trace are distinct, including over infinity.
The chosen lift omits all eight vertices since their traces exhaust \(E\).
The identically infinite limit allows the zero lift.
In (6) the multiplier of \(F-m_0\) tends to one or to \(1-v^2\ne0\), so the required ray decay holds in every case.

The spherical discrepancy equals \(|B-MC|/\max(|C|,|B|)\) on the test circle, including at a zero of \(C\).
Removing \(z^J\) before Jensen contributes exactly \(-s\) on restoring it, giving (7).
I checked the meromorphic estimates in v905 at \(n=8\).
Its delay bound uses the eventual ray decay to establish boundedness and then the shifted half-plane boundary estimate to remove the ray-dependent constant.
Thus the error for each fixed \(\beta\) is uniform even when \(S_0>s\).
At most one frequency \(8j\beta=1-\beta\) resonates, and the coefficient bound gives \(K_8\le1.54-1/1.54+4/63<1\).
For the zero and moving models (6) preserves the upper bounds after scaling because both small arguments tend uniformly to zero.
At fixed \(s\) a violation on retained angles would persist along a convergent subsequence by continuity.
For deleted probability \(p\) and a positive upper bound \(B_s\) with slack on the retained set, the log integral is at most \((1-p)\log B_s+p(s+\log2)\).
Taking the input upper limit and then \(S_0\to\infty\) before \(s\to\infty\) contradicts the respective lower bounds \(\log2\) and zero on the iterated lower limits.

In the stationary case the derivative at \(F=v\) of \(F/(1+F^2-vF)\) is \(1-v^2\).
The normalization in \(d_v\) tends to one, so the disk maximum tends after scaling to \(|1-v^2|L(v)\).
The common small-disk bound for the centered coverings makes the transformed denominator uniformly close to one and gives bounded \(D_s\) for large \(s\).
At fixed \(s,\xi>0\) the log comparison is bounded below by \(\log\xi\), allowing replacement by the full uniform phase mean as the discarded probability goes to zero and the compact subarcs exhaust the regular phases.
This uses uniformity before deletion only.
Dominated convergence in \(s\), then monotone convergence of the differences from a constant as \(\xi\downarrow0\), gives the impossible nonnegative lower bound on \(\int\log L\,d\nu\), since \(\int\log|1-v^2|\,d\nu=0\).

For \(\beta=1\) the zero-limit estimate applies to \(F\) itself and transfers to \(G\).
The coefficient identity is \(Y_1-uX=c r^k X(0)z^k+O(z^{k+1})\) with \(k=J-b>0\).
For a unit input in the two-dimensional span, the discarded contribution to the squared norm is at most \(2e^{2s}p\), vanishing in the stated order of limits at fixed \(s\).
The absolute lower entry is at least \(r^kX(0)-\sqrt{1-X(0)^2}\), regardless of variation in \(k,c\).
Here \(r^k\to1\) at fixed \(s\) and \(X(0)\) tends to one in the iterated limit by (2).
The larger singular value therefore has lower limit at least \((1+\sqrt5)/2>1.54\), contrary to the upper bound.

### Records, deletions and rotations

For shrinking strict degree records, bounded degree permits only finitely many polynomials below the measure ceiling by the coefficient bounds.
Strict decrease excludes zero roots and proper factors, and Smyth's threshold gives reciprocity eventually.
If \(L=\mathbb Q(\alpha^n)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), the common modulus over each embedding of \(L\) gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=N_{K/L}\alpha\).
This gives a positive lower-degree competitor even at equality.
Thus every positive power has all \(d\) conjugates distinct, giving \(g\) distinct inverse-pair traces and measure \(j\mu\) for \(P_j\).
Expanding the symmetric Laurent polynomial \(z^{-g}P_j(z)\) in \(1,z^i+z^{-i}\) gives the monic integral \(Q_j\) by the trace recurrence.

The reflected energy estimate uses only the nonzero integral discriminant and the monic unit hypotheses here.
At each fixed frequency its square-root bound and the replacement error \(2\ell j\mu\) are \(o(d)\) whenever \(j\mu=o(d)\).
The normalized sums are bounded by one, so absolute summability permits passage to the limit for each fixed triangular test without an additional logarithmic loss.
Removing the \(o(d)\) radii outside a fixed logarithmic window and allowing two roots per trace gives one absolute positive proportion for the five disks, including the endpoints.
The disk selected by (1) may vary with the rows.
Additivity and nonnegativity on the other fibers give the asserted linear bound, while the exceptional factorization gives \(g m(D)+j\mu\) by inverse pairing and invariance under sign.
The trace lift has \(A(0)=1\) and \(b=n-\deg B_0>0\), so its exceptional quotient descends to the signed monic Chebyshev polynomial after cancellation.

For \(q>j\) with \(q\mu=o(d)\) the exceptional relation would force \(\alpha^{qb}=\pm\alpha^{\pm j}\), impossible for a nontorsion root.
The prescribed value transfers to every embedding, including each inverse pair with nonzero denominator.
The removed quadratics have distinct roots and together give exactly \(P_q\).
Their summed cost is \(q\mu\), so at most \(2q\mu/\eta=o(d)\) of the expensive fibers can lose more than \(\eta/2\).
The total residual bound follows by subtraction.
This gives no bound for arbitrary uncontrolled deletions.

Pairing opposite indices in the rotated product gives integral even coefficients and odd coefficients in \(\sqrt2\,\mathbb Z\).
In the quotient of the two rotated ratios the common factor \(P(iz)/P(-iz)\) cancels, leaving the square in the text even with common factors.
A nontorsion zero or pole survives squaring and rotation preserves torsion, ruling out both \(B=0\) and the exceptional quotient.
At \(\pm\sqrt2\) the fibers are the two rotated products of measure \(2m(P)<\eta\), and reflection identifies the opposite disks, proving (8).
Degree preservation under squaring rules out opposite record roots, so cyclotomic padding leaves the requisite nontorsion divisor and the measure unchanged.
There is no assertion that both remaining regions contain cheap values for the same pair.

### Sources and limits

I found the recorded sources adequate for the uses above.
I checked the retained statements, normalizations and applications without a new audit of the original publications.
The centered form of Hay59 applies after removal of the indicated power, and the boundary zeros have integrable logarithms.
Hun74 applies over the unique factorization domain \(\mathbb Z\), and Smy71 applies to nonzero algebraic integers other than one below the strict multiplicative threshold.
I used the source checks in R1505 for CE11 §3, Theorems 3.1–3.2 with mass \(\Delta/(2\pi)\), ABR01 1.15, 1.20–1.21, 3.4 and p. 123 on disks, and Zal75 §5, p. 816 and Ryzhik, Theorem 8.30, for fixed omitted values and local zero avoidance.
The square root also follows by lifting through the squaring cover of \(\mathbb C^\times\) as in Hat02 §1.3, Proposition 1.33.
I checked the applicable arguments and compared the earlier independent findings at their recorded scopes.
I did not re-audit the many-value theorem used for comparison, unrelated conclusions in the cited materials or the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v1018.md#origin) | Mathematical comparisons and change of denominator, excluding development history. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1018.md#statement) | Absolute constants, independent complex samples, entire disk, orders, exceptions and measure. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0345_v1018.md#model) | Negation, integral cancellation, both models, finite first discrepancy and common powers. |
| [Finding](#finding) | [Area](../../claims/Yin_C_G0345_v1018.md#area) | Both bounds in (2), variable coefficients, (3)–(4), central and dyadic mass. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0345_v1018.md#limit) | Discards, moving omitted values, poles, constants, square root, branch and (5)–(6). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0345_v1018.md#transfer) | Jensen (7), zero, moving and stationary cases, derivative, uniformity and integration. |
| [Finding](#finding) | [Coalescence](../../claims/Yin_C_G0345_v1018.md#coalescing) | Endpoint one, coefficient projection, varying indices and singular value bounds. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0345_v1018.md#records) | Varying powers, trace proportions, full substitution, exceptional maps and specified deletions. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v1018.md#rotations) | Integral rows, rational identity, common factors, alternative (8) and padding. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and root product with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2 (1.2), centered Jensen including circle zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and primitive integral divisibility. |
| [Finding](#finding) | [Earlier models](../../claims/Yin_C_G0345_v906.md#models) | Orders, power substitution and radial scales as method. |
| [Finding](#finding) | [Earlier area estimate](../../claims/Yin_C_G0345_v906.md#area) | Comparison of cutoff, Harnack and absorption arguments. |
| [Finding](#finding) | [Earlier charts](../../claims/Yin_C_G0345_v906.md#charts) | Rectangle exclusions and terminal-ray estimates. |
| [Finding](#finding) | [Earlier transfer](../../claims/Yin_C_G0345_v906.md#transfer) | Spherical discrepancy and successive limits before the trace modification. |
| [Finding](#finding) | [Earlier endpoint](../../claims/Yin_C_G0345_v906.md#coalescing) | Two-coefficient test and Parseval after the change of rows. |
| [Finding](#finding) | [Fixed forms](../../claims/Yin_C_G0345_v904.md#area) | Estimate (A) for two coordinates and three uniformly separated forms. |
| [Finding](#finding) | [Subharmonic means](../../claims/Yin_C_G0345_v904.md#height) | Identity (6) for the continuous logarithmic envelope. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Majorization and normalization after real dilation. |
| [Finding](#finding) | [Half-plane tests](../../claims/Yin_C_G0345_v905.md#test) | Three meromorphic estimates at order eight and fixed limiting ratio. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0345_v905.md#cover) | Normalization, cusp bounds and numerical margin for the derivative. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0345_v905.md#coefficients) | Bound (5) on the possible resonant coefficient. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0345_v905.md#decay) | Ray-independent bounds (6)–(7) and lower frequencies. |
| [Finding](#finding) | [Moving lift](../../claims/Yin_C_G0345_v905.md#moving) | Zero and interior cases, resonance and uniformity. |
| [Finding](#finding) | [Stationary lift](../../claims/Yin_C_G0345_v905.md#stationary) | Centered covering, uniform disk estimate and negative logarithmic mean. |
| [Finding](#finding) | [R1504](Yin_R_G1504_v1.md#finding) | Earlier review of the covering and half-plane estimates, including the corrected comparison locator. |
| [Finding](#finding) | [R1505](Yin_R_G1505_v1.md#finding) | Classical source evidence, fixed-form and half-plane uniformity, order of limits. |
| [Finding](#finding) | [Many values](../../claims/Yin_C_G0345_v991.md#statement) | Comparison only for coprime normalized generators, sufficiently many distinct roots and three exceptional forms. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), finiteness, reciprocal units and norm descent. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the strict threshold on the tail of the sequence. |
| [Finding](#finding) | [Power fields](../../claims/Yin_C_G0345_v1010.md#images) | Degree preservation and distinct powered conjugates only. |
| [Finding](#finding) | [Power identity](../../claims/Yin_C_G0933_v35.md#statement) | Reciprocal products, integral traces and total measure of each power. |
| [Finding](#finding) | [Distinct traces](../../claims/Yin_C_G0933_v8.md#powers) | Inverse pairing and the integral Laurent expansion only. |
| [Finding](#finding) | [Angular sums](../../claims/Yin_C_G0345_v108.md#phases) | Reflected estimate (3), phase replacement and fixed triangular tests. |
| [Finding](#finding) | [Four rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Integral parity construction and rational cancellation identity. |
