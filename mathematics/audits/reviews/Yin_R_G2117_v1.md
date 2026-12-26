---
author: Yin
---

# Independent review of the three scaled zero measures in C933 v102

## Finding

At 2026-12-26T04:16 UTC I found all three limits in [C933 v102](../../claims/Yin_C_G0933_v102.md#statement), the disk count and the conditional strict-record implication mathematically supported.
The point chosen near a shifted center at line 170 may depend on the input, as allowed at line 161.
A single point valid on a whole tail would be a stronger assertion without justification here.
The argument needs only the varying point.
The attribution questions below do not affect the mathematical conclusion.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the fixed path and digest, the original objective, the review scope and the main agent's startup facts, without proposer dialogue or defenses.
I verified SHA-256 `2C6934947E038C466D33702AFD6536FF579331480A30CD8B55E733FB83527506` for all 12,013 working-file bytes, lines 1–203 before any decision append.
I formed my initial findings from that text and the relevant mathematical passages of its inputs before consulting prior decisions, source assessments or review findings.
I then compared the selected decisions, applicable source evidence, earlier findings, relationships and bindings at the scopes recorded below.
This is a whole-proof review of the intermediate candidate without formal verification, adoption or a Task verdict.

### Finite lengths for the balanced polynomial

The total logarithmic Mahler measure is \(\mu=\sum_\beta\log^+|\beta|\), with no division by \(d\).
The positive measures eventually meet the smallness restrictions of v101, v100 and v66.
In each case \(d\ge1\) and \(d\log(4n)=o(nb)\) for the applicable scale, so \(nb\to\infty\), \(n\ge d\) eventually and \(e_n=o(b)\) since \(\log(n+1)\le d\log(4n)\).

Expanding the product and integrating over \(x,\theta\) leaves a weight \((t/2)^h\) for each signed word of support size \(h\) with both zero remainder and zero sign sum.
Irreducibility and positive measure give \(P(1)\ne0\), so a multiple \(PQ\) vanishes at one precisely when \(X-1\) divides \(Q\).
Thus the kernel is the one in v101, \(h\) is even and the empty word gives the constant one.

I checked the support estimate used in v101 (7).
Evaluation at a root identifies the remainders by minimality.
Center the binary sums at half the total column sum.
At a root \(\beta\) the centered sums have modulus at most \(n\max(1,|\beta|)^{n-1}/2\).
Use half-open real cells of length one and, for one member of each complex pair, squares of side \(1/\sqrt2\).
If two sums occupy the same cells, their difference has every conjugate of modulus below one and thus vanishes by integrality of its norm.
Each real dimension needs at most \(4n\max(1,|\beta|)^{n-1}\) cells.
Including the weight coordinate gives support at most \(S=(n+1)(4n)^d e^{(n-1)\mu}\) even after masking, by filling absent sites with zeros.
For any mask \(A\), the return value at one is \(2^{|A|}\) times the collision probability of the two fair binary sums, by integrating the squared modulus of the characteristic function of one sum.
This probability lies in \([1/S,1]\) by Cauchy–Schwarz.
Independent retention with probability \(t\in[0,1]\) gives \(B_n(t)\) on averaging and \(\mathbb E 2^{|A|}=(1+t)^n\), proving the bounds used at line 70.

For \(|u|\le R\), \(\log(1+b|u|)/b=|u|+O_R(b)\).
In (1), the error \((\mu+e_n)/b\) tends to zero, giving the limit \(|u|\).
In (2), dividing by \(b=\mu\) and using \(B_n\ge1\) gives the uniform lower estimate \((|u|-1)_+-o(1)\).
For the upper estimate take \(u\ge0\).
Setting the common phase to zero removes only the sign-sum constraint, so all additional weights are nonnegative.
Eventually \(\mu u\le1\), making all the factors nonnegative when multiplying the exponential bounds.
With \(a=\mu u\), v90 gives
\[
 \frac{\log B_n(\mu u)}{n\mu}
 \le u+\frac{\log Z_n(P,a)}{n\mu}
 \le u-\frac{\Psi(P,a)}{\mu}
 \le u-\min(1,u)+o_{m_0}(1).
\]
The middle sign follows from the infimum of the negative logarithms per position.
The last estimate is uniform for all intensities at one fixed bound \(m_0\) on exterior multiplicity.
Evenness handles negative \(u\).
No length convergence rate or growing \(m_0\) is used.

### The many-digit observation at varying length

For \(0\le u\le R\), factoring \(1+\mu u\) at each site gives exactly the common mask probability \(p=\mu u/(1+\mu u)\) and the full interval of v100.
By the finite inequality (1) of v100, with \(\eta=C(\mu+1/\log(2k))\),
\[
 \frac{\log W_{n,k}(\mu u)}{n\mu}
 \le \frac{\log(1+\mu u)}{\mu}
      -(1-\eta)\min\!\left(\frac{u}{1+\mu u},1\right)
 = (u-1)_+ + O_R(\mu+\eta).
\]
The minimum is Lipschitz, including at the transition.
The error tends to zero regardless of the relative speeds of \(k\to\infty\) and \(\mu\to0\).
In v100 the disjoint copies give \(J(A)^l\le J(\bigcup A_i)\) by forward shifts of vanishing words.
Taking \(l\)-th roots and letting \(l\to\infty\) removes the constant in (12) at fixed \(P,k\) before varying the data.
This is why the finite inequality is available here.

For the other direction, the first \(d\) columns yield \(G_n^*\ge I_d\).
Irreducibility in characteristic zero makes the roots distinct.
The evaluation matrix \(T\) in v66 is Vandermonde, so \(|\det T|^2=|\operatorname{disc}P|\ge1\).
The rows after evaluation are \((\beta^j)_{j<n}\) and have squared norm at most \(n\max(1,|\beta|)^{2n}\).
Their Gram determinant is \(|\det T|^2\det G_n^*\), giving \(\det G_n^*\le n^d e^{2n\mu}\) by orthogonalization.
This avoids any uncontrolled constant depending on \(P\).

The ellipsoid lies in the ball of radius \(1/4\) and projects injectively.
There \(\sum_{j<n}(v_j^{\mathsf T}x)^2\le1/16\) and \(\log\cos(\pi s)\ge-\pi^2s^2\) for \(|s|\le1/4\) by the second derivative bound.
Each masked factor dominates \(w_k\), giving product at least \(e^{-k\pi^2/8}\).
The cube of side \(1/(2\sqrt d)\) in the radius-\(1/4\) ball, pulled back by the positive square root of the Gram matrix, therefore gives
\[
 -\log J_n(p)\le n\mu+\tfrac d2\log n+d\log(2\sqrt d)+k\pi^2/8.
\]
The excess is \(o(n\mu)\) under the size hypothesis of (3), uniformly in \(p\).
Using \(W_{n,k}(\mu u)=(1+\mu u)^nJ_n(p)\ge1\) gives the matching lower estimate \((u-1)_+-o(1)\).

For \(-R\le u\le0\) every factor eventually belongs to \([1/2,1]\).
For their product \(Y\), averaging \(\log(Y/\mathbb E Y)\le Y/\mathbb E Y-1\) gives \(\log\mathbb E Y\ge\mathbb E\log Y\).
Since \(P(0)\ne0\), no \(X^j\) is divisible by \(P\), so each nonzero integer column sends Haar probability onto uniform probability on the circle.
Using \(\log(1-v)\ge-2v\) gives the lower bound \(2u\int_0^1 w_k\) after normalization, with upper bound zero.
For \(0<h<1/2\) the integral is at most \(2h+\cos^{2k}(\pi h)\), which proves the required uniform vanishing by taking \(k\to\infty\) and then \(h\downarrow0\).
There is no independence assumption on the \(x_j\).

### Planar convergence and the order of the choices

On \(|z|\le R\) write \(u=\Re z\).
For \(bR\le1/2\), the modulus of each factor divided by \(1+buc\) is at most \(\sqrt{1+4b^2R^2}\).
Taking products, applying the triangle inequality and then dividing the logarithm by \(nb\) costs at most \(2bR^2\).
Thus \(U\le f(\Re z)+\epsilon\) with \(\epsilon\ge0\) tending to zero uniformly on this compact set, even if \(nb^2\) is large.
A logarithmic singularity is area integrable since \(\int_0^1 r|\log r|\,dr<\infty\).
For each linear factor of \(F(bz)\) with nonzero center value the circle mean of its log modulus is at least the center logarithm by Hay59, even when a zero lies on the boundary.
At a center zero the lower comparison is automatic.
Radial integration gives the area mean inequality on every disk, including those crossing a change of slope.

Inside an affine region put \(H=U-f(\Re z)\).
For a disk \(D\) there with center \(q\) and area \(|D|\), the affine mean identity gives
\[
  \int_D |H|\,dA=2\int_D H_+\,dA-\int_D H\,dA
           \le |D|\big(2\epsilon-H(q)\big).
\]
Real centers give the initial disks.
On the inner disk of radius \(r/2\) one can choose a point for each input with absolute error at most twice its mean absolute error there.
The radius-\(3r\) disk about that point lies within \(7r/2\) of the old center and contains the next radius-\(r\) disk since \(r/2+r+r<3r\).
The estimate thus propagates over finitely many steps in a fixed compact neighborhood.
Every compact subset of the affine regions admits a finite such cover.

At line 170, fix small \(r\) and the finite cover first.
The radius-\(r/2\) disks about the centers shifted by \(3r\) are compactly inside affine regions for small enough \(r\).
For every sufficiently late input and every shifted disk there exists a point \(q\) in it with \(U(q)\ge-1\), since otherwise the integral error there would be at least its area.
The threshold can depend on \(r\), and the point \(q\) can depend on the input.
Local \(L^1\) convergence alone would not give one common point on a whole tail.
For example, list \(m^{-1}\log|1-z/a|\) over finite \(e^{-2m}\)-nets of a closed disk off the real axis for successive integers \(m\).
The unscaled absolute logarithms have uniformly bounded integrals on each compact set by translation and the bounds on \(|a|\).
Yet each point of the disk has values below \(-1\) at arbitrarily late indices.
This illustrates only the distinction in quantifiers.

With the varying \(q\), the radius-\(6r\) disk about it covers the original disk since \(3r+r/2+2r<6r\).
For a common upper bound \(M\ge0\) on the larger neighborhood its integral of \(|U|\) is at most \(36\pi r^2(2M+1)\) by the area mean inequality.
There are \(O(1/r)\) disks and at most two lines.
The limsup of the strip error is therefore \(O(r)\), including the bounded limit function.
The remaining compact pieces lie in the affine regions.
Only after the limsup does \(r\) decrease to zero, proving (4).

### Zeros, counts and the strict-record implication

Factoring \(F(bz)\) places each zero at \(a/b\) with its original multiplicity.
The additive constant integrates to zero against \(\Delta\varphi\).
For the circular mean \(g\) about a scaled zero, the angular second derivative integrates to zero and the radial term is
\[
  2\pi\int_0^\infty \log r\,(r g'(r))'\,dr
     =-2\pi\int_0^\infty g'(r)\,dr=2\pi g(0).
\]
Here \(g'\) is bounded at zero and the outer boundary terms vanish by compact support.
This gives the positive sign, the factor \(1/(2\pi)\) and mass \(1/(nb)\) per zero without a further dilation factor.
Equation (4) permits passage against the bounded compactly supported Laplacian.
The imaginary second derivative integrates to zero, and continuity cancels the terms involving the first derivative of the test function at the breaks.
The slopes of \(|u|\) jump by two at zero, yielding \(L_0/\pi\).
The unit jumps of \((|u|-1)_+\) at both \(-1\) and \(1\) yield \((L_{-1}+L_1)/(2\pi)\).
The only jump of \((u-1)_+\) is one at \(1\), yielding \(L_1/(2\pi)\).

Positivity and a smooth cutoff equal to one on a compact neighborhood bound the masses there uniformly.
Convolution on shrinking disks has uniform error bounded by the modulus of continuity and keeps support in that neighborhood.
Thus the limits hold for continuous compactly supported tests, with no global tightness assertion.
In (2) and (3) the scaled disk about \(1\) meets the line through \(1\) in length \(2r\), has only two boundary intersections there and misses the line through \(-1\) for \(0<r<1\).
Inner and outer continuous cutoffs give \(2r/(2\pi)=r/\pi\).
The laws control fixed scaled neighborhoods and allow individual zeros away from the limiting lines.

If the unrestricted gap fails, the minima of v35 (9) decrease strictly infinitely often towards zero.
Attainment follows from the coefficient bounds \(2\binom ji\) at degree \(j\) and measure at most \(\log 2\).
At a strict decrease below that threshold the leading coefficient has absolute value one and removing a zero root would contradict minimality of the degree.
By additivity a proper factorization would yield a lower-degree factor of positive measure no greater than the minimum.
Changing sign if necessary supplies precisely the inputs of (3).
For record number \(j\) one may take \(k=j\) and then choose \(n\) with \((d\log(4n)+j)/(n\mu)\le1/j\).
For one fixed \(r\), a strictly smaller limsup on even one admissible subsequence of each hypothetical sequence would contradict (3).
The choices may depend on the sequence.
The candidate supplies neither that upper bound nor the existence of shrinking records.
The growing-\(k\) estimate gives no fixed-digit extension of (2).

### Evidence and source limits

The selected input decisions identify the five earlier C933 versions as proved at the interfaces below.
The pre-assessment prefixes of v90 and v35 match the digests in R2039 and R1890.
I use R2039 for the uniform transition at fixed exterior multiplicity.
For v100 the change of the replication link at line 260 accounts for the difference from R2115.
Replacing only `#random` by `#integrals` in that link in memory reproduces the digest of the 13,866 bytes reviewed there.
I use R2115 for the finite-mask theorem, with the finite-length application checked above.
The same-length prefixes of v101 and v66 differ from the digests in R2116 and R2008.
I compared those findings at the matching interfaces and directly checked the current sign, mask and determinant arguments.
No earlier zero law or fixed-polynomial asymptotic remainder supplies a premise here.

I used the two local U inspections without a new reading of the external originals or independent review of their proofs.
Den09, arXiv:0905.0604v1, §1, pp. 1–2, supplies the total logarithm with Haar probability, independently of the disputed height sentence.
For Hay59, TIFR electronic edition, Part I, §1.2, printed pp. 1–4, I accept the centered corollary (1.2) with the real log modulus.
The recorded proof passages resolve the malformed electronic theorem display for this use.
At a center zero the value is \(-\infty\), so the argument never needs that corollary outside its stated domain.

The classical planar fundamental solution identity \(\Delta\log|z-a|=2\pi\delta_a\) at lines 181–189 has no precise attribution in the supplied passages.
The named logarithmic Jensen and bounded convergence steps at lines 125–127 also have no specific source locators there.
Hay59 addresses a different Jensen formula.
The responsible author can complete attribution by checking and citing matching statements at these uses.
The direct calculations above verify all three specializations, leaving no unresolved mathematical premise at these steps.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v102 opening](../../claims/Yin_C_G0933_v102.md#concentration-of-zeros-at-the-transition-in-the-return-probability) | Conditional regime, two observations and interpretation of neighborhoods on the indicated scales. |
| [Finding](#finding) | [v102 statement](../../claims/Yin_C_G0933_v102.md#statement) | All hypotheses, relative limits, normalization, multiplicities, (1)–(3), disk count and strict-record quantifiers. |
| [Finding](#finding) | [v102 balanced estimates](../../claims/Yin_C_G0933_v102.md#balanced) | Both scales, phase removal, evenness, signs, error terms and the finite-length use of the infimum. |
| [Finding](#finding) | [v102 many-digit estimates](../../claims/Yin_C_G0933_v102.md#digits) | Common retention, finite upper estimate, uniform determinant and volume bounds, negative arguments and local uniformity. |
| [Finding](#finding) | [v102 planar convergence](../../claims/Yin_C_G0933_v102.md#plane) | Complex upper comparison, integrability, moving centers, propagation, strip estimate and order of limits in (4). |
| [Finding](#finding) | [v102 zero counts](../../claims/Yin_C_G0933_v102.md#zeros) | Laplacian identity, jump sizes, local masses, continuous tests, disk boundary and scope limits. |
| [Finding](#finding) | [v101 conventions](../../claims/Yin_C_G0933_v101.md#statement) | Monic irreducible input, measure range, balanced weights and finite error. |
| [Finding](#finding) | [v101 signs](../../claims/Yin_C_G0933_v101.md#signs) | Character expansion, common coordinate, kernel and collision identity. |
| [Finding](#finding) | [v101 masks](../../claims/Yin_C_G0933_v101.md#collision) | Support size, masking and both sides of (7) for every finite length. |
| [Finding](#finding) | [v100 finite estimate](../../claims/Yin_C_G0933_v100.md#statement) | Full interval with common probability in (1), uniformity in degree, roots, length and digit count. |
| [Finding](#finding) | [v100 ellipsoid](../../claims/Yin_C_G0933_v100.md#upper) | Projection and pointwise product bound before taking any length limit. |
| [Finding](#finding) | [v100 replication](../../claims/Yin_C_G0933_v100.md#iteration) | Removal of the initial constant in (12) at fixed input and the comparison link at line 260. |
| [Finding](#finding) | [v90 transition](../../claims/Yin_C_G0933_v90.md#statement) | Theorem 1, definition of the infimum and uniform (1) at fixed exterior multiplicity. |
| [Finding](#finding) | [v90 finite lower bound](../../claims/Yin_C_G0933_v90.md#elementary) | Infimum direction and control over intensities including zero. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic polynomial, multiplicities and total measure range. |
| [Finding](#finding) | [v66 remainder matrix](../../claims/Yin_C_G0933_v66.md#gram) | Power basis, initial identity block and Gram determinant notation. |
| [Finding](#finding) | [v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Equation (13) with simple roots and the discriminant lower bound in the application. |
| [Finding](#finding) | [v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment and reduction to monic irreducible inputs with nonzero constant term in (9). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, natural logarithm, Haar probability and the one-variable root product. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, §1.2, centered (1.2), sign, boundary zeros and display qualification. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted measure convention and scope of the sufficient criterion only. |
| [Finding](#finding) | [v101 decision](../../claims/Yin_C_G0933_v101.md#decision-balanced-returns-and-zero-law) | Selected sign and collision arguments and evidence for the balanced return estimates. |
| [Finding](#finding) | [v100 decision](../../claims/Yin_C_G0933_v100.md#decision-averaged-determinant-and-digit-count) | Selected finite-mask and ellipsoid evidence and replication locator change. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of Theorem 1 and its finite lower bound. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Gram and Taylor computations through (13). |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the reduction to strict records. |
| [Finding](#finding) | [R2116](Yin_R_G2116_v1.md#finding) | Independent coverage compared for the balanced kernel, support size and (7). |
| [Finding](#finding) | [R2115](Yin_R_G2115_v1.md#finding) | Independent coverage of v100 (1), ellipsoid and replication, including the locator qualification. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage of v90 Theorem 1, uniformity and the order of the finite and limiting estimates. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage compared for the remainder matrix and the evaluated row bound in (13). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage compared for attainment and the strict decreases in (9). |
