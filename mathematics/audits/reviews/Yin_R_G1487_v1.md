---
author: Yin
---

# Independent review of the two obstructions for the exterior test

<a id="finding"></a>
## Both obstructions hold with one qualification about uniform convergence

At 2026-12-12T17:19 UTC I completed the mathematical inspection for Yin of all four sections of [Yin_C_G0909_v10](../../claims/Yin_C_G0909_v10.md#scales), working-file SHA-256 `F517E978F6918AC80C83AEC5B86C9C143E2B9F94ADB8B134779DB2A863EDD826`.
I was the separate Codex reviewer and took no part in development or repair.
I received the fixed candidate and review instructions without proposer discussion, defenses or prior verdicts on v10.
I formed my findings from the mathematics, the required project arguments and the source evidence before comparing the applicable earlier project reviews.
The delegation credit at line 12 is outside mathematical verification.

**Both obstructions hold.**
I support (1)–(4), the signed reconstruction with the specified tie rule and the first absolute moment conclusion.
**I reject an unqualified assertion of nonuniformity in \(m\) at line 133.**
For each fixed realization (3) converges uniformly in all positive integers \(m\).
There is no uniform rate over unrestricted realizations, even at \(m=1\).
If the sentence only disclaims a supplied quantitative rate, that limitation is valid.
An adoption covering the literal separate impossibility in \(m\) would exceed this finding.
The source identifications below also supplement omissions in v10.
This review makes no adoption or [Task completion](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) decision.

### Specialization and logarithmic integrability

With \(t=r_0\) the exponents are \(0,L^{j-1}\) and their reflections about \(L^t/2\), including \(L^t\) opposite zero.
Since \(L^{t-1}<L^t/2\), the two sets are disjoint and the reciprocal integral polynomial is monic of length \(2(t+1)\).
A fixed nontrivial character integrates to zero on the specialized circles eventually, since its frequency is a nonzero polynomial in \(L\).
Uniform trigonometric approximation passes this conclusion to convergence of continuous test integrals against the probability measures.

For a nonzero integer polynomial of length \(B\) with \(a\le B\) terms, its circle supremum lies in \([1,B]\) by coefficient extraction and the triangle inequality.
For \(a>1\), Theorem 2.1 of Bownik and Speegle, p. 556, applied on one period with imaginary exponents gives
\(\nu\{|P|<e^{-v}\}\le A_0 e^{-v/(a-1)}\) for \(v\ge0\), including null sublevel sets.
Integration against \(2v\,dv\) bounds the negative logarithm's second moment by \(2A_0(a-1)^2\), also valid for one term.
The positive part costs at most \((\log B)^2\).
This is exactly the degree-independent part of G0147 v203 needed here, with normalized Haar measure.

For \(f=\log|U|\), the continuous functions \(\max(f,-R)^2\) increase to \(f^2\) as \(R>0\) increases.
Their integrals inherit this bound from the specialized circles.
On either space the truncation error in a pairing with a test \(g\) costs at most \(\|g\|_\infty\int f^2/R\), using the corresponding pullback on the circle.
Thus every fixed **continuous** multiplier is allowed in the logarithmic limit.
Boundedness alone suffices for the error estimate.
No convergence against arbitrary discontinuous tests is needed.

For \(A\ne0\) the linear factor in \(y\) has its zero on the circle and log mean \(\log|A|\).
The set \(A=0\) is null by the last coordinate, and absolute integrability of \(f\) justifies the iterated integral and gives integrability of \(\log|A|\).
With \(B_0=1+\sum_{j<t}x_j\), the next mean is \(\log^+|B_0|\), also zero at \(B_0=0\) by direct evaluation.
These statements use Hay59 (1.2) with boundary zeros allowed.
Near all ones \(|B_0|>1\) since \(t\ge2\).
Concavity applied to \(|A|^2\) gives the upper bound \(\tfrac12\log(t+1)\) by orthogonality.
The monic root formula with multiplicities now gives nonempty admissible exterior lists for large \(L\) and exactly the claimed limit of \(\mu\).

### Uniform phase estimates and the band in (1)

At the specified point \(q=(t+i)/(1+t^2)\).
The Hessian of \(\log A\) has the diagonal contribution \(-qI\) and the rank-one term \(q^2{\bf1}{\bf1}^{\,t}\).
Taking imaginary parts gives the stated transverse eigenvalue and the longitudinal value \(-1/(1+t^2)+2t^2/(1+t^2)^2\).
The Hessian \(H\) of \(\psi\) there is indefinite and invertible for every \(t\ge2\).
Fix the chart and bump once for that \(t\).
On the larger convex ball, integrating the Hessian along the segment gives
\[
 \big|\nabla\psi(\theta+v)-\nabla\psi(\theta)-Hv\big|
 \le \tfrac12\sigma_{\min}(H)|v|.
\]
This controls the gradient of the difference divided by \(|v|\) from below without any definiteness assumption.
The same segment formula bounds its derivatives uniformly from above to every required order.

Extend the bump by zero in the chart and use Euclidean differences in the squared integral.
The product of translated amplitudes has uniform derivative bounds and the twist contributes only a factor of modulus one depending on \(v,a\).
For \(k|v|\le1\) use the trivial bound, including \(v=0\).
Otherwise repeated integration by parts on the overlap gives the stated decay with no boundary term.
The integral of \((1+k|v|)^{-s}\) is \(O_{s,t}(k^{-t})\) for \(s>t\), giving the square root in (2) uniformly in all \(a\).
Outside the cutoff the normalized phase has gradient of length at least \(1/2\) and uniformly bounded derivatives of each positive order.
Summing \(O_{s,t}(|a|^{-s})\) gives \(O_{s,t}(k^{t-s})\), sufficient for every \(D\) with the same \(C_t\).
Haar normalization only contributes fixed powers of \(2\pi\).

On the bump \(U=A(1+ye^{i\psi})\).
The negative \(k\)-th coefficient in \(y\) of its logarithmic modulus is \((-1)^{k+1}e^{-ik\psi}/(2k)\).
Radial approximation gives this boundary identity in \(L^2\) by square summability of \(1/k\) and pointwise convergence off the zero.
Thus the phase cancels exactly, giving magnitude \(I/(2k)\) for \(I=\int\chi>0\).
The Fourier tail costs \(O_t(k^{-2})\) by (2) and the log first moment.
Take \(M\) large enough for a loss at most \(I/(8k)\), then choose \(L\) for a further loss at most \(I/(8k)\) on each of the finitely many truncated tests.
This gives \(c_t=I/4\) independently of \(M,L,k\).
No estimate uniform in a growing test family is inferred from weak convergence.

One can also take \(L-1>4C_tM\).
Successive reduction modulo \(L\) forces equality of every digit of two coincident frequencies, then equality of \(k\).
The lower digits contribute at most \(2MC_t L^t/(L-1)\) in modulus.
The indicated band is therefore positive and meets at most four dyadic blocks.
Reciprocity identifies the roots with the bases as multisets.
Reflection changes only the constant logarithmic term, and reality of the coefficients makes the boundary logarithm even.
Consequently the integral against either \(z^{\pm m}\) is \(-c_m/2\).
For each \(k\), its truncated pairing is bounded by \(\tfrac12\sup_a|b_{k,a}|\sum_a|c_m|\) over the selected digits.
Summing the resulting lower bounds \(\gg_t k^{t/2-1}\) gives \(\gg_t M^{t/2}\).
The number of selected pairs \((k,a)\) is \(O_t(M^{t+1})\).
Hölder on this set costs at most \(O_{t,p}(M^{(t+1)(1-1/p)})\) times \(Y_p(c)\), including \(p=1\).
The exponent \((t+1)/p-t/2-1\) is positive exactly in the claimed range among \(p\ge1\).

### Transfer through the integer correction

For the reversed realization, successive formal cancellation in \(1+z\mathbb Z[[z]]\) gives integral Euler exponents \(e\) and comparison of negative logarithms gives \(Je=c+r\).
The coefficient at dilation \(a\) of \(JK=KJ\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)\).
Hence \(b=e-\lfloor u+1/2\rfloor=Kc+\epsilon\) is integral, \(|\epsilon|\le|Kc|\) even at ties and \(h=Jb-c\).
Parseval gives \(\|c\|_2^2=2\|\log|P_L|-\mu\|_2^2=O_t(1)\).

On any finite prefix let \(H_0\) count the nonzero \(b\)'s.
For indices \(i,j\) of this support the row Gram entries of \(K\) and column Gram entries of \(J\) are bounded in modulus by \(\zeta(2)\gcd(i,j)^2/(ij)\), summing respectively over common divisors and common multiples.
In LR17b, Theorem 5, take the full sum at the distinct ordered indices with the mean-zero sawtooth \(\{x\}-1/2\).
Its harmonics \(-1/(2\pi i n)\) give inner products \(\gcd(i,j)^2/(12ij)\).
This bounds the unnormalized gcd matrix on Euclidean space by \(O((1+\log\log(3+H_0))^2)\), treating small sizes entrywise.
The extra normalization in the separate display (4) of that source is irrelevant.
Taking absolute test coefficients and square roots gives
\(\sqrt{H_0}\le\|b\|_2\ll_t1+\log\log(3+H_0)\) by \(|b|\le2|Kc|\).
Since \(1+\log\log(3+H_0)\ll H_0^{1/4}\) for \(H_0>0\), both \(H_0\) and \(\|b\|_2\) are bounded independently of the prefix.
Then \(\|b\|_1\le\sqrt{H_0}\|b\|_2\) is bounded as well, including empty support.
Increasing the prefix gives the full bound without a crossing or small-measure hypothesis.

Each column of \(J\) has quadratic norm \(\sqrt{\zeta(2)}\) and block absolute sum at most \(1+\log 2\) by the harmonic sum on a factor-two interval.
Thus \(\|h\|_2=O_t(1)\) and \(Y_p(Jb)=O_t(1)\), so the lower bound for \(Y_p(c)\) forces divergence for \(h\).
For \(1\le p<q'<2(t+1)/(t+2)\), the block gap \(d\ge0\) restricts the dilation to \(2^{d-1}<a<2^{d+1}\).
The kernel has \(\ell^s\) norm at most \(4\cdot 2^{-d(1/p-1/q')}\) for \(1/s=1+1/q'-1/p\).
In v7 (10) the three reciprocal Hölder exponents sum to one, each pair of factors occurs once after summing over products, and the zero reciprocal exponent is omitted at \(p=1\).
Geometric summation gives \(Y_{q'}(h)\ll_{p,q'}Y_p(\epsilon)\).
This uses the global block estimate and proves the second divergence on the same sequence.
The choices of increasing \(L=L(M)\) work simultaneously for all the stated \(p\).
For \(t=6\) the endpoint is \(7/4\) and \(\log(7)/2<1\).
The endpoints tend to two with \(t\), with no uniform bound on the measure interval asserted as \(t\) varies.
Neither endpoint divergence nor divergence on the strict prefix follows.
Indeed the mixed cost is bounded here by \(\|h\|_2\), and the measures stay away from zero.

### Signed averages and the exception at line 133

After stripping monomials and all cyclotomic factors, reversal still gives a constant-one integral polynomial.
The power sums \(T_n\) are integers since they are the coefficients of the negative logarithmic derivative of this polynomial multiplied by \(z\).
Replacing only the exterior bases gives \(C_n=T_n-nr_n\), counting all multiplicities.
With \(d\) the remaining degree,
\[
 (Kc)_j=\frac1j\sum_{a\mid j}\mu_{\rm M}(a)C_{j/a},
 \qquad |\epsilon_j|\le |(Kc)_j|\le d\tau(j)/j .
\]
Thus for fixed \(m\) the strict half bound holds eventually at \(j=\ell m\), and integrality gives \(\epsilon_{\ell m}=-(Kc)_{\ell m}\).
For \(\ell\nmid m\) the divisors \(a,\ell a\) with \(a\mid m\) have opposite Möbius weights, giving exactly the sign and factor \(1/m\) in v10.
For each fixed \(a\mid m\) the interior powers vanish and the circle bases raised to \(m/a\) remain nontorsion.
Green and Tao, Theorem 7.1, p. 560, applies to each corresponding irrational circle translation from zero with the real and imaginary character tests.
Taking the first \(\pi(X)\) primes is exactly the required normalization.
The finitely many exceptions disappear, proving (3).
Since \(u_m+(Kc)_m\) is integral, reducing the **negative of the limit** into \([-1/2,1/2)\) recovers \(\epsilon_m\), including ties.
This does not require continuity of rounding at a half-integer.

Write \(A_X(m)\) for the average in (3).
For every prime, including divisors of \(m\) and all rounding exceptions,
\[
 |\ell\epsilon_{\ell m}|\le d\tau(\ell m)/m\le 2d\tau(m)/m,
 \qquad
 |A_X(m)-(Kc)_m|\le 3d\tau(m)/m\le 6d/\sqrt m
 \quad(X\ge2).
\]
The last bound uses divisor pairing.
For a fixed realization this controls the tail uniformly in \(X\), while (3) controls every finite set of \(m\)'s simultaneously.
Hence \(\sup_{m\ge1}|A_X(m)-(Kc)_m|\to0\).
This gives a realization-dependent modulus of convergence without an explicit effective estimate for the finite set.
It contradicts a separate impossibility of uniform convergence in \(m\).

To test uniformity across realizations for any fixed \(m\), take \((z^m-2)^b\) with integer \(b\ge1\).
The reflected sums vanish at proper divisors of \(m\) and \(C_m=bm/2\), so \((Kc)_m=b/2\) while \(|A_X(m)|\le X/2\).
This rules out uniformity across unrestricted inputs.

For a test of the same quantifier at bounded length and \(m=1\), use the polynomial at line 146 with **even** \(n\ge6\) instead.
The winding and signs checked below still give a simple exterior \(\beta\), its inverse and simple circle roots.
The same torsion calculation now allows exactly \(-1\), since the vanishing case forces \(\xi^2=1\) and the other case requires \(6\mid n+1\).
Indeed \(U_n(-1)=0\) and \(U_n(1)=-2\).
Removing \(z+1\) raises the first trace from two to three.
Since \(\beta-2=(2\beta-1)/\beta^n\to0\), the stripped \(c_1=3-\beta+\beta^{-1}\) tends to \(3/2\).
Yet for every fixed prime \(\ell\), \(\ell\epsilon_\ell\to 1/2-2^{-\ell}\) by substituting the limit \(2\) in \(u_\ell\), since \((2^\ell-2)/\ell\) is integral and the residual is strictly inside the rounding interval.
For each fixed \(X\) the limiting discrepancy is therefore at least one, although the original realizations have length six and \(\mu<1\).
This even-delay test concerns line 133 only.

For (4) the centered observation eventually equals \(-C_\ell\).
The interior part is negligible in every fixed moment for this fixed polynomial.
In the circle sum squared in modulus the \(s\) diagonal terms are one and every off-diagonal ratio is nontorsion under the stated assumptions.
The averages of those terms vanish by the same prime theorem, also giving the asserted zero limit for \(s=0\).
Neither (4) nor the absolute-moment argument uses line 133.

### Irreducibility and absolute cost

For \(n=6j+1\ge7\), the numerator of the circle quotient has \(n\) zeros inside and the denominator has one.
On the unit circle the quotient is unimodular and the lifted argument has net increase \(2\pi(n-1)\), so it takes the direction \(-1\) at least \(n-1\) distinct times in one circuit.
Only this winding argument from G0147 v140 is used, with no delay threshold or proportion restriction.
Direct evaluation gives \(U_n(2)=-3\) and \(U_n(5/2)=(5/2)^n/2-4>0\).
The positive root and its reciprocal exhaust the degree with the circle roots, proving simplicity.

For a torsion zero \(\xi\), the displayed algebraic integer at line 150 has all conjugates of modulus at most one.
Vanishing would give \(\xi^2=1\) and \(\xi^{n+1}=-1\), impossible since \(n+1\) is even.
Otherwise its nonzero integral norm forces equality in the triangle inequality, so \(\xi^{n+1}=1\) and \(\xi+\xi^{-1}=1\).
This requires order six, whereas \(n+1\equiv2\pmod6\).
The monic factor containing \(\beta\) has unit constant term, so the product of its root moduli forces inclusion of the sole interior root.
Kronecker applies to any remaining monic integral factor with nonzero constant term and only circle roots, contradicting torsion exclusion.
This proves irreducibility, degree \(n+1\ge8\), the Salem signature, length six, \(\log 2<\mu=\log\beta<1\) and the uniform quadratic bound by v8.

A splitting-field automorphism preserves the property that a product of integer powers of the selected roots is torsion.
Transitivity sends any chosen root to \(\beta\), and only its omitted inverse goes to \(\beta^{-1}\).
Moduli then force the chosen exponent to vanish.
This handles all integer exponents and also ratios within the same pair.
The two real roots have distinct moduli different from one, so (4) applies.

Every nonconstant Laurent monomial of the chosen roots is nontorsion, so the prime averages of the two finite moment expansions equal the Haar moments in the limit for fixed \(n\).
The reflected interior contribution is \(2\beta^{-\ell}\).
For \(s=n-1\) and \(r=s/2\), each independent \(z+\bar z\) has mean zero and moments \(2,6\) of orders two and four.
The sum gives \(s\) and \(6r+24\binom r2=3s^2-3s\).
For \(Z=|\ell\epsilon_\ell-c_1|\), Hölder for the finite prime probabilities gives
\((\mathbb E Z^2)^{3/2}\le\mathbb E Z\,(\mathbb E Z^4)^{1/2}\).
Taking the lower limit yields at least \(\sqrt{s/3}\) for the first moment.
The trace is two, so \(c_1=2-\beta+\beta^{-1}\) has modulus below \(1/2\).
Consequently even the uncentered absolute mean has lower limit at least \(\sqrt{s/3}-1/2\).
This diverges as the degree grows **after** the prime limit and rules out the absolute-value shortcut without ruling out signed cancellation.

### Source completeness and earlier coverage

I checked the retained statements and accepted the applications above of BS13 Theorem 2.1, LR17b Theorem 5 (arXiv:1408.2334v1), GT12 Theorem 7.1 and Hay59 (1.2) at statement and applicability depth.
I checked the elementary root-squaring proof in MV226, version 1.0 at 25cfec7, Section 3.
Repetition in the finite coefficient box permutes powered nonzero roots and forces torsion.
Tao26, Section 3, Lemmas 3.1 and 3.3, pp. 9–12, identifies the classical decay estimates in dimension \(t\).
Its earlier two-dimensional application supplies no blanket uniformity for all twists here.
The difference argument above verifies the needed uniformity directly, independently of any leading coefficient in the source.
I did not audit the original external proofs of the analytic estimates or the prime theorem.

Two classical identifications are absent from the candidate and should accompany the corresponding uses.

* At lines 34–46 the scalar limit is a case of Lawton's theorem as stated in [Deninger, Theorem 14, p. 12](../../literature/pdf/Den09.pdf#page=12).
  The shortest nonzero integer relation on \((1,L,\ldots,L^t)\) has sup norm \(L\) by successive reduction modulo \(L\) and the relation \((-L,1,0,\ldots,0)\).
  The theorem concerns the fixed Laurent polynomial and supplies no weighted logarithmic pairing.
* At lines 157–160 the joint independence is the result attributed to Salem with argument credited to Pisot in [Dubickas, p. 863, paragraph before Lemma 5](../../literature/pdf/Dub23.pdf#page=2).
  Rational independence of \(\pi\) and the selected angles is equivalent to the claimed absence of torsion products, also after changing representative signs.
  Lemma 5 alone concerns individual angles.

Both steps have direct proofs in v10, so these are attribution omissions with verified locators and no unresolved mathematical reliance.
I also checked [Smyth, pp. 1–2 and Section 3.1, p. 6](../../literature/pdf/Smy15.pdf#page=6) for the Salem definition and the classical construction with seed \(z-2\).
Its sufficiently-large-delay assertion alone would neither remove cyclotomic factors nor cover every specified \(j\).
The ordinary integer-time law in Section 3.4 supplies no prime-time conclusion.
I did not check Lawton's original proof or Salem's monograph.

For trigonometric density I checked the approximation step in the proof of [Tao10, Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl).
For the sequence and Hilbert space inequalities I checked [Keh25](../../literature/pdf/Keh25.pdf#page=11), Theorem 1.40, Remark 1.42, Proposition 5.3 and Lemma 5.27 on the relevant closed span.
The Young inequality attribution in v7 (10) agrees with [R1483](Yin_R_G1483_v1.md#finding) at Morneau-Guérin, Theorem 1.1, p. 108, on the discrete positive rationals with zero extensions.
I checked the local convolution proof without reopening that remote reference.

After deriving the interfaces I compared [R1483](Yin_R_G1483_v1.md#finding), [R1484](Yin_R_G1484_v1.md#finding), [R1480](Yin_R_G1480_v1.md#finding), [R1439](Yin_R_G1439_v1.md#finding), [R0562 v1941](Yin_R_G0562_v1941.md#finding) and [R1394](Yin_R_G1394_v1.md#finding) at the scopes bound below.
The v8 singleton qualification is immaterial because these realizations are monic integral from the outset.
Only the Haar version of the moment estimate is used.
I found no circularity or other unresolved premise at the required scopes.
This is an agent proof review, with no assertion of formal verification, novelty, or coverage of subsequent changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0909_v10.md#scales) | Statement of (1), lengths, quantifiers, measure ranges, specialization and logarithmic limit, including the scalar attribution above. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0909_v10.md#phase) | Full proof of (2) and completion of (1), all twists, cutoffs, Fourier signs, band size, both transfers and endpoint exclusions. |
| [Finding](#finding) | [Primes](../../claims/Yin_C_G0909_v10.md#primes) | Statement and proof of the prime splitting, (3), half-open recovery and (4), with the explicit adverse finding on line 133. |
| [Finding](#finding) | [Absolute cost](../../claims/Yin_C_G0909_v10.md#cost) | Statement and proof for all stated delays, irreducibility, joint independence, second and fourth moments and centered and uncentered absolute costs. |
| [Finding](#finding) | [Exterior test](../../claims/Yin_C_G0909_v8.md#test) | Multiset, admissibility, measure, reflection difference, rounding and divisor conventions only. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Necessity from a realization, reversal, Euler integrality and divisor bound at all indices. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0909_v8.md#scales) | Strict truncation and mixed cost for comparison with the obstruction only. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0909_v8.md#controls) | Full bounded-length estimate, integer domination and inversion on arbitrary prefixes. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected bases, Fourier normalization, divisor inverses and block convention. |
| [Finding](#finding) | [Integer corrections](../../claims/Yin_C_G0909_v7.md#integers) | Restricted maps in (9) using domination alone and dyadic convolution (10) including input exponent one. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G0147_v203.md#moment) | Single integer polynomial, normalized arclength and degree-independent small-value integral. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Integral recursive exponents and inversion only. |
| [Finding](#finding) | [Gram estimates](../../claims/Yin_C_G0904_v227.md#integer) | Absolute row and column Gram entries and support bootstrap. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G0147_v140.md#roots) | Circle preimage count for the linear seed alone. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Measurable-set estimate for imaginary frequencies, absolute constant and arbitrary degree. |
| [Finding](#finding) | [Gcd matrix](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 at arbitrary distinct dilations, sawtooth inner product and Euclidean normalization. |
| [Finding](#finding) | [Circle mean](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen identity including boundary zeros, with the zero-center linear case handled directly. |
| [Finding](#finding) | [Phase estimates](../literature/Tao26/Yin_U003.md#tao26-u003) | General dimension decay statements and limits of source uniformity, with local proof of (2). |
| [Finding](#finding) | [Prime rotations](../literature/GT12/Yin_U001.md#gt12-u001) | Fixed irrational circle rotation on all primes, applied to powers, ratios and nontrivial Laurent monomials. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral factors with nonzero constant and all roots in the closed disk. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicities and leading coefficient. |
| [Finding](#finding) | [Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree, integrality, unique exterior conjugate, reciprocal and circle pairs. |
| [Finding](#finding) | [Specialization](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 for the scalar limit only, attribution. |
| [Finding](#finding) | [Salem construction](../literature/Smy15/Yin_U002.md#smy15-u002) | Section 3.1 for the classical family only, attribution. |
| [Finding](#finding) | [Salem angles](../literature/Dub23/Yin_U001.md#dub23-u001) | Joint independence modulo torsion, attribution and hypothesis match only. |
