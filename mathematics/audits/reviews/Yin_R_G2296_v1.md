---
author: Yin
---

# Independent review of the two real tails and the inverse Gram cost in C933 v171

## Finding

At 2026-12-27T10:22 UTC I found no mathematical gap in the full [statement and proof of C933 v171](../../claims/Yin_C_G0933_v171.md#statement).
The two window estimates concern the actual quadratic form, and the product estimate controls the minimum of the diagonal contribution alone.
The divergence for the integral prediction block follows from the estimate for two distinct continuations across a short gap.
This intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in the development or repair of this proof.
I received the fixed input, the original question, the requested checks and the main agent's startup and allocation facts.
I checked all 497 lines and 29,464 bytes of `mathematics/claims/Yin_C_G0933_v171.md` with SHA-256 `0FC04AE66F6F97B8731D7AAFD76B3F918742C0A95B942EF9A6C1A9B252C8E2A2`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then checked the applicable input decisions, review findings and bindings, and local literature evidence.
I used no development dialogue, author defense or prior verdict on this candidate.

### Prediction, separation and integral scaling

The hypotheses give distinct nonzero roots in characteristic zero.
A torsion root would force all conjugates to be torsion and give zero measure.
With monicity, the sum of the positive logarithms over all roots is the total natural log measure, including both members of every nonreal conjugate pair.
The rows of \(D_L\) are independent since multiplication by \(P\) is injective.
For real \(H\), the constant term of \(|H|^2 z^{j-i}\) on the circle is \(\sum_t H_{t+i}H_{t+j}\), giving (11) from (1) with the factor \(1/L\) in C933 v166 (22).
The identity \(D_Lv_L=Pv_p\) turns \(L\tau_L\) into the squared length of a projection of \(v_L\).
Its upper bound is \(L\) and its mean is the trace \(p\) by orthogonality.
Also \(K_L>0\), so every nonzero polynomial in this real space has positive cost.

I checked the prediction convention against C345 v989.
The Gram matrix on the positive shifts is positive definite with integer entries, so the normal equations give a unique rational minimizer, including \(D=1\) at \(r=0\).
The Fourier coefficients of \(z^{-d}P^2D\) at \(0,\ldots,r\) are \(c,0,\ldots,0\).
Thus the low block ends at \(d\) and the top degree \(2d+\deg D>d\) forces a nonzero remaining block of degree at most \(d-1\) after shifting down by \(d+r+1\).
Reversing with padding \(d,r,d-1\) for \(A,D,B\) gives \(AA^*-zBB^*=cP^2\), hence the difference \(c|P|^2\) of squared moduli.
Its integral against \(K_L/L\) gives \(pc/L\).
The separation is at least \(r+1\ge p\), which exceeds the bandwidth \(p-1\) of \(K_L\) even at equality.
Consequently the sum of the two costs is \(\int\tau_L|PD|^2\,d\nu\).
Subtracting their difference leaves \(2\mathcal Q_L(B)=dc/L-\int(1-\tau_L)|PD|^2\,d\nu\).
The subtracted integral is positive since \(1-\tau_L\ge0\) has mean \(d/L\) and \(PD\) has only finitely many circle zeros.
This proves both strict bounds in (2), also when \(p=1\).

Any prime dividing all coefficients of \(\kappa D\) divides its constant term \(\kappa\) and would permit a smaller clearing integer.
The disjoint blocks of \(P^2(\kappa D)\) are integral.
Reduction modulo any prime leaves a product of degree at least \(2d\) by monicity, so the low block of degree at most \(d\) cannot account for the entire reduction.
Thus \(\kappa B\) is primitive.
An integer linear combination of its coefficients giving one yields \(\lambda/\kappa\in\mathbb Z\) whenever \(\lambda B\) is integral, and all such multiples work.

Voutier's Corollary 2 applies to each nonzero nontorsion root of degree \(d\ge2\) with \(d\,h_{\rm abs}=\mu\).
It gives (13) and forces \(d\to\infty\) on shrinking inputs.
For \(L\ge d\log^9(3d)\), the bound \(r\ge L-d-1\) implies \(r/(d\log(2d))\to\infty\).
In v989 (4) the term \(d\log(d+r+1)/(r+1)\) tends to zero even for arbitrarily large \(r\), by separating \(\log d\) and \(\log((d+r+1)/d)\).
The remaining positive term is \(O(\mu)\), and \(c\ge1\) by the constant coefficient.
This gives \(c\to1\), hence \(\mathcal Q_L(B)\to0\).
The prefactor \(\mu(d+r)^2/(2dL)\) is at least \(\mu L(1-1/L)^2/(2d)\), which diverges by (13).
Multiplication by the square of the ratio in v989 (5) proves the last limit in (3) for every admissible choice of widths.
The quantity just estimated is an upper bound after scaling.
The actual cleared cost needs the separate argument below.

### Bilateral solutions and the exact windows

Multiplying the partial fraction identity by \(P\) gives equality of two polynomials of degree below \(d\) at all \(d\) roots.
For each pole the operator \(y_{j-1}-\beta y_j\) gives one at zero on either list in the proof and zero elsewhere.
The minus sign on the nonnegative list and the positive sign on the negative list therefore give (14) with \(a_\beta+b_\beta=c_\beta\).
All convolutions are finite at each index.
Changing the splitting adds \(-\sum_\beta t_\beta\beta^{-j-1}\) on the entire line.
The Vandermonde matrix at the distinct inverses with nonzero column factors gives arbitrary data on any \(d\) consecutive indices, and uniqueness for real data enforces conjugation symmetry.
The two unit end coefficients propagate these data in both directions.
Subtracting a particular solution now proves the local extension assertion even on a list of exactly \(d\) entries.
Monic division gives precisely \(F_0-PV\) with integral \(V\) supported in the middle, including the sole choice zero at \(M=0\).
No member is divisible by \(P\).

Reciprocity turns row \(i\) on \(J_t\) into the convolution equation at \(t+i\).
The solution \(D_L^{\mathsf T}G_L^{-1}u\) has right side \(u\) and is orthogonal to the kernel, proving (15) with independent choices of splitting on each window and a single \(V\).
On \([-h,M+h-1]\) there are \(M+2h-d\) equations, starting at convolution index \(d-h\) and ending at \(M+h-1\), as in (16).
A nonzero right side in (15) requires \(1-p\le t\le M+d-1\), so the union lies in \([1-L,M+L-2]\).
A common splitting on these windows costs at most \(L\) copies of each squared entry, and the remaining windows admit zero.
This proves the upper bound even for \(M\ge L\).
Containment of the entire shorter interval requires exactly \(M+h-p\le t\le d-h\).
The count is \(L-M-2h+1\), including one window at equality, and restriction gives the lower bound in (6).

Nearest integers minimize the middle separately for fixed \(g\), with either choice valid at a tie.
The rounded objective is continuous, and the negative entries from \(-d\) through \(-1\) control the norm of the splitting parameter \(b\) by invertibility.
This proves attainment for \(T_{h,M}\).
Positive definiteness on a fixed finite coefficient space gives finite integral sublevel sets, so the minimum over \(V\) is attained as well.
Taking minima proves (7) without identifying the rounded choice with a minimizer of (15).

### The jump and the Laurent comparison

Since \((P(S)y)_j=(P*y)_{j+d}\), the reduction of \(g\) modulo one solves the homogeneous recurrence.
Both continuations reduce to that same point by uniqueness from \(d\) successive residues.
Their difference (17) is integral and nonzero as a sequence because every \(F_0(\beta)\ne0\) by irreducibility and the exponentials are independent.
An integral change of the middle preserves the point.
The \(M+d\) forward errors at \(-d,\ldots,M-1\) are the coefficients of \(F\) in ascending order.
The reverse polynomial has padding \(M+d-1\) even if some boundary coefficients vanish.
Relabeling the inverse roots in (17) gives the coefficient \(\beta c_{\beta^{-1}}\) of \(\beta^j\).
Differentiating reciprocity at the root gives \(P'(\beta)=-\beta^{d-2}P'(\beta^{-1})\), hence
\[
 r_\beta=-\beta^{d-1}F_0(\beta^{-1}),\qquad
 W(\beta)=\beta^{M+d-1}F_0(\beta^{-1})=-\beta^M r_\beta .
\]
This matches C933 v153 (6) and (7), also for \(M=0\).

For periodic \(x\), v153 counts integer indices with multiplicity and uses these real representatives on both ends.
With its \(L=h\), \(g=M\) and \(B=d\log(2d)\), its hypotheses are \(h\ge e^{16B}\) and \(M=o(he^{-8B})\), with \(\mu\le1\) eventually.
The conclusion applies to each such sequence of periodic choices.
The minimization in (5) allows all points arising from splittings.
The example in v153 with a nonzero integral recurrence lifting zero loses its jump on centering, since a nonzero real solution cannot be periodic here.

In the absence of circle roots, taking the interior poles on the negative side and the exterior poles on the nonnegative side gives absolutely summable geometric series.
For \(Q=F_0+PU\) of degree \(q\), a nonzero quotient has degree \(q-d\le q-1\).
Thus the Laurent coefficients of \(Q/P\) on the middle differ by the integers \(U_j\), and rounding with consistent ties gives \(Q-P(U+V)=F_0-PV\).
The unchanged tails at \(-k-1\) and \(q+k\) have factors \(\beta^k\) and \(-\beta^{-q-1-k}\), respectively, for \(k\ge0\), as in C345 v623.
Truncation can only decrease each squared norm.
This includes \(q=0\).
The comparison with C345 v629 uses its \(q\) intervening coordinates and numerator degree at most \(q<d\).
The finite construction of v171 permits independent \(M\) and requires no convergence of infinite tails.

### Separate pole contributions and the product estimate

The left and right tail sums for a pair of roots have factors \(S_h(t)\) and \(t^{-M-1}S_h(t^{-1})\) with \(t=\beta\bar\gamma\).
In particular \(t=1\) gives \(h\) even for a distinct reciprocal conjugate.
On the diagonal, completion of the square gives \(a_\beta=W_\beta c_\beta/(U_\beta+W_\beta)\), \(b_\beta=U_\beta c_\beta/(U_\beta+W_\beta)\).
These choices respect conjugation and yield (8), with weight \(h/2\) at a circle root.
For \(z^2-3z+1\) the two positive roots have derivatives of opposite sign.
With \(F_0=1\) the two real contributions at every entry have opposite signs at this minimum.
Their cross term is strictly negative, so (6) with \(M=0\) and \(h=L>2\) gives \(\mathcal Q_L(1)<\mathcal D_{L,0}(1)\).

Inversion gives \(\sum_\beta\rho_\beta=2\mu\) and \(\rho_\beta\le\mu\), so \(w_\beta\ge1\) for \(0<\mu\le1\).
For \(1\le j\le h\), the two terms \(|\beta|^{-2M-2j}\) and \(|\beta|^{2(j-1)}\) each dominate \(e^{-2M\log^+|\beta|}e^{-2j\rho_\beta}\).
Keeping the first \(\lfloor w_\beta\rfloor\ge w_\beta/2\) terms and using half the smaller weight gives the factor \(e^{-2}/4\) in (19).
The integral multiplication matrix of \(F_0\) modulo monic \(P\) has eigenvalues \(F_0(\beta)\ne0\), proving \(R\ge1\).
Each unordered root distance occurs twice in the absolute derivative product, so \(\prod_\beta |c_\beta|^2=R^2/\mathfrak d^2\).
The geometric mean over all \(d\) summands therefore gives exactly \(e^{-2M\mu/d}\) for the attenuation in (19).
Only exterior roots contribute to this exponent.

The normalized Vandermonde determinant squared in modulus is \(\mathfrak d e^{-2(d-1)\mu}\).
Each of the \(s=fd/2\) exterior roots has a distinct partner \(1/\bar\beta\) with the same argument.
After subtraction the common phase leaves the difference of the exponentials at \((d-1-j)\rho\) and \(j\rho\).
The derivative bound on the nonnegative half-line gives row norm at most \(\sqrt d\,d\rho\), with the other rows bounded by \(\sqrt d\).
The product of squared row norms gives (20) since \(\sum_{\rm pairs}\rho=\mu\) and \(d\mu/s=2\mu/f\).
There is at least one pair.
For the \(df\) off-circle weights, the mean of \(\rho_\beta+1/h\) is at most \(3\mu/(df)\) when \(h\ge d/\mu\).
Taking reciprocals after the geometric mean bound and including \(d(1-f)\) copies of \(h\) proves (21).
Substitution gives
\[
 \mathcal D_{h,M}(F_0)\ge
 \frac{e^{-6}f^{3f}}{4\cdot12^f}\,
 R^{2/d}e^{-2M\mu/d}(h/d)^{1-f}\mu^{-3f}.
\]
Since \(f\log f\ge-1/e\), the constant stays positive uniformly up to \(f=1\) and as \(f\) tends to zero.
By (13), \(h/d\ge c_0\log^9(3d)\) gives \(h/d\ge8c_0\mu^{-3}\), eventually at least \(1/\mu\).
Thus (10) retains a factor of at least \(\min(1,8c_0)\) from this substitution.
The upper bound on \(M\) gives attenuation at least \(\mu^{2(1-\delta)}\), proving the scaled exponent \(-2\delta\), including \(\delta=1\).
If the actual tail cost is \(O(1/\mu)\) while \(\mu\mathcal D_{h,M}\to\infty\), division by the diagonal sum of that same splitting forces the ratio of cross terms to diagonal sum to tend to \(-1\).

### The two divergence arguments and the original question

In C933 v148 take \(L_0=h\) and \(g_0=M\).
Its interval is exactly \([-h,M+h-1]\) after undoing the translation, with \(h\) entries at each end and \(M\) centered gap entries.
The hypothesis \(d\log(2h)=o(h\mu)\) implies \(h\ge3d\) eventually.
With \(M=o(h)\), (17) supplies distinct continuations at each minimizing splitting, so v148 gives \(\mu T_{h,M}\to\infty\) without periodicity.
At \(h\ge c_0d\log^9(3d)\), monotonicity of \(\log(2h)/h\) and (13) bound \(d\log(2h)/(h\mu)\) by \(O_{c_0}(\log^{-5}(3d))\).
Also \(M=O((d/\mu)\log(1/\mu))\) is \(O(d\log^3(3d)\log\log(3d))=o(h)\).

When \(d\log(2L)=o(L\mu)\) and \(M=o(L)\), the choice \(h=\lfloor L/4\rfloor\) retains the required limits, and the factor in (7) tends to \(1/2\).
This gives divergence of the scaled actual minimum and hence of every member of the class.
In particular \(\kappa B\) is a nonzero integral remainder of degree below \(d\), so \(M=0\) proves the asserted divergence of \(\mu\mathcal Q_L(\kappa B)\).

For fixed \(K_0,\epsilon>0\), the minimizing integral polynomial satisfies \(L+\deg F\le L+M+d-1\le K_0d^3\) in the stated cubic range.
C933 v166 (26) with exponent \(18+\epsilon\) thus applies without a bound on coefficients or a short middle.
Since \(\min_V\mathcal Q_L(F_0-PV)\le T_{L,M}(F_0)\), both scaled quantities diverge.
This implication uses the upper estimate in (6) at the rounded choice.

Failure of the unrestricted gap would give shrinking strict degree records as in C933 v35.
Bounded degree and measure at most \(\log2\) give finitely many integer coefficient lists by the root product.
At strict decreases below \(\log2\) a minimizer is monic up to sign, has no zero root and has constant coefficient of modulus one.
Additivity rules out a proper factorization, and Smyth's threshold eventually gives reciprocity with constant coefficient one.
A bounded scaled value of (5) on a subsequence of every such sequence in the finite criterion's range would therefore give a contradiction.
The remainder of \(1-z^k\) is admissible for each \(k\ge1\) by nontorsion and has the displayed residues by evaluation.
The argument leaves simultaneous control of the signed tails and the same centered middle unresolved.

### Evidence and limits

I checked the selected proved decisions and the relevant independent findings for [prediction and clearing](Yin_R_G2286_v1.md#finding), [finite forcing](Yin_R_G2291_v1.md#finding), [the two real continuations](Yin_R_G2246_v1.md#finding), [their limiting estimate](Yin_R_G2247_v1.md#finding), [periodic jumps](Yin_R_G2253_v1.md#finding) and [strict records](Yin_R_G1890_v1.md#finding).
For these five Claim versions the mathematical texts before the appended assessment material match the candidate hashes in those findings with one final newline.
I also compared the [Laurent rounding](Yin_R_G0562_v760.md#finding) and [centered middle](Yin_R_G0562_v766.md#finding) with the cited versions and their selected findings.
The [decision in C345 v345](../../claims/Yin_C_G0345_v345.md#decision-neutral-fiber-loss-submitted) is open.
Its row subtraction supplies context only.
The calculation above checks the determinant estimate directly for \(P\) without the cyclic support assumptions.

The recorded source evidence suffices for the stated uses.
I checked the normalization and discriminant against Smy08 v2 and the monic resultant convention against JT26 v1.
I accept Vou96 Corollary 2 at the statement scope recorded for the author manuscript on pages 1 and 3–4, and Smy71 at the theorem on printed page 169 for the record reduction.
I reused the local source inspections and the cited Claim results at these interfaces.
I did not re-audit the original external proofs or the entire transitive chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v171 question](../../claims/Yin_C_G0933_v171.md#origin) | I checked the proposed tests against the stated finite cost and treated the strategy and Task references as motivation. |
| [Finding](#finding) | [C933 v171 statement](../../claims/Yin_C_G0933_v171.md#statement) | I checked the hypotheses, normalization, quantifiers and all assertions in (1)–(10), including both scaled costs. |
| [Finding](#finding) | [C933 v171 prediction](../../claims/Yin_C_G0933_v171.md#prediction) | I checked (11)–(13), the frequency cutoff, strict bounds, primitivity, real scalars and uniformity in the width. |
| [Finding](#finding) | [C933 v171 solutions](../../claims/Yin_C_G0933_v171.md#solutions) | I checked both signed expansions, (14), bilateral propagation, local extension and the entire integral remainder class. |
| [Finding](#finding) | [C933 v171 windows](../../claims/Yin_C_G0933_v171.md#windows) | I checked (15)–(16), both endpoint counts, attainment, ties and the order of the minima. |
| [Finding](#finding) | [C933 v171 continuations](../../claims/Yin_C_G0933_v171.md#jump) | I checked (17)–(18), the nonzero integral difference, the reciprocal derivative, the empty gap and the periodic restriction. |
| [Finding](#finding) | [C933 v171 Laurent comparison](../../claims/Yin_C_G0933_v171.md#laurent) | I checked both tails, quotient subtraction, compatible rounding and the degree range of the comparison. |
| [Finding](#finding) | [C933 v171 individual poles](../../claims/Yin_C_G0933_v171.md#diagonal) | I checked the finite kernels, conjugate minimizers, strict cancellation example, attenuation and the product in (19). |
| [Finding](#finding) | [C933 v171 radial pairs](../../claims/Yin_C_G0933_v171.md#pairs) | I checked the normalized determinant, (20)–(21), uniform constants and the passage to (9)–(10) and the scaled bound. |
| [Finding](#finding) | [C933 v171 consequences](../../claims/Yin_C_G0933_v171.md#limits) | I checked both actual cost divergences, their distinct ranges, the strict record implication and the limit of the cancellation test. |
| [Finding](#finding) | [C345 v989 prediction bounds](../../claims/Yin_C_G0345_v989.md#statement) | I checked the width convention, the two blocks in (1) and the quantifiers in (4) and (5). |
| [Finding](#finding) | [C345 v989 normal equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the missing coefficients and the padded reversal yielding (6) on the circle. |
| [Finding](#finding) | [C345 v989 primitive scaling](../../claims/Yin_C_G0345_v989.md#resultant) | I checked the least denominator and integrality of both cleared blocks. |
| [Finding](#finding) | [C345 v989 width estimate](../../claims/Yin_C_G0345_v989.md#width) | I checked the logarithmic upper bound and the limit for all widths used in v171. |
| [Finding](#finding) | [C345 v989 long blocks](../../claims/Yin_C_G0345_v989.md#blocks) | I checked how (12) grows with the width in the large width regime of (5). |
| [Finding](#finding) | [C345 v989 integral cost](../../claims/Yin_C_G0345_v989.md#integral) | I checked the scope of the divergence of the normalized clearing cost in (5). |
| [Finding](#finding) | [C933 v166 hypotheses](../../claims/Yin_C_G0933_v166.md#statement) | I checked the polynomial class, total measure and fixed lift convention. |
| [Finding](#finding) | [C933 v166 quadratic form](../../claims/Yin_C_G0933_v166.md#forcing) | I checked the projection in (20) and the autocorrelation and normalization in (22). |
| [Finding](#finding) | [C933 v166 finite criterion](../../claims/Yin_C_G0933_v166.md#finite) | I checked the nondivisibility, exponent, degree budget and applicability of (26) to changing minimizers. |
| [Finding](#finding) | [C933 v148 local estimate](../../claims/Yin_C_G0933_v148.md#statement) | I checked the underlying real lift convention and the short gap implication of (4). |
| [Finding](#finding) | [C933 v148 two continuations](../../claims/Yin_C_G0933_v148.md#jump) | I checked the translated interval, minimum length, centered gap, nonperiodic scope and limits used for (5) and (7). |
| [Finding](#finding) | [C933 v153 periodic estimate](../../claims/Yin_C_G0933_v153.md#statement) | I checked both length conditions, multiplicities and use of the chosen real representatives. |
| [Finding](#finding) | [C933 v153 forward error](../../claims/Yin_C_G0933_v153.md#difference) | I checked the coefficient order, jump sign and power of each root in (6) and (7). |
| [Finding](#finding) | [C933 v153 single gap](../../claims/Yin_C_G0933_v153.md#wrap) | I checked the example in which centering erases the jump. |
| [Finding](#finding) | [C345 v623 hypotheses](../../claims/Yin_C_G0345_v623.md#statement) | I checked the hyperbolic unit setting and the range of auxiliary degrees. |
| [Finding](#finding) | [C345 v623 rounding](../../claims/Yin_C_G0345_v623.md#tails) | I checked the signs, starts and middle indices of (3) and the resulting integral numerator. |
| [Finding](#finding) | [C345 v623 geometric sums](../../claims/Yin_C_G0345_v623.md#kernels) | I checked the interior and exterior phases in the comparison with the finite sums. |
| [Finding](#finding) | [C345 v629 determinant setting](../../claims/Yin_C_G0345_v629.md#statement) | I checked the numerator degree cap and the two infinite ranges in the tail form. |
| [Finding](#finding) | [C345 v629 middle coordinates](../../claims/Yin_C_G0345_v629.md#packing) | I checked the squared distance after reduction of the middle modulo integers. |
| [Finding](#finding) | [C345 v345 cyclic hypotheses](../../claims/Yin_C_G0345_v345.md#statement) | I checked which restrictions belong only to the earlier comparison. |
| [Finding](#finding) | [C345 v345 row subtraction](../../claims/Yin_C_G0345_v345.md#radial) | I compared the normalization and the disjoint row operations with the direct proof of (20). |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction to irreducible reciprocal units and the implication from failure of an absolute gap. |
| [Finding](#finding) | [Smy08 U001 total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the natural logarithm, root multiplicities and conversion from absolute height in the v2 survey. |
| [Finding](#finding) | [Vou96 U001 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the degree, exclusions, strict inequality and constant in (13) against the inspected author edition. |
| [Finding](#finding) | [JT26 U001 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention used in (19) against the Section 2 record for v1. |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared root differences and the determinant normalization against the Section 9 record for v2. |
| [Finding](#finding) | [Smy71 U001 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and exclusions for the record argument in C933 v35. |
