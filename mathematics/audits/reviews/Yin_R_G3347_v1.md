---
author: Yin
---

# Independent review of the signed comparison for simultaneous powers

## Finding

I found no mathematical gap in the full [C1031 v1 argument](../../claims/Yin_C_G1031_v1.md#statement) under its explicit rational hypothesis.
The two coordinate tests give the stated kernel bounds, and the estimates for the signed powers hold with the stated restrictions on weights, orders and primes.
The local identity (16) holds independently of that hypothesis.
The comparison leaves both alternatives for unrestricted total logarithmic Mahler measure open.

At 2027-01-01T14:36 UTC I completed this review as an isolated Codex reviewer for Sheng Yin.
I had no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1031_v1.md` with SHA-256 `EA04DBB4D48A27F8038317986905E5EFD97C4C96B05E95506DE6C10B21070619`.
I formed my initial findings from the mathematical text and the relevant mathematical arguments of its inputs before consulting their decisions, source inspections and prior findings.
I received no development dialogue or defense.
The earlier findings below concern the fixed inputs only.
This review makes no Task decision.

### Which comparisons are assumed

I checked the public 14 December 2026 edition of Ope26w on pp. 1, 7–12 and 17–18 at the passages used here, including the displayed signs and coefficients on the rendered p. 9.
The negative reflection sign requires agreement under every complex conjugation.
The difference sum uses each unordered pair once with coefficient \(-\epsilon_{IJ}/2\), the reflected integral uses the full square with coefficient \(\eta/4\), and the height inequality multiplies their sum by \(1/2\).
I accept the stated local ring properties at the scope of Ope26w-U001 and checked the pivot operations against Lemma 2.2 and (2.5)–(2.7).
The global proof of Theorem 2.1 through Parts II–IV remains outside the verified scope.
I take only the two stated rational cases as hypotheses, with the printed signs.
All further comparisons of gains for the algebraic marks follow from local calculations and the bounds on the forms.

For a rational-valued step function of zero \(dR\)-mean, clearing denominators preserves equal mass on the two rational lines.
Both have height zero and attain the allowed half mass.
Each column sees only its own requests.
Division cancels every earlier factor at the same slot, while the interaction with a different slot costs \(p^{-\max(i,j)}\log p\) after weighting.
Consequently twice the net gain is \(2C^0(f_+)+2C^0(f_-)-C^0(|f|)=C^0(f)\).
The mark sign product equals \(\epsilon\) and its negative equals \(\eta\), giving \(C(f)-D_+(f)\) after undoing the squared scaling.
For the second comparison each line has mass \(R_1\) and the marked column has the negative shift at the weighted place.
Its extra cost in the pivot sum is \(-w_v B/2\), since \(z\,dR=dB\).
Taking total weight \(R_1\) therefore gives exactly (10), including the negative reflection.

### Reciprocal intervals and contacts

With \(s=1/z\), the positive measures become \(ds\) for \(dR\) and \(ds/s\) for \(dB\).
The factors \(st\) from inverting the denominators cancel both logarithmic densities.
The kernels become \(1/|s-t|\) and \(1/(s+t)\) against area.
The latter gives a nonnegative quadratic form by integrating the squared real Laplace transform, with absolute convergence on the fixed compact support.
This justifies dropping it in (9).

In twice the difference form a cell \([c,d']\) of length \(r\) has diagonal integral \(r(H_0(d'/c)-\Gamma_0)\).
Expanding the product as half the sum of squares less half the squared difference subtracts half the outside kernel integral from each cell coefficient.
That integral at \(s\) is \(\log((s-l)(h-s)/((s-c)(d'-s)))\).
The two internal logarithms integrate to \(2r(\log r-1)\) together, leaving (11) with coefficient \(1/2\) on the ordered triangle.
The rational midpoint approximants have exact zero integral on each interval.
Beyond distance \(1/M\) their squared differences divided by distance are bounded by a constant times distance.
Closer pairs crossing a boundary cost \(O(M^{-2})\) in total because each adjacent square has kernel integral \(2\log 2/M\).
The endpoint logarithms and the touching cross rectangles are integrable.
Bounded convergence applies to the reflection and to the finitely many prime powers for each fixed profile before any sequence limit.

The linear function has mean zero and mean square one.
After symmetrizing, the \(\log s\) term has nonpositive covariance with \(q^2\).
The endpoint change is \(12/9-12/4+2=1/3\), and the difference term adds \(6\int_{x<y}(y-x)\,dx\,dy=1\) on the unit triangle.
Halving gives the cost \(2/3\) per unit of squared order and reciprocal length.
For distinct intervals reversing the left coordinate supplies the minus sign in the product.
On \(y=rx\) the Jacobian gives the increasing concave weight \(x/(D+(a'+b'r)x)\), constant almost everywhere at zero gap.
The linear factor has nonpositive weighted mean and its square has weighted mean at most \(1/3\) by symmetrizing the weight about \(1/2\).
Their convex combination in (12) proves the required comparison on each triangle.

On \(m=p^k n\) the normalized coordinates coincide even with a nontrivial gap in the slot indices.
Every other overlap can replace \(1\) by at worst \(-3\) in the normalized product.
This proves (2) with the full \(4C_{\rm mis}\) loss, including any unmatched self-overlaps.
The ratio bound \(1+1/N\) separates distinct indices whenever the smaller is at most \(N\).
For all indices through \(N\ge2\) disjointness allows \(N/(N-1)\), leaving only \(m=N,\ p^k n=N+1\) as a possible unmatched overlap.
Equality of endpoint ratios gives zero overlap measure even at \(N=2\).
Summing \(\log p\) over the prime powers dividing \(N+1\) gives (13) since \(R_N'/R_1=1/(N\sum_{n\le N}1/n)\) at order one.

### Records, signs and common columns

Den09 gives the Haar normalization.
Removing zero roots and using the centered Jensen formula of Hay59 gives the root sum with \(\log|c|\), multiplicities and integrable boundary zeros.
The height in BGH21 and Smy08 divides the primitive total logarithm by degree.
I checked the record argument with these conventions.
Coefficient bounds at measure at most \(\log 2\) give fixed-degree finiteness.
Strict decrease excludes removable zero roots and proper positive-measure factors, while the two extreme coefficients have modulus one below that ceiling.
The strict Smy71 threshold applies eventually since \(e^\mu\) tends to one and the root is neither zero nor one.
Reciprocity pairs inverses without fixed points.

For \(K=\mathbb Q(\alpha)\), \(L'=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L'}\alpha\), extensions of one embedding of \(L'\) all have the same modulus on \(\alpha\).
The positive logarithms thus give \(\mu=[L':\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L'\) contradicts strict minimality even if this multiplier is one.
This works for each positive integer, and signs and inversions preserve the generated field.
Different \(n\) have different positive heights \(n\mu/d\), hence disjoint conjugate orbits.
If every complex conjugation fixed one mark, all conjugates of \(\alpha\) would be real.
The unit gives mean absolute logarithmic radius \(2\mu/d\), so bounding \(|\alpha_i^2-1|\) by \(2|t_i|e^{2|t_i|}\) gives normalized log norm at most \(\log(4\mu/d)+4\mu/d<0\) eventually.
This contradicts the nonzero integer norm.
Thus \(\eta=+1\) even within one interval, each marked line has mass at most \(R_1/d\), and all rational flag masses are separate.
In particular \(C_P\ge C(a)\), and (10) gives the stronger \(D_+(a)-YR_1\) branch of (14).

In (15) the extra cost of imposing other slots is at most \(C_p^0(a)\) by multiplication by one generator per preceding external layer.
The subtraction leaves \(C_p^0(a)/2\), and transporting a slot to zero puts \(p^{-i}\) into the measure and \(p^i\) into the shift.
A primitive row in the flag basis has second coefficient of valuation \(c\).
If \(c>0\) the first is a unit, and if \(c=0\) the second realizes \(-x/2\).
This gives \(m=\min(x,c)-x/2\), attainable at order one and an upper bound per isolated layer by multiplying by \(\xi^j\).
Lemma 2.2 extends the sums to real shifts and gives finite support in the places.
For aligned positive powers at order one and zero weights, every active marked row gives zero on the transported bracket column.
It completes the first column to a basis of determinant one, so successive kernels impose exactly the scalar factors even at ramified places.
At the identity metric the unit product and \(1+|z|^2\ge2|z|\) give \(H\ge b\).
The upper bound alone then yields (3) for all the signs with no restriction on \(N\).

### The two slots and the simple primes

For (16) the first two value readings cost \(0,\kappa\) after weighting.
The remaining basis gives the last outputs \(\theta(\xi_1)\) of valuation \(\kappa\) and \(\partial y\), while the scalar subtraction is \(\kappa\).
Changing the compatible bracket preserves both value readings and hence the truncated minimum.
An arbitrary integral representative at slot zero can change the second reading.
For an unramified coordinate the integral lift from prime-to-\(p\) roots of unity evaluates at slot one to \(\sigma y\).
For \(Z=(U-Z_0)/\xi\) the reduction formula identifies both truncated valuations with \(\min(\nu^\flat(\bar Z),\kappa)\), using the factor \(1/p\) at slot one.
Since \(\nu(p-p^p)=\log p\) also at two, the discrete unramified valuation gives \(\kappa\) precisely at congruence modulo \(p^2\) and zero otherwise.
For a ramified unit the minimum gives exactly \(-j_v(y)\) when \(j_v(y)>0\) and a value in \([0,\kappa]\) at zero charge.
No additivity along longer chains is used.

The inverse pairs give exactly \(g=d/2\) traces.
At an odd prime of discriminant valuation one, multiplication by \(T'\) modulo \(T\) has nullity one after reduction, so the gcd has degree one.
This forces a unique double residue and all other residues simple.
The two colliding traces are a locally invariant pair with squared difference \(p\) times a unit.
Excluding \(p\mid T(2)T(-2)\) makes both reciprocal quadratics separable in the residue field.
Con26e Theorem 9.1 applies in the complete field \(M_0(r)\) since at each residue lift the value has positive valuation and the derivative is a unit.

Writing the lifted root as \(z_0+z_1r\) separates the integer and half-integer valuations in units of \(\log p\).
The involution preserves its residue, and \(1-1/(z\iota z)\) is a unit.
The trace difference therefore forces \(z_1\) to be a unit.
For \(p\nmid n\) the power difference quotient reduces to the unit \(nz^{n-1}\), and sign and inversion preserve the valuation.
This proves (17) for all four roots with \(\delta=(\log p)/2\).
Local invariance groups the embeddings into full places, of total weight \(4/d\) in any allowed \(E\).
Their weighted \(\delta\) is \((\log p)/g\) for each eligible prime at this exponent.

### The shifted quadratic estimate and summation

In the two-evaluation extension, \((pd_1-\langle\pi\rangle^2)/\xi\) is integral by evaluation and a unit by the equal tilt valuations modulo \(p\).
Thus the two regular generators have the stated kernels and the opposite generator evaluates with valuation \(\delta\).
The extension is local since its residue algebra over the base residue field has only one maximal ideal.
The normalized layer row on a free kernel lifts with a unit entry, so clearing that row and multiplying the pivot column by the generator again gives a free kernel.
For opposite signs this operation increases the other pivot by the determinant valuation truncated at \(\delta\).
Both evaluations agree modulo \(2\pi\), proving symmetry and hence interchange.

The common shifts are invertible in the respective thickenings after inverting \(p\).
Uniqueness of the algebraic lifts identifies both specialized rows with the same scalar row.
On writing input coefficients in the basis \(1,D\), the two scalar outputs range independently over the same principal fractional ideal by surjectivity.
At layer \(i\) the matrix in the proof is invertible over \(\mathbb C_p\), so its joint kernel enforces both scalar vanishings for the next layer.
On the first kernel the scalar values are \((-\pi v,v)\) with every \(v\) in the ideal allowed.
The second output acquires the factor \(-2\pi\) in addition to the parameter change.
The pair thus contributes \(2m_i+(2i+1)\delta\), giving \(V'=2V+\delta a_*^2\).

Reading the positive sign first costs at most \(a_*m\).
The proposed negative test column is integral since \(x\ge0\), annihilates the entire positive row and leaves \(T_x'\) times a determinant \(\pm2D\) after division.
It costs \(x/2+\delta\) per layer.
Subtracting the joint correction gives (18), including \(c>0\) and \(a_*=1\).
Continuity is needed only for the original scalar bound.
Interpolating this bound with the single-column bound gives \(b_\lambda=(1+\lambda)/2\) and the deduction \((1-\lambda)\delta a_n(a_n-1)/2\).
Outside the eligible slots the interpolated expression without that deduction dominates \(a_nm\) by \(a_n(1-\lambda)(x-\min(x,c))/2\).
Taking the minimum over exponents after summing eligible places proves (19).
At zero weights, \(\lambda=0\) and \(R_2=R_1+(R_2-R_1)\) give precisely (6).

In (20) the Vandermonde degree \(j(j^2-1)/6\) divided by \(j(j-1)/2\) is \((j+1)/3\).
The first cyclotomic factor has normalized weight one and all remaining finite costs are nonnegative.
Applying this bound to \(\pm\alpha\) costs at most \(2d\omega(h_0)\) for the log product of the two integer norms.
For a fixed \(n\), the other excluded primes cost at most \(\log n\), giving (21) with \(\log N\) even after taking the worst exponent.
C933 v233 (1) applies to these irreducible units and the nonzero integer discriminant bounds its deficit by \(\log d\).
Thus \(\mu^{-1}=O((\log d)^3)\) eventually and (4) gives \(\log N/g=o(1)\).
The proof retains \(S_*\) in (19), avoiding multiplication of this error by unbounded \(X\).
For a squarefree trace discriminant the index square and the possible omitted factor two leave the lower estimate \(2+\log(\pi/4)-o(1)\) from the degree \(g\) Minkowski bound.
This example gives no such estimate for general records.

### Uniform estimates for the flags and metric

Changing variables \(z=nt\) in the truncated minimum gives \(dt/t\) in (22) and the cutoff \(c_n/(nt)\).
If \(k>\theta_\lambda A\), subtracting the diagonal from \(k^2\) leaves at least \(k(k-\theta_\lambda A)\) by the maximum-order bound.
Taking the positive part before integration thus costs at most the ordered distinct-pair sum divided by \(\theta_\lambda A\).
Extending the weight integral to infinity gives the factor \(R(I)\min(c_i/i,c_j/j)\) per pair.
Unimodularity bounds this minimum by \(\nu_v(x_i-x_j)/\min(i,j)\).
The ratio \(x_i/x_j\) is a signed power of nonzero exponent of magnitude at most \(2N\), so (20) bounds the weighted valuation sum by \(\varepsilon\) even with varying flags.
Using \(1/\min(i,j)\le 1/i+1/j\) gives \(2b_\lambda\varepsilon R_1/\theta_\lambda\).
The choices \(1,1/2\) require maximal shares at most \(1/2,1/3\), respectively, with equality allowed.

For \(t\le3\) the mean radial replacement error is \(O(Nh_0)\) by the uniform singular value bounds.
C904 v116 (2) applies with \(W=N\) since \((N+2)h_0\to0\).
The comparison integral has Haar second marginal for every positive integer exponent, also after signing and inversion.
A finite uniform net for the compact family of phase tests makes the error independent of the metric and exponent.
The factorization in (23) uses \(K+c'^2/K=a'+b'\) with \(K>|c'|\).
The centered Jensen formula gives half the logarithm of \(K\) for the mean log norm and \(K\ge2\cosh^2 t\).
Convexity along fixed eigendirections and the positive secant from zero to three extend the lower bound at three to all larger \(t\).

For height \(-s\) one has \(t\ge s+\log\|F\|_2\).
At \(0<s\le1\) the bound at three suffices outside the compact range.
Inside it length at least \(\sqrt5\) gives the first line of (24) by \(\log\cosh t\ge t-\log 2\).
For a coordinate flag the fixed diagonal is \(e^{-2s}\), and monotonicity in the other diagonal gives \(K\ge e^{-2s}+e^{2s}\).
For length \(\sqrt2\) the needed inequality follows from \((1+e^{-2s}/2)^2\ge1+e^{-4s}\).
These errors persist under normalized positive averaging regardless of the orders.

### Stability and the two optimizations

The product formula and the determinant estimate after applying \(L\) give (25) since both finite rows are primitive.
The short flags have determinant a unit or \(\pm(1\pm x_n)\), so (20) gives \(\Delta_F\le\varepsilon\) there.
Distinct rational lines have integral nonzero determinant on primitive representatives.
Thus if a line has height \(-s<0\), every other rational line has height at least \(s\), and stability gives \(W_1-W_2\le R_1\).
Bounding the negative column on that line and using \(m\le x/2\) elsewhere gives \(U_1\le R_1\Delta_F+(s-Y)(W_1-W_2)\).
For \(s\ge Y\), including equality, this is at most \(R_1(H-Y)\).
The stronger branch of (14) then gives \(\mathcal D\ge D_+(a)>0\) without (4).

When \(0<s<Y\), using (22) everywhere costs at most an additional \(sR_1\) from the heights.
Using it only off the negative line leaves the term \((s-\lambda Y)W_1-sW_2\), bounded by \((s-\lambda Y)_+ R_1\) by stability.
This proves both alternatives of (26).
With no negative weighted flag (22) already suffices.
At \(\lambda=1\) in the range \(0<s<Y\), the second alternative and (25) give \(H-U_1/R_1\ge s-o(1)\) for \(s>1\).
For \(s\le1\) use the first alternative for long rows and the second for short rows.
This yields \(b-o(1)\) in every first-layer case left in (5).

Under (7), \(\lambda=1/2\) supplies at least \(X/3\), cancelling the \(X/3\) in the upper bound on \(M\).
For \(1<s<Y\), (25) gives \(H\ge s\), so subtracting \(3(H-s)/4+(s-Y/2)_+\) leaves at least \(s/2\).
For \(0<s<Y\) with \(s\le1\), the long rows again use the first alternative.
For short rows the second alternative suffices if \(s\le Y/2\).
For short rows with \(Y/2<s<Y\) and \(s\le1\), weights \(1/3,2/3\) on the bounds from \(\lambda=1,1/2\) cancel both \(Y/3\) and \(2X/9\) against \(M\le Y/3+2(1+X)/9\).
The remaining lower bound before the uniform error is \(s/3+\log(1+e^{-4s})/2-2/9\).
Its increasing derivative vanishes at \((\log 5)/4\).
Using exact rational arithmetic with the 17 terms and remainder in the candidate gives \(0.00305837<c_0<0.00305839\) and \(0.01324025<b-1/3<0.01324027\).
The errors in (5) and (8) are controlled by the uniform metric error and fixed multiples of \(\omega(2Nh_0)\), with \(2C_{\rm mis}\) kept separately.

For the L467 intervals the divisor sum gives \(\log n\) exactly and sum-integral comparison gives \(\sum_{n\le N}(\log n)/n=(\log N)^2/2+O(1)\).
The factor \(1/(1-e^2)\) adds only \(O(e)\) to the gain in the stated range.
The diagonal has \(H_0((1+e)/(1-e))\ge2\log N-O(1)\).
For fixed \(eN^2\) in the allowed range this gives the raw ratio four and ratio two after the outer half.
C147 v244 uses the separate coefficient-field comparison on a window of ratio at most three.
The present estimates leave the stated restrictions on concentration, unmatched contacts and simple primes in force.

### Source limits

I checked the applicable fixed decisions and the indicated earlier findings at their actual interfaces.
I use the previously reviewed discriminant deficit in (21) without a fresh proof audit of its full induction.
I checked the other local deductions above against their mathematical inputs.
I used the recorded source evidence for the normalization, Jensen formula, reciprocity, unramified lifts and the complete-field Hensel statement.
I found the evidence adequate for these uses at the stated depth.
I did not re-audit the original proofs of those external results or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1031_v1.md#origin) | I checked the proposed comparison with the power chains and the discriminant deficit. |
| [Finding](#finding) | [Conventions](../../claims/Yin_C_G1031_v1.md#input) | I checked (1), the measures, stability and both rational hypotheses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1031_v1.md#statement) | I checked the quantifiers, (2) through (8), the two-slot assertion and the uniform errors. |
| [Finding](#finding) | [Rational marks](../../claims/Yin_C_G1031_v1.md#signs) | I checked the two signs, scalar subtraction and (9) and (10). |
| [Finding](#finding) | [Single interval](../../claims/Yin_C_G1031_v1.md#interval) | I checked (11), the midpoint limits and the cost per squared order. |
| [Finding](#finding) | [Interval pairs](../../claims/Yin_C_G1031_v1.md#pairs) | I checked both triangles in (12), alignment, the mismatch cost and (13). |
| [Finding](#finding) | [Power marks](../../claims/Yin_C_G1031_v1.md#marks) | I checked the orbits, reality obstruction, masses and both branches of (14). |
| [Finding](#finding) | [Slot separation](../../claims/Yin_C_G1031_v1.md#pivots) | I checked (15), compatible saturation and (3). |
| [Finding](#finding) | [Two slots](../../claims/Yin_C_G1031_v1.md#slots) | I checked (16), the bracket choice, the unramified congruence and the ramified charge. |
| [Finding](#finding) | [Simple primes](../../claims/Yin_C_G1031_v1.md#simple) | I checked the four lifts, the signed powers in (17) and the embedding count. |
| [Finding](#finding) | [Shifted quadratic rows](../../claims/Yin_C_G1031_v1.md#quadratic) | I checked both reading orders, interchange and (18) for every order. |
| [Finding](#finding) | [Place sums](../../claims/Yin_C_G1031_v1.md#sum) | I checked (19) through (21), the exact minimum, (6) and the squarefree example. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G1031_v1.md#flags) | I checked the layer integral and the ordered pairs in (22). |
| [Finding](#finding) | [Real metric](../../claims/Yin_C_G1031_v1.md#metric) | I checked (23), convexity for escaping metrics and each length case of (24). |
| [Finding](#finding) | [Negative height](../../claims/Yin_C_G1031_v1.md#stability) | I checked (25), (26), the threshold case and (5). |
| [Finding](#finding) | [Higher orders](../../claims/Yin_C_G1031_v1.md#orders) | I checked (27), both choices of the interpolation parameter and the minimum in (8). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1031_v1.md#limits) | I checked the leading constants and the limits of both comparisons. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for the degree bound in (21) and checked its direction. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), strict decrease, reciprocity and full degree for every power. |
| [Finding](#finding) | [C995 v3 traces](../../claims/Yin_C_G0995_v3.md#statement) | I checked the record assumptions and the inverse pairing. |
| [Finding](#finding) | [C995 v3 embeddings](../../claims/Yin_C_G0995_v3.md#local) | I checked the multiplicities in (3) after enlarging the field. |
| [Finding](#finding) | [C995 v3 collision](../../claims/Yin_C_G0995_v3.md#simple) | I used the residue and quadratic calculation leading to (12). |
| [Finding](#finding) | [C995 v3 example](../../claims/Yin_C_G0995_v3.md#scope) | I checked the squarefree comparison and the omitted prime two. |
| [Finding](#finding) | [C147 v244 forms](../../claims/Yin_C_G0147_v244.md#kernels) | I checked the square completion and the window restriction in (12). |
| [Finding](#finding) | [C147 v244 quadratic argument](../../claims/Yin_C_G0147_v244.md#quadratic) | I checked the two-evaluation calculation in (10) and the extension to positive contact. |
| [Finding](#finding) | [C147 v244 window](../../claims/Yin_C_G0147_v244.md#window) | I compared the profiles and the coefficient-field hypotheses. |
| [Finding](#finding) | [C147 v244 scope](../../claims/Yin_C_G0147_v244.md#scope) | I checked the limits of the earlier exclusion. |
| [Finding](#finding) | [C345 v730](../../claims/Yin_C_G0345_v730.md#statement) | I checked the unit specialization of (1) including multiplicities. |
| [Finding](#finding) | [C345 v730 norm proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the Vandermonde bound and first cyclotomic weight. |
| [Finding](#finding) | [C345 v970](../../claims/Yin_C_G0345_v970.md#selection) | I used only the signature estimate for the trace field. |
| [Finding](#finding) | [C904 v116](../../claims/Yin_C_G0904_v116.md#powers) | I checked (2) for the second marginal over the entire exponent window. |
| [Finding](#finding) | [L467 v1](../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | I checked the aligned power chains and the raw diagonal estimate in subsection 2. |
| [Finding](#finding) | [Ope26w edition](../literature/Ope26w/readme.md#edition) | I identified the public preprint dated 14 December 2026. |
| [Finding](#finding) | [Ope26w definitions](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the local construction, stability and the exact signed statement. |
| [Finding](#finding) | [Ope26w inspection](../literature/Ope26w/Yin_U001.md#audit-scope) | I distinguished the local checks from the conditional global theorem. |
| [Finding](#finding) | [Ope26w lifts](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the evaluation ideal, first-order coefficient and representative ambiguity. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the source of the root sum and the monomial removal. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula for boundary zeros and the zero-free metric factor. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute height and the place weights. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum and the degree divisor. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant convention. |
| [Finding](#finding) | [JT26b v1](../literature/JT26b/Yin_U001.md#comparison) | I checked the integral unramified lifts and the tilt valuation. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | I used Theorem 9.1 at its accepted simple-root statement scope. |
| [Finding](#finding) | [Ope26w p. 1](../../literature/pdf/Ope26w.pdf#page=1) | I checked the derivative convention for a unit. |
| [Finding](#finding) | [Ope26w p. 7](../../literature/pdf/Ope26w.pdf#page=7) | I checked rational flag bases and equality at half mass. |
| [Finding](#finding) | [Ope26w p. 8](../../literature/pdf/Ope26w.pdf#page=8) | I checked the lattice and the weight in (2.1) and (2.2). |
| [Finding](#finding) | [Ope26w p. 9](../../literature/pdf/Ope26w.pdf#page=9) | I checked (2.3), (2.4), subdivision and Theorem 2.1. |
| [Finding](#finding) | [Ope26w p. 10](../../literature/pdf/Ope26w.pdf#page=10) | I checked the reduction formula, algebraic lifts and (2.5) and (2.6). |
| [Finding](#finding) | [Ope26w p. 11](../../literature/pdf/Ope26w.pdf#page=11) | I checked real shifts, finite support and scalar contact counting. |
| [Finding](#finding) | [Ope26w p. 12](../../literature/pdf/Ope26w.pdf#page=12) | I checked the separation estimate (2.7). |
| [Finding](#finding) | [Ope26w p. 17](../../literature/pdf/Ope26w.pdf#page=17) | I checked the determinant and column estimates (3.5) through (3.7). |
| [Finding](#finding) | [Ope26w p. 18](../../literature/pdf/Ope26w.pdf#page=18) | I checked the rational specialization yielding (3.10). |
| [Finding](#finding) | [G0002 v1](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted question only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the primary inspection depth supporting C933 v35. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked strictness and the excluded roots on printed page 169. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm relation in (17) through (19). |
| [Finding](#finding) | [L462 v70](../../ledger/Yin_L_G0462_v70.md#energy) | I checked the damped first frequency used in C904 v116. |
| [Finding](#finding) | [C345 v383](../../claims/Yin_C_G0345_v383.md#subfields) | I checked the lattice and body volumes underlying the signature estimate. |
| [Finding](#finding) | [R2817 v1](Yin_R_G2817_v1.md#finding) | I checked coverage of the uniform constants and the degree cases in C933 v233. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict records in C933 v35. |
| [Finding](#finding) | [R3228 v1](Yin_R_G3228_v1.md#finding) | I checked coverage of the embedding weights and trace collision. |
| [Finding](#finding) | [R3229 v1](Yin_R_G3229_v1.md#finding) | I checked coverage of the ramified pair and squarefree example. |
| [Finding](#finding) | [R2064 v1](Yin_R_G2064_v1.md#finding) | I checked the earlier scope for the quadratic and kernel arguments. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I checked coverage of the complete norm and the auxiliary polynomial. |
| [Finding](#finding) | [R2194 v1](Yin_R_G2194_v1.md#finding) | I checked the volume argument for arbitrary field discriminant. |
| [Finding](#finding) | [R562 v1768](Yin_R_G0562_v1768.md#finding) | I checked the uniform angular estimate and damping parameter. |
