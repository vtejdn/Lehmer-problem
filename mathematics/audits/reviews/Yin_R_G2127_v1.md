---
author: Yin
---

# Independent review of the pressure bound for integral quotients in C933 v111

## Finding

At 2026-12-26T05:59 UTC I found [C933 v111](../../claims/Yin_C_G0933_v111.md#statement) mathematically supported throughout the submitted argument.
I found no mathematical gap.
The proof gives (1) for every \(a>0\), both bounds in (2), the centering assertion, (3) and its extension to centered square-summable solutions.
The implication in (3) retains the hypothesis \(p_P(\mu)/\mu\to0\) even when the number of exterior roots is unbounded.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the fixed path and digest, the review scope, the original objective, the allocated review address and the main agent's startup facts.
I verified SHA-256 `A68FDB16DA7AA85CC563D3E0177B95331A758786C67139F074038D66984E0B2C` for all 13,078 bytes of the working candidate, lines 1–232, including the opening description and final comparisons.
I formed my initial findings from the candidate and the relevant mathematical passages of its cited inputs before consulting prior decisions, review findings, bindings and source evidence.
I used no development dialogue, author defense or draft.
This is an intermediate proof review and makes no Claim or Task decision.

### Quotients and the direction of observation

The roots are simple by irreducibility in characteristic zero.
Their moduli have product one by the unit hypothesis, so exclusion of the circle gives \(\mu>0\).
For an interior root the weighted sum of absolute coefficients of the inverse factor is \(R/(1-R|\beta|)\), and for an exterior root it is \(1/(|\beta|-R)\).
Submultiplicativity of the weight and finite Laurent support of \(Y\) give the asserted decay in both directions.
Coefficientwise conjugation permutes the inverse factors and fixes \(Y\), giving real coefficients.
Absolute convergence and Haar orthogonality give \(E=\|Y/P\|_2^2\), and \(1-\cos u\le u^2/2\) gives \(D\le2\pi^2E\).

At exponent \(-k\) in \(X^jY/P\) the original exponent is \(-k-j\), so the coefficient is \(x_{k+j}\).
Consequently \(P(S)x\) and \(P(S)h_w\) are the integral coefficient sequences of \(Y\) and \(F_wY\), respectively.
Nearest-integer subtraction changes only finitely many entries and gives numerator \(Y-PQ\) for integral Laurent \(Q\).
It preserves the residue and \(D\) and cannot increase \(E\), including either choice at a tie.

### The two uses of the integral

The exponential series at \(t\ge0\) has absolutely summable character coefficients of total mass \(e^{nt}\).
Each power of \(C_n\) has nonnegative character coefficients because each cosine is the average of two opposite characters.
The identity \(v_{n+j}=A^nv_j\) gives the substitution \((A^{\mathsf T})^nz\) in the second block.
Since \(\det A=(-1)^d P(0)=\pm1\), this substitution preserves its constant term, and the product of the two constant terms gives \(Z_{n+m}\ge Z_nZ_m\).
Thus \(0\le n^{-1}\log Z_n\le t\), and division into fixed blocks with a bounded remainder gives convergence to the supremum, also at \(t=0\).
The integral in v90 is \(e^{-nt}Z_n(t)\), whose negative logarithm per site tends to \(t-p_P(t)\).

One uniform signed draw has characteristic function \(C_n/n\).
The draws are independent with replacement and their characteristic function is real.
Thus the difference of two independent words has characteristic function \((C_n/n)^{2r}\), including when \(r>n\).
The zero coefficient is \(\sum_b q_b^2\) in the full remainder lattice.
Every integrated power, including each odd power, is nonnegative by the character expansion.
Keeping the term of order \(2r\) after integration gives precisely \((2r)!/(nt)^{2r}\) as the multiplier of \(Z_n(t)\) in (4) for \(t>0\).

### Separation on the required interval

Put \(F=F_w-F_{w'}\).
If \(F=PH\), the lift difference has the integral Laurent coefficients of \(HY\).
Conversely an integral lift difference tends to zero at both ends, so it has finite support and gives \(FY=PQ\) for integral Laurent \(Q\).
Clearing negative powers is legitimate at \(\alpha\ne0\), and monic division identifies the kernel of evaluation there with \((P)\).
As \(Y(\alpha)\ne0\), this forces \(P\mid F\) and hence equality of the remainder columns.

If all coordinate distances were less than \(c=(2\sum_j |[X^j]P|)^{-1}\), the centered difference \(u\) would satisfy \(P(S)u\in\mathbb Z^{\mathbb Z}\) with every entry of modulus at most \(1/2\), hence \(P(S)u=0\).
On both tails \(u\) equals the real difference, so \(u\in\ell^1\).
Its Fourier series is annihilated by \(P(X)\), which has no zero on the circle, forcing \(u=0\).
Distinct residues therefore have a separating coordinate at distance at least \(c\).

For \(k\notin[1-n-L,L]\) every \(k+j\) with \(0\le j<n\) is at most \(-L-1\) or at least \(L+1\).
Since \(R^{-L}\le n^{-2}\), the bound \(2rBR^{-L}\le2aB/n\) is uniform over all pairs at fixed \(P,Y,a\).
Eventually every pair of distinct residues separates inside that interval.
Its endpoints are \(s=1-n-L\) and \(s+N-1=L\).
The first \(d\) columns are the coordinate vectors, and \(\sum_{j=0}^d P_jv_{i+j}=0\) for \(P_j=[X^j]P\).
Monicity propagates the initial agreement modulo one to give \(v_i^{\mathsf T}z_b=h_w(s+i)\bmod1\) for every \(i\ge0\).
This identifies the entire interval with the observations of \(C_N\) in their original order.

### Packing and the mean over words

Once \(N\ge d\) and \(N>2\), the inequality \(W_N\ge I_d\) bounds the diameter of \(U_N\) by \(2/N<1\), so projection preserves its Euclidean volume in Haar probability.
An intersection of translates indexed by distinct residues would bound each of the \(N\) observation distances by \(2/N\) because \(\sum_{i=0}^{N-1}|v_i^{\mathsf T}u|^2\le N^{-2}\) on \(U_N\).
This contradicts separation once \(2/N<c\).

For the invertible root evaluation matrix \(T\), summing the geometric series gives
\[
 \sum_{i=0}^{N-1}|\beta|^{2i}\le
 \frac{\max(1,|\beta|)^{2N}}{\bigl|1-|\beta|^2\bigr|}.
\]
The real matrix \(V\) has \(VV^{\mathsf T}=W_N\), so the row Gram determinant of \(TV\) is \(|\det T|^2\det W_N\).
Bounding it by the product of squared row norms permits
\[
 c_P=\operatorname{vol}(B_d)\,|\det T|
           \prod_\beta \bigl|1-|\beta|^2\bigr|^{1/2}>0
\]
in the volume lower bound \(c_P N^{-d}e^{-\mu N}\), where \(B_d\) is the Euclidean unit ball.
This part of v66 (13) requires no smallness of \(\mu\).
The cosine variation is at most \(2\pi\sqrt N/N\) by Cauchy–Schwarz, giving the factor \(e^{-2\pi\mu/\sqrt N}\) in (5).

Conditional on the positions, distinct sign indices have zero mixed expectation even at coincident positions, giving \(\mathbb E\sum_k h_w(k)^2=rE\).
Averaging over the two signs and the position gives \(\mathbb E e^{2\pi\mathrm i\varepsilon x_{k+J}}=1-D_{k,n}/n\) for a single draw.
The indices \(k,\ldots,k+n-1\) are distinct, so \(0\le D_{k,n}\le D\).
For \(n>D\) the bases are positive and independence gives
\[
 \mathbb E\cos(2\pi h_w(k))=(1-D_{k,n}/n)^r\ge M_n,\qquad
 M_n=(1-D/n)^r.
\]
Summing over \(k\in I_n\) yields \(\sum_b q_b C_N(z_b)\ge NM_n\) because each cosine is constant on a residue class of words.
This needs neither independence across coordinates nor control of each lift's energy.
Writing \(t_b=\mu C_N(z_b)/2\) and \(\bar t=\sum_b q_bt_b\), the inequality \(e^{t_b-\bar t}\ge1+t_b-\bar t\) gives \(\sum_b q_be^{t_b}\ge e^{\bar t}\).
Squaring and applying Cauchy–Schwarz to the vectors with entries \(q_b\) and \(e^{t_b}\) gives (6) with exactly the unweighted sum in (5).

### Limits and the scope of the conclusion

Eliminating the two sums in (6) by (4) and (5) gives
\[
 Z_n(\mu)Z_N(\mu)\ge
 \frac{(n\mu)^{2r}}{(2r)!}\,c_P N^{-d}
 \exp\!\left(-\mu N(1-M_n)-2\pi\mu/\sqrt N\right).
\]
Fix \(P,Y,a\) first.
Then \(r/n\to a\), \(N/n\to1\), \(r\log(1-D/n)\to-aD\), and \((\log c_P-d\log N-2\pi\mu/\sqrt N)/n\to0\).
The integral bounds for \(\log((2r)!)\) leave an error \(O(\log(2r)/n)\) after division by \(n\), giving \(2a\log(\mathrm e\mu/(2a))\) from the factorial ratio.
The left side after taking logarithms and dividing by \(n\) tends to \(2p_P(\mu)\), since the second term is \((N/n)(\log Z_N(\mu)/N)\).
This proves (1).

At \(a=\mu/2\) the right side of (1) is \(\mu e^{-\mu D/2}\), yielding (2).
For the linearized bound the second derivative is \(-2/a\) and the critical point \(a=(\mu/2)e^{-\pi^2\mu E}\) gives the maximum \(\mu e^{-\pi^2\mu E}\) for the lower bound on \(2p_P(\mu)\).
Since \(P\) is nonconstant, the admissible choice \(Y=1\) already ensures \(p_P(\mu)>0\).
Rearranging (2) for every admissible \(Y\) gives
\[
 \mu\inf_{\substack{Y\in\mathbb Z[X,X^{-1}]\\P\nmid Y}}\|Y/P\|_2^2
 \ \ge\ \pi^{-2}\log\frac{\mu}{2p_P(\mu)} .
\]
The right side is independent of \(Y\) and diverges along every sequence in (3).
No attainment, bound on numerator width or uniform threshold in the length argument is required.

For a centered two-sided \(\ell^2\) solution \(x\), the integral sequence \(P(S)x\) is in \(\ell^2\) and thus finitely supported.
Its Laurent polynomial \(Y\) satisfies \(P(X)\sum_k x_kX^{-k}=Y(X)\) in \(L^2\).
Division is bounded on the circle, and \(P\mid Y\) would force every centered entry to be integral and hence zero.
This verifies the extension to every nonzero such solution.

For the comparison in v620, cancellation of the interior poles gives the inner factor with value \(e^{-\mu}\) at zero.
After a monomial shift the quotient has integral Taylor coefficients because \(P(0)=\pm1\), with infinitely many nonzero entries by nondivisibility.
The triangular compression at the first \(k\) occupied positions is contractive with determinant \(e^{-k\mu}\), so every singular value is at least \(e^{-k\mu}\).
Later coefficients do not enter these positions.
Parseval after cancellation gives \(k e^{-2k\mu}\) as a lower bound, and rounding \(1/(2\mu)\) down gives the asserted asymptotic for the optimized bound.

### Sources and limits of this review

I found no missing source support for the mathematical uses checked.
I compared the prior reviews listed in the bindings only at the indicated interfaces.
The length limit, concatenation and determinant bound are established directly in v111.
The proof uses neither the small-measure transitions in v107 and v90 nor the mask theorem in v66.
The coding in C303 and the angular moment and balanced Poisson calculations in C277 supply motivation.
The fixed signed draws in v111 require no auxiliary total coordinate and differ from the independent sparse binary digits of v91.

I checked the cited local source evidence at statement and convention scope, without re-auditing original source proofs.
Smy08 and Den09 agree on the total natural logarithm with multiplicities, excluding the normalized-height identification flagged in Den09.
Inverting the circle variable preserves Haar measure.
The shift computation above uses the specified negative exponents.
DGB16 supplies the subadditive comparison for log cardinalities.
Here the block argument applies directly to \(nt-\log Z_n(t)\).
The Gram matrix is positive definite, as required for the singleton blocks in Nay18.
Absolute convergence justifies termwise Fourier integration, and the nonnegative square sum also falls under Tao11 Theorem 1.7.15.
The repeated integration order in the preliminary Theorem 1.7.21 is unused.

The proof neither establishes the pressure hypothesis for every shrinking sequence of these units nor rules out the energy growth in (3).
It concerns monic minimal polynomials of units without unit-circle roots.
It gives no reduction from the unrestricted integer-polynomial question to this class.
This review does not cover the full chain for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v111 statement](../../claims/Yin_C_G0933_v111.md#statement) | Full hypotheses, natural total measure, pressure, (1)–(3), centering with either tie choice and all quantifiers. |
| [Finding](#finding) | [Integral quotients](../../claims/Yin_C_G0933_v111.md#quotients) | Weighted decay, reality, Haar energy, cosine cost, shift and finite Laurent correction. |
| [Finding](#finding) | [Signed words](../../claims/Yin_C_G0933_v111.md#collision) | Length limit for all nonnegative intensities, characteristic function and the exact factorial in (4). |
| [Finding](#finding) | [Finite separation](../../claims/Yin_C_G0933_v111.md#separation) | Residue equivalence, centered recurrence, uniform tail bound, both endpoints and the forward torus coordinates. |
| [Finding](#finding) | [Integration on translates](../../claims/Yin_C_G0933_v111.md#packing) | Injectivity, disjointness, evaluation determinant, volume and cosine loss in (5). |
| [Finding](#finding) | [Mean before grouping](../../claims/Yin_C_G0933_v111.md#averaging) | Repeated positions, second moment, sign average, positivity, residue weights and (6). |
| [Finding](#finding) | [Two lengths](../../claims/Yin_C_G0933_v111.md#limit) | Combining (4)–(6), factorial error, both length limits, the two choices of \(a\) and the infimum. |
| [Finding](#finding) | [Scope and comparisons](../../claims/Yin_C_G0933_v111.md#scope) | Mathematical comparisons, recurrence consequence, conditional growth and limits relative to the original question. |
| [Finding](#finding) | [C933 v107 normalization](../../claims/Yin_C_G0933_v107.md#statement) | Ascending columns, single cosine, Haar probability and the unshifted log integral per site. |
| [Finding](#finding) | [C933 v107 selection](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Identification of the elementary input from v90 and R2122 only. |
| [Finding](#finding) | [C933 v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Negative exponent and infimum convention, separating the bounded exterior count in the asymptotic theorem. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation of zero residues, length limit and the ellipsoid at fixed polynomial. |
| [Finding](#finding) | [C933 v90 selection](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of the elementary argument, v66 (13) and R2039. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Root multiplicities and the separate small-measure hypothesis of the mask theorem. |
| [Finding](#finding) | [C933 v66 Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Remainder coordinates, initial basis and real matrix product. |
| [Finding](#finding) | [C933 v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Equation (13) at distinct roots, with geometric sums off the circle. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Identification of the Gram and Taylor passages, determinant attribution and R2008. |
| [Finding](#finding) | [C345 v620 domain](../../claims/Yin_C_G0345_v620.md#statement) | Hyperbolic unit, normalized circle energy and centered two-sided solutions. |
| [Finding](#finding) | [C345 v620 recurrence](../../claims/Yin_C_G0345_v620.md#recurrence) | Finite integral defect, shift, quotient reconstruction and exclusion of divisibility for a nonzero centered solution. |
| [Finding](#finding) | [C345 v620 comparison](../../claims/Yin_C_G0345_v620.md#quotient) | Integral Taylor germ, pole product, compressed multiplication and the optimized asymptotic lower bound. |
| [Finding](#finding) | [C345 v620 selection](../../claims/Yin_C_G0345_v620.md#decision-quotient-energy-reviewed) | Quotient and recurrence arguments and R562 v757, excluding periodic estimates. |
| [Finding](#finding) | [C345 v617 compression](../../claims/Yin_C_G0345_v617.md#compression) | Triangular contraction restricted to occupied monomials, as used in the v620 comparison. |
| [Finding](#finding) | [C345 v617 selection](../../claims/Yin_C_G0345_v617.md#decision-occupied-coefficients-reviewed) | Selection of the compression argument and R562 v754 only. |
| [Finding](#finding) | [C303 v1](../../claims/Yin_C_G0303_v1.md#argument) | Summable homoclinic lifts and shift as motivation only. |
| [Finding](#finding) | [C277 v1 moments](../../claims/Yin_C_G0277_v1.md#elementary-house-moment-bound) | Angular coefficient extraction in (13) compared with the signed moment. |
| [Finding](#finding) | [C277 v1 balanced law](../../claims/Yin_C_G0277_v1.md#balanced-poisson-moment-bridge) | Extra count in (15)–(16) and the difference from a fixed number of signed draws. |
| [Finding](#finding) | [C933 v91](../../claims/Yin_C_G0933_v91.md#statement) | Sparse binary digit law for comparison only. |
| [Finding](#finding) | [Individual G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Original measure and unrestricted alternatives only. |
| [Finding](#finding) | [Joint G0002](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and degree independence only. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published Lemma 2.2, p. 620, subadditivity and infimum convention cited by v90. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, (1)–(2), total logarithm with multiplicities. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, Haar probability and the one-variable formula. |
| [Finding](#finding) | [Den09 U001 characters](../literature/Den09/Yin_U001.md#group-fourier-convention) | Section 2, pp. 4–5, abelian characters and inversion of the Haar variable. |
| [Finding](#finding) | [Den09 U001 height](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the identification with normalized height on p. 1. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, for nonnegative sums on the product of the word law and counting measure. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | arXiv:1704.05421v2, §1, Theorem 1.1 at singleton blocks for the positive definite row Gram matrix. |
| [Finding](#finding) | [R2122 v1](Yin_R_G2122_v1.md#finding) | v107 normalization, conversion to the v90 integral and order of limits. |
| [Finding](#finding) | [R2039 v1](Yin_R_G2039_v1.md#finding) | v90 concatenation and ellipsoid argument without the exterior-count bound. |
| [Finding](#finding) | [R2008 v1](Yin_R_G2008_v1.md#finding) | v66 complex evaluation determinant, (13) and its source checks. |
| [Finding](#finding) | [R562 v757](Yin_R_G0562_v757.md#finding) | v620 quotient comparison, finite defect, Fourier direction and centered representatives. |
| [Finding](#finding) | [R562 v754](Yin_R_G0562_v754.md#finding) | v617 occupied coefficients, singular values and exact compressed product only. |
