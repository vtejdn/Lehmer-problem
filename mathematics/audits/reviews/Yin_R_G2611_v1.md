---
author: Yin
---

# New generators modulo the old lattice

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-29T07:53 UTC I found (1)–(4) and the supporting argument of [C345 v1028](../../claims/Yin_C_G0345_v1028.md#statement) valid at their stated quantifiers.
The inspected file before assessment had SHA-256 C04FBB9C796430E5014F434AD2D3DF5EA96748EC276E2EC59FF9B9B997CDF6F7.
Yin is the record author.
I worked as a separate Codex reviewer with no role in developing or repairing the argument.
I received the fixed claim and the scope of the review, read its proof and the necessary mathematical passages, and reported initial findings before reading assessments, source records or earlier reviews.
I received no development discussion, defense or earlier verdict.

### The two relative changes

Some nonzero exponent of the fixed support must give \(b_i\), so \(1\le b_i\ll_P\|e_i\|_\infty=o(J_i)\).
The normalized denominators used to derive (2) have constant one, and their inverses preserve integrality.
Division of the discrepancy by \(f_{0,i}\) gives the coefficient \(\Delta_i/p_i\), while division of its negative by \(1-f_{0,i}\) gives \(-\Delta_i\).
In C917 v64 (2) the two integral rows are nonzero at zero and the determinant is \(-A_iP_i-B_iQ_i=A_iQ_i(f_i-f_{0,i})\).
Its order is \(J_i\) and its leading coefficient is a nonzero integer.
The six costs sum to \(\mu_i\).
I verified the digest of the 16,005 bytes of mathematical text in v64 under the normalization of R2606 and used its independent coverage of (2).
The maximum of the two products for \(U_i\) costs at most the sum of the two log maxima plus \(b_i s\) after monomial removal.
Both sum coordinates for \(V_i\) cost at most an additional \(2\log 2\) together.

I reconstructed the Euler estimate from v1027 without assuming a decision on that claim.
For either quotient with first order \(j\), put \(M=2L\), \(N=Mj\) and \(R=e^{-1/N}\).
Eventually \(J_i/2\le j\le J_i\), so \(N\ge LJ_i\) and the height at \(R\) is \(O(\log(2M))\).
Each radial log mean is nonnegative by Jensen and their sum is at most \(\mu_i\) by monotonicity and the zero measures of the old factors.
Hence the real log ratio has \(L^1\) norm \(O(\log(2M))\).
The product \(D\) of the reflection ratios has constant one and \(\|D-1\|_2^2\le e^{2\mu_i}-1\), including circle roots left unreflected.

In v904 (12) the two differentiated reflection terms use bounded factors, and the remaining derivative uses twice the positive Fourier coefficients of that real log ratio.
The second differences of the cutoff symbols at scale \(B\) sum in absolute value to \(O(1/B)\), giving an integrable kernel bound \(O(\min(B,1/(B\theta^2)))\) on \([-\pi,\pi]\).
The cutoffs therefore cost \(O(\log(2M))\) each in (13).
Summing the telescoping cutoffs from \(j\) to \(2^{\lceil\log_2 M\rceil}j\) and removing \(R^n\) through \(N\) costs \(O(\log^2(2M))\) in all.
For the first \(h\) occupied indices let \(S_h\) sum the absolute Euler exponents there.
The shifted coefficient vectors of \(D-1\) enter with derivative ratios at most one, damping reversal at most \(e\) and total logarithmic coefficient mass at most \((1+\log M)S_h\) through the last index.
The resulting correction costs \(O(\sqrt{\mu_i}\log(2M)S_h)\) in \(L^2\).
Möbius inversion through multiplier \(M\) misses no divisor since the input begins at \(j\).
It costs another factor \(1+\log M\) and makes those integers the first \(h\) nonzero coefficients in order.
Writing \(a_{n_k}\) for the Euler exponent of rank \(k\), the ordered inequality gives
\[
 \sum_{k\le h}\frac{|a_{n_k}|}{k+1}
 \le C_1\log^3(2M)+C_2\sqrt{\mu_i}\log^2(2M)S_h .
\]
For fixed \(M\), choose \(h_0\le\exp(C_3\log^3(2M))\) with harmonic sum exceeding twice the first term.
Since \(S_h\) is at most \(h+1\) times the weighted sum, the error absorbs for \(h\le h_0\) eventually.
Integrality excludes \(h_0\) occupied indices and then bounds their total mass as in (5).
This permits a nonunit discrepancy and an onset depending on \(L\).

### Stabilization and transfer

The integer pairs and their counts have finite choices on each half-scale interval by (5).
Both marked positions stabilize, as do the signs of all finite relations with the old coordinates on one diagonal subsequence.
The old embedding is injective by eventual separation and the least monomial of \(P\) stabilizes by the same sign tests.
Thus \([b_i]\) is old, and both marked positions project to the same class of weight one.
For every positive depth the bound on interval \(m\) grows as \(\exp(o(m))\), while the kernel in (7) decays exponentially in \(m\).
Absolute binomial and logarithmic expansion gives the claimed convergence, nonvanishing and uniform decay of the nonconstant parts.

For fixed real \(L\ge1\) the actual prefix uses at most \(\lfloor 2L\rfloor\) factors from finitely many intervals.
The union with all formal words of weight at most \(L+1\), enlarged to include every representation of each listed sum, is finite by local finiteness and the weight lower bound one.
Eventual equality on this list preserves cancellations even at weight \(L\), and sums above \(L+1\) cannot enter the prefix eventually.
Fixed old shifts cost \(o(J_i)\), so a larger fixed prefix transfers the row identity at each individual class.
In (8) the domain property forces simultaneous vanishing or simultaneous nonvanishing.
The logarithm at any occupied Euler label either witnesses a sum of support elements or entails a smaller occupied label dividing it by an integer at least two.
This proves the reverse semigroup inclusion by induction for both products.
Projection preserves sums, and splitting any decomposable element decreases the weight of each child by at least one.

### Characters, lifts and the count

When adjoining a generator to extend an old phase, its circle value is free if no positive multiple lies in the subgroup.
Otherwise a root for the least such multiple satisfies all relations.
The quotient can have torsion.
On each finitely generated subgroup the full finite character group detects every nonzero torsion element, while a sufficiently fine cyclic grid detects the nonzero free coordinates of a finite test list.
Individual extensions followed by weak compactness on the compact metrizable dual preserve zero means for the exhausting tests.
This gives orthogonality for whole cosets, including distinct cosets of equal weight.

Equation (9) makes both omitted values impossible, and \(f/(f-1)\) is finite and omits the same values.
On a common far right half-plane for each fixed fiber, the absolute nonconstant sums are small enough for reciprocal and inverse composition.
Their higher terms cannot contribute to a primitive class.
After factoring out the character and exponential in (10), the three linear coefficients are \(U_\alpha,V_\alpha,U_\alpha-V_\alpha\), multiplied in the lift by \(h_0/\Pi'(0)\).
The simply connected domain gives the unique extension of the specified lift.
Boundedness gives locally uniform subsequential compactness, and agreement on the common half-plane fixes every limit as the phases converge.
Thus integration against a conjugate character is legitimate and holomorphic by bounded contour integration.
Continuation gives (11) before any limiting operation at zero.
For each finite set the squared norm of the orthogonal projection is at most one.
Letting \(t\downarrow0\) in that finite sum and taking the supremum proves (12) using Hempel's bound at the actual complex center.

Clearing \(Q\) gives the multipliers \(T,-P,Q\) in row order.
Choosing one of largest modulus leaves the absolute log ratio \(l_2-l_3\) even at ties.
Every nonzero \(W_\alpha\) has integrable log modulus of nonnegative mean by successive Jensen inequalities retaining a nonzero extreme integer coefficient.
For a finite set of size \(k\), the log of its Euclidean norm has mean at least \(\tfrac12\log k\) by the geometric mean bound.
All quantities used in (13) are thus integrable after taking logs, up to null sets.
Since the three old means vanish, \(\int(l_2-l_3)=\int(l_1+2l_2)\le3H\).
Concavity gives \(\sqrt{k}e^H\le2(L_0+3H)\).
The beta expansion in C965 v4 has \(a_n\le21/32\) for \(n\ge2\), so the tail of \(S\) is at most \(7/48\) and \(L_0=S^2/(\sqrt2\,\pi)<9/2\).
The function \((9+6H)e^{-H}\) decreases from nine for \(H\ge0\) and is less than one at \(7/2\).
The marked class is primitive, so the finite subset bounds give \(1\le N\le80\) and \(H<7/2\).
Every defining label differs from a sum of these representatives by an old element.
Finite generation and torsion-freeness give freeness, and weight one adds a rationally independent direction.

### Source evidence and limits

I accept the statements and conventions at the recorded source scopes below.
In particular JKS24 allows arbitrary later complex coefficients, KRS11 covers all three holomorphic disk maps, and the lifting and beta inputs in R1504 apply to a simply connected half-plane and positive arguments \(1/4,1/4\), respectively.
I found no outstanding source issue at these uses.
I used the recorded source inspections without reopening the original publications or auditing the original proofs.
I did not review the other conclusions of v1027, reprove the full row height theorem, or assess Task completion.
The claim supplies eventual recovery for each fixed truncation on one subsequence and leaves control of old coordinates and unrestricted specialization open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1028.md#statement) | All assumptions, quantifiers, (1)–(4), rank and truncation limits. |
| [Finding](#finding) | [Relative changes](../../claims/Yin_C_G0345_v1028.md#relative) | Orders, normalized quotients, heights and (5) for both products. |
| [Finding](#finding) | [Group](../../claims/Yin_C_G0345_v1028.md#group) | Joint subsequence, old lattice, weights, (6)–(7) and character convergence. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0345_v1028.md#transfer) | Finite words, cutoffs, cancellations, shifts, (8) and both semigroup inclusions. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0345_v1028.md#fiber) | Extensions, torsion, character measure and all three rows of (9)–(10). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0345_v1028.md#bessel) | Local inverse, continuity, primitive coefficients, continuation and (11)–(12). |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0345_v1028.md#count) | Phase selection, (13), logarithmic means, strict bounds, generation and rank. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G0917_v64.md#separate) | Integral triples in (2) at the determinant order and variable radius. |
| [Finding](#finding) | [Row review](Yin_R_G2606_v1.md#finding) | Current mathematical text and coverage of the separate height inequality. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents from the residual coefficient. |
| [Finding](#finding) | [Cutoffs](../../claims/Yin_C_G0345_v904.md#prefix) | Reflection, derivative and dyadic multiplier estimates (11)–(13). |
| [Finding](#finding) | [Euler estimate](../../claims/Yin_C_G0345_v1027.md#euler) | Reconstruction of (4) with a supplied height bound and arbitrary nonzero initial integer. |
| [Finding](#finding) | [Phase comparison](../../claims/Yin_C_G0345_v1027.md#phases) | Stabilization, local finiteness and absolute binomial expansion. |
| [Finding](#finding) | [Lift comparison](../../claims/Yin_C_G0345_v1027.md#bessel) | Coefficient extraction and continuation in (12)–(13) with a changed center and character space. |
| [Finding](#finding) | [Ordered group comparison](../../claims/Yin_C_G0147_v197.md#limit) | Character orthogonality only, with the quotient construction checked here. |
| [Finding](#finding) | [Successive Jensen inequalities](../../claims/Yin_C_G0345_v1026.md#least) | Integrability and the extreme coefficient lower bound. |
| [Finding](#finding) | [Beta bound](../../claims/Yin_C_G0965_v4.md#three) | Expansion, tail and strict upper bound for the gamma constant. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), radial means and circle zeros. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), pp. 3–4, integer period and rank weights. |
| [Finding](#finding) | [Disk covering](../literature/KRS11/Yin_U001.md#cover) | Ideal triangle in §2.3, p. 5, with three omissions. |
| [Finding](#finding) | [Hempel estimate](../literature/KRS11/Yin_U001.md#hempel) | Derivative at zero for any allowed center, p. 6 after Corollary 2.7. |
| [Finding](#finding) | [Inspection](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and actual statement coverage. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 §1.3, Propositions 1.33–1.34, and Nat26 (5.12.1). |
