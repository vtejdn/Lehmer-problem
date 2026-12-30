---
author: Yin
---

# Independent review of logarithmic tangent sums on finitely many bands

## Finding

I found no mathematical gap in (1), (2), (3) or (3a) of [C996 v2](../../claims/Yin_C_G0996_v2.md#statement) under the stated hypotheses.
The estimates are uniform over the allowed covers, frequencies and multiplicities.
I found one incorrect transcription in the source audit for Als26b, detailed below.
The rendered original supplies exactly the convention used in the proof.

I performed this review for Sheng Yin at 2026-12-30T09:40 UTC as a fresh, isolated Codex reviewer with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0996_v2.md` with SHA-256 `F95A457EC74E18B7A686F2EA8CEF5FE05D8863C6160A3F625910C518703B7700`.
I received the fixed assignment, mathematical setting and startup facts without development dialogue or defenses.
I formed my initial findings from the candidate, mathematical bodies of its inputs and relevant original passages with assessment histories and prior findings withheld.
I then compared the selected input decisions, review evidence and local source audits with those findings.
This is an intermediate proof review and makes no Task or adoption decision.

### Harmonics and the choice of band

On the probability circle the real part of the radial logarithm has limiting coefficients \(-1/(2|n|)\) for \(n\ne0\) and mean zero.
Square summability gives the \(L^2\) limit, identified off the singularity by the radial limit.
Subtracting the half-period translate before dilation doubles the odd coefficients and kills the even ones for every positive integer \(r\).
Thus (4) retains the positive and negative frequencies for every parity of \(r\).
The \(L^2\) tail after \(N^2\) costs \(O(1/N)\) for each unweighted summand.
The triangle inequality costs \(O(\lambda/N)\) for their sum, with \(\lambda\le N\le\lambda^2\) by nonnegative integrality.
The retained sum costs \(O(\log N)\|A\|_1\), proving the upper half of (1).

The nested closed plateaux lie strictly inside the respective open support intervals.
For either smooth cutoff at real scale \(S\ge1\), the absolute coefficient sum is \(O_C(S)\) and the absolute second difference sum is \(O_C(1/S)\), including the ends by smooth extension by zero.
This proves (5), the uniform kernel norm and a kernel tail \(O_C(1/(S\delta))\) beyond distance \(\delta>0\).
The positive cutoff removes the conjugate terms.
For odd \(m\) the multiples \(q=m\ell\) retain precisely the multiplier \(\psi(\ell r/R)\) and weight \(1/(m\ell)\), including collisions in (6).
When \(\chi(n/R)\ne0\) and \(n=\ell j r\) contributes, \(R\le jr<3CR/2\) and \(\ell j<3C/2\).
Every factorization of the odd quotient \(s=n/r\) therefore sees the full plateau and both indices lie in \(\mathcal L\).
Its weight before \(U\) is \(s^{-1}\sum_{\ell\mid s}\mu_{\rm M}(\ell)\).
Only \(s=1\) survives, and \(\chi=1\) at both endpoints of the band and throughout it.
In the displayed collision at \(3R\) this cancels precisely \(a_R/3\).
Dilation preserves the integral, giving (8).

Replacing a left endpoint below one by one retains all its occupied integers.
After ordering a fixed number of intervals and extracting limits of adjacent ratios, each group joined by finite limits has bounded extreme endpoint ratio by multiplication.
Taking its first left endpoint and a common enlarged ratio \(C\) covers gaps inside a group.
Across groups the next left endpoint divided by the preceding enlarged right endpoint tends to infinity.
This handles nested, coincident, touching and empty intervals, and gives disjoint occupied bands after discarding empty ones and fixing a subsequence.
The multiplier at harmonic one for band \(j\) kills every later band eventually.
For each earlier band the ratio of the two harmonic cutoffs is \(4C^2\), so the sum of reciprocal harmonics is bounded independently of location.
Induction in (8) gives the claimed comparison of \(\|A\|_1\) with \(\|G\|_1\) on this subsequence.

The maximum limiting exponent of the \(N_j\) is one because \(\max N_j\ge N/b\).
At the last positive limiting exponent, half that limit gives a fixed \(0<\alpha\le1/2\) with \(W\ge N^\alpha\).
All later exponents vanish, so their total multiplicity is at most \(W^{o(1)}\), also when the later set is empty.
This bounds the later logarithms in \(L^2\).
The separated bands give \(T_1A=A_i\) exactly for large \(N\).
The argument includes a single merged band and requires no rate for a diverging ratio.

### Source evidence for the two estimates

I accept the inputs below after checking the indicated mathematical proofs in the local originals.
The PDF hashes agree with the [Als26 edition](../literature/Als26/readme.md#edition) and [Als26b edition](../literature/Als26b/readme.md#edition).
In the proof of Theorem 2.1 on page 2, [Als26b, arXiv 2612.39753v1](../../literature/pdf/Als26b.pdf#page=2) prints \(F=\overline{\widehat a}\), with a bar above the hat, followed by \(\widehat F=a\).
I verified the overbar in the rendered formula.
Lines 27–29 of [the local inverse theorem audit](../literature/Als26b/Yin_U001.md#inverse) at SHA-256 `21398F77260D503C2AFCF45D32DE76741D7C409DF54144B83F28078DC5447594` attribute the unbarred expression to the paper.
That attribution needs correction.
With the two negative exponential transforms on page 4 of Als26, the printed \(F\) equals \(A\) for real \(a\), has \(\widehat F=a\), and has the same modulus as \(\widehat a\).
The audit's adopted formula and the candidate's application are correct.

For Als26, arXiv 2612.03970v2, pages 5–7, I checked the integral of \(H_f\) against \(ds/s\), the outer multiplier and the stopping argument of Proposition 2.8.
With squared initial error \(e_0\), \(s\ge64(1+e_0)\) and \(H_f(s)<1/64\), the positive frequencies of the multiplier cost at most \((\sqrt s+\sqrt{e_0})\sqrt{H_f(s)/s}<1/4\) through the first crossing of \(s\).
The constant coefficient exceeds \(1/2\), so the product has norm at least \(\sqrt s/4-\sqrt{e_0}\ge\sqrt s/8\), contradicting its squared bound \(sH_f(s)\).
Integration gives the factor \(1/(64\pi)\).
The polynomial approximation in the audit also works for the cut function by Parseval and continuity of the resulting norm inequality.

For Theorems 2.1 and 2.2 of Als26b, pages 2–5, I checked the following steps.

- Packing intervals of ratio \(\nu^2\) with disjoint interiors in \([1,N^\eta]\) gives at least \(\eta\log N/(4\log\nu)\) choices once \(N\ge\nu^{3/\eta}\).
  The integral \(\pi\|\widehat a\|_1\) supplies one admissible interval with \(\nu t_0\le N^\eta\).
  Smaller inputs use at most \(N\) signed singletons.
- In the contradiction for Theorem 2.1 the comparison error integrates to at most two.
  With \(l\) fixed before \(\nu\to\infty\), averaging supplies \(r\le t/l^2\) and \(s\ge l^2t\) with bounded \(H_F\) and \(t\le\sqrt\nu t_0\).
  Before the first crossing the integer absolute sum is at most \(t\), and the positive frequencies of \(u-1\) use only those earlier terms.
  Thus (2.1) costs \(O(t/\sqrt s+\sqrt r)=O(\sqrt t/l)\) for boundedly many differences.
- The conjugate phases on page 3 give energy \(\gg_{B,l}t^3\) for each selected set of size comparable to \(t\) at fixed \(B,l\).
  I checked the audit's use of Tao08, arXiv math/0601431v3, pages 5, 7, 9 and 17–18, accepting Theorem 5.4(i) to (iv) in the counting measure setting without a fresh proof audit of that theorem.
  Adjoining zero to \(H,X\) preserves \(H+H\subset X+H\), and \(nH\subset(n-1)X+H\) gives polynomial growth by counting multiplicities in \(X\).
  The sets \(V=H+\{0,x,-x\}\) have the same polynomial growth property and contain both \(H\) and its selected translate.
  An overlap of size \(\gg t\) between two enlarged sets up to translation gives a sumset of size \(O(t)\) by the triangle inequality with that overlap as middle set.
  The sum of the two cores \(H_i+H_j\) retains the covering property with \(X_i+X_j\), and the sum of the two translate sets has bounded cardinality.
  Merging therefore contradicts minimality and proves (2.2).
- The multiplier has endpoint norms at most two and is an \(L^2\) contraction.
  A sufficiently small fixed cutoff \(\gamma t\) leaves a coefficient of size at least \(1/(2l)\) in each class.
  By (2.2), the squared product norms of different filtered phases are \(o(1/t)\).
  Integrating against \(|Y|\) bounds the sum of the truncated norms by \(O_B(\log l)\), giving \(O_B(l\log l)\) classes and \(O_B(1)\) large ones.
  Sampling on the circle with density \(|Y|/\|Y\|_1\) for each large class approximates the coefficients on \(3V_i'\) with mean squared error at most \(\|Y\|_1^2\) per coordinate divided by the sample count.
  Boundedly many samples for fixed \(B,l\) give squared error at most \(t/l^2\) there, and pigeonholing the phases gives shift sets of size \(\gg_{B,l}t\).
  Leaving one shift from another class random after conditioning on the others gives expected squared leakage \(o(t)\) by (2.2), simultaneously sufficient for all sign choices at fixed \(l\).
- On the stopping half-line the large classes cost \(O_B(t/l^2)\) each.
  Elsewhere integrality controls small coefficients, and the uncovered \(O(t/l^4)\) exceptional sites cost \(O_B(t\log^2(l)/l^4)\).
  Lemma 1.2 costs at most a factor \(\sqrt l\) on each small class.
  Translating back by a subset sum reverses the corresponding shift signs and translates the first crossing by exactly the same amount.
  Summing therefore costs \(O_B(t/l^2+t\log(l)/\sqrt l)<t\) for large \(l\).
  This also handles the case of no large classes with the identity product.
- I checked the length reduction and difference lemmas on pages 10–13 of Als26.
  The selected least common multiple has bounded ratio to the least step, and omitted terms cover at most a quarter of a constant interval plus a bounded number of points in Proposition 2.18.
  In Lemma 2.19 large support gives bounded signed representations of the required shifts by reduction modulo the diameter.
  For small support the bound follows by summing absolute autocorrelations.
  In Lemma 2.20 the mesh \(1/(64(1+|\mathcal D|))\) keeps the total rounding error below \(1/64\), and (2.4) bounds the variation on adjacent blocks.
  Only boundedly many blocks are exceptional, of total size \(O(t)\).
  In Lemma 2.21 overlap of two successful shift sets on \(\gg t\) sites bounds both ratios of their least common multiple to their steps, allowing a fixed step on a positive fraction of draws.
  The independent shifts above have point masses \(O_{B,l}(1/t)\), as required.
  The resulting squared error \(O_{B,l}(t)\) fits \(\nu t_0\) eventually.
  For \(N>t\) integrality bounds the output support by \(O_{B,l}(N)\), so length reduction and subdivision give boundedly many terms of length at most \(N\).
  For \(N\le t\) the zero sum suffices.

### Mass and localization

For \(f=A_i1_D\) the squared coefficient error on any initial half-line containing the band is at most \(\sqrt W\,\|A_i\|_1\).
The logarithm in Proposition 2.8 is at least \(\tfrac12\log W-O(\log\log N)\), hence eventually positive and \(\gg_\alpha\log N\).
In (7) the part below \(W^{1/3}\) costs \(O_C(W^{1/3}|D|)=O(W^{-1/6}\log N)\) on \(D\) by the kernel norm.
The remaining part costs at most a constant times its own full norm, proving (9).

Applying Theorem 2.2 once to the whole sequence with \(\eta=\alpha/8\) gives squared error at most \(N^{\alpha/8}\le W^{1/8}\).
Intersecting each signed progression with each full band preserves the progression property, allows repeated or overlapping terms and counts each error coordinate at most once.
The geometric sum and total variation of the sampled cutoff give (11) also for a singleton with any positive step.
For each fixed harmonic the error frequencies are distinct, so Parseval gives norm at most \(W^{1/16}\).
The bounded sum in \(B\) consequently loses at most \(4W^{-1/3}\|Z\|_2^2=O(W^{-5/24})\) where the error dominates on the large set.

On the rest a largest weighted term controls \(|B|\) up to a fixed factor even with both signs present.
A measurable tie partition therefore supplies (12) and a term of length \(n\gg W^{1/3}\).
Since the entire clipped progression is in the band, \((n-1)d'\le(C-1)R\), giving \(d/R\ll W^{-1/3}\) for \(d=\ell d'\).
This excludes a singleton as the selected term for large \(W\).

In the uniform coordinate \(dx\bmod1\), distinct reduced centers have separation at least \(1/(mm')\), greater than the sum of the enlarged radii, including the center at zero for \(m=1\).
A lift change adds a multiple of \(m\) to the nearest numerator.
A displacement below \(1/(8Qmd)\) preserves the reduced center from \(E_m\) into \(E_m^+\).
The kernel tail in (13) therefore sums to \(O_C(Q^2d/R)\|G\|_1\), with \(Q^2d/R=O(W^{-1/4})\).
The retained pieces use disjoint enlarged sets.
Only the majorant \(D_N(mdx)\) needs equal mass on the \(m\) cells.
Its integral is \(1+\log N\), including when \(m\mid d\).
For a prime divisor \(p>P_0\) the reciprocal sum of its multiples in \(\mathcal D\) is at most \(H/p\).
Summing the additional factor \(1/p\) bounds the weighted fraction lost by \(H/P_0\), hence the integral loss by \(c_2(1+\log N)H/P_0\) in (14).

### Both harmonic weights and uniformity

After multiplying the minimum by \(q\), its levels are bounded above by \(N\) and levels below one cost at most \(2\rho\).
At level \(t\ge1\) the two radius parameters are \(\delta=\min(\rho,q/(2mt))\) and \(\epsilon=1/(2t)\).
Each difference of the two grids occurs \(w\) times since the orders are \(wh_1,wh_2\) with coprime \(h_1,h_2\).
At most \(2w(h_2\delta+h_1\epsilon)\) pairs with unequal centers contribute, each over length at most \(2\min(\delta/h_1,\epsilon/h_2)/w\).
The product is at most \(8\delta\epsilon\).
At a common center \(j/w\), the numerator \(h_1j\) must be coprime to \(m\), forcing \(m\mid qu\) by \(h_1qu=h_2mv\).
After division by \(q\) all common centers together cost at most \(1/(t\max(mh_1,qh_2))\).
Integration yields (15), with the divisibility used only as a necessary condition.

Write \(q=(m/c)t\) for the divisible case, with \(c=(m,u)\).
Then \((mv,qu)=m(v,t)\) since \(c\mid u\) and \((u,v)=1\).
Thus the second weighted order is \(qh_2=m(t/c)^2u/(v,t)\), giving the square of \(L\) in (17).
Summing \((v,t)\) through \(2CcL\) costs at most \(2CcL\tau(v)\).
Expanding the bound for \((m,u)\) over divisors and keeping the coprimality condition on the quotient costs at most \(H\tau(u)\) in (18).
For \(j=i\) and \(u\le P_0\), \(c=1\) would force an excluded multiple.
For larger \(u\), the prime power bound \(\tau(n)\ll n^{1/4}\) gives the saving \(P_0^{-1/2}\).
For earlier bands the function \(L(uv)^{1/4}/\max(v,L^2u)\) increases up to \(v=L^2u\) and decreases thereafter, with maximum \(1/\sqrt{Lu}\).
This allows every multiple there and proves (19) uniformly in the step, since the remaining term uses only \(\sum_q1/q\ll_C1\) per band and \(m\).

The summed error cost in (20) is \(O(W^{-1/16}+W^{-1/8+o(1)})\).
The reverse triangle inequality allows truncation of the total competing modulus at \(z\), and subadditivity of this truncation bounds the loss by the individual minima for either sign.
Thus the constants multiplying \(P_0^{-1/2}\) are fixed before \(P_0\) is chosen.
After fixing it, \(H\gg_{P_0}\log Q\) by the class one modulo \(M_0\), and \(\log Q\gg_\alpha\log N\).
Now \(Q\rho=O(W^{-7/24})\) and every earlier ratio \(R_j/R\) tends to zero.
Together with (13) this contradicts \(\|G\|_1=o(\log^2 N)\) on the chosen subsequence satisfying the norm hypothesis.
Failure of the uniform lower bound for fixed \(b,C_0,K\) would yield just such a sequence before extraction, so the extracted \(C,\alpha\) cause no uniformity problem.
Failure of (2) would give \(\|G\|_1=O(\log\lambda)\) along a sequence, hence \(\|A\|_1=O(\log N)\) on a merged subsequence, contradicting (1).

### Rotation data, growth and the third measure

I checked the rotation formulas against the fixed decisions for C979 v10 and v13.
Their mathematical texts before assessment history, normalized to one final LF, match the respective hashes in [R2828](Yin_R_G2828_v1.md#finding) and [R2842](Yin_R_G2842_v1.md#finding).
I use the established inputs at their indicated scopes, including the strict record reduction and the early Euler estimate.
The two-variable calculation in C979 v12 provides context only.

I denote the odd order in the rotation construction by \(N_0\) and reserve \(N=\sum_M u_M^2\) for the squared norm.
The divisibilities \(2j\mid M_j\) clear each denominator for either sign of \(c_j\).
Each copy of \((1-X^{M_j})b_j^{\operatorname{sgn}c_j}\) is monic, reduces to \(1+X^{M_j}\) modulo two and has all root orders dividing \(M_j\).
The opposite cofactor has root orders of 2-adic valuation four, and degree preservation separates \(P\) from \(P(-X)\).
Thus the two rows have equal measure \(\mu\) and their mean is monic integral.
I use total natural log measure with leading coefficient and probability arclength throughout.
Opposite rotations cancel \(\log|U_{N_0}|\), and shifts by \(1/4,1/8\) invert \(b_2,b_4\) respectively.
All eighth rotations fix \(E\).
Combining repetitions by \(u_M=\sum_{M_j=M}|c_j|\) therefore gives exactly \(G\) in the average and \(\|G\|_1\le2(h-\mu)\), proving (3).

For shrinking strict records the unit and reciprocity thresholds apply eventually.
A drop to \(L=\mathbb Q(\alpha^n)\) would give a lower degree norm \(\gamma\) with \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) because extensions over one embedding have equal moduli.
This contradicts strict decrease even at equality of measures.
Consequently the inverse roots have trivial torsion stabilizer and order two in C979 v5 uses \(D_2=2d\), \(M_2=2\mu\).
Its (2) charges only odd indices below \(N_0\), unaffected by the subtraction at \(N_0\).
The left side is at most \(N_0(2+\lambda)\).
The lower bound divided by \(N_0\) tends to infinity.
This gives the required multiplicity growth for every admissible choice.

In C979 v13 the initial orders \(2,N_0,M\) have logarithmic derivative coefficients \(-4,2N_0,-2Mu_M\) before grouping.
The Euler recursion leaves \(b_{N_0}^{-1}\) through order \(N_0\), including when \(c_{N_0}=0\).
Separated block minima give a Vandermonde factor at least \(\prod_i n_i^{i-1}\) times a fixed positive constant to the power \(t\).
Only the column containing \(U_{N_0}\) can have interior poles, with total depth at most \(2\mu\) before differentiation and determinant pole orders at most \(t\).
Clearing these poles costs at most \(2t\mu\) in the centered Jensen estimate.
The five groups in C917 v94 give a bounded positive logarithmic integral for a logarithmic derivative divided by its degree bound \(v\), since the absolute multiplicity is at most \(2v\) and the monomial at zero adds at most one after scaling.
The [section on the second moment](../../claims/Yin_C_G0917_v94.md#green) contains equation (7), as indicated by the selected decision.
Adding the other columns to the last preserves the determinant.
The derivative degree bounds \(2(r+1)v_i\) follow by keeping the product denominator to power \(r+1\).
Ordering the exponents against increasing \(v_i=8\lambda L_i\) gives the upper estimate with coefficient \(t-1\) at \(\log M_*\), leaving \(\log M_*\) in the lower bound for \(m(f)\).
The three quotient derivatives give \(\Lambda\le\log D-m(f)+O(1)\) and \(h-m(C)\le\log2+\Lambda\), with \(D\le(1+\lambda)M_*\).

Take \(k=b\) and \(K=\log(C_0)/\log 2\) in that cover estimate since \(C_0\le(2\lambda)^K\).
Clip at \(N_0,M_*\), include the singleton \(N_0\) and discard intervals without listed points.
A merge at or below twice the current right endpoint increases it by a factor at most \(2(2\lambda)^K\), also for nested or equal intervals.
Each block's actual minimum and maximum lie inside its hull, so their ratio is at most \(2^{p-1}(2\lambda)^{pK}\) for \(p\) constituent intervals.
A new block starts beyond twice the preceding maximum, and \(N_0\ge5\) permits the separate initial order two.
This gives \(2\le t\le b+2\) even for a single placement, a gap of one above \(N_0\), or arbitrarily large gaps.
Consequently \(h-m(C)\ll_{b,C_0}\mu+\log(2\lambda)\).
Under \(\mu=O(\log\lambda)\), dividing by \(\log\lambda\) costs a bounded amount against the divergence in (3), proving (3a).

I found adequate source support for these uses subject to the transcription qualification above.
I checked the total measure convention in Den09 and used the cited inspections of the centered Jensen formula and Smyth's threshold.
I relied on the earlier project theorems at the checked interfaces and accepted the general energy theorem at the stated scope.
I did not inspect companion code or Lean proofs.
Equation (2) leaves open a uniform lower bound of order \((\log N)^2\) without the norm hypothesis.
The application leaves unrestricted placement covers and the original Mahler measure gap unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Band theorem](../../claims/Yin_C_G0996_v2.md#statement) | I checked both bounds in (1), uniform divergence in (2) and the precise hypotheses of (3) and (3a). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0996_v2.md#origin) | I distinguished the two-variable motivation from the one-variable proof and the additional mean estimate. |
| [Finding](#finding) | [Odd multiples](../../claims/Yin_C_G0996_v2.md#multiples) | I checked the Fourier series, tail, smooth cutoff bounds and all weighted collisions in (4)–(6). |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0996_v2.md#recovery) | I checked every odd factorization on the support of the final multiplier and the norm comparison. |
| [Finding](#finding) | [Band selection](../../claims/Yin_C_G0996_v2.md#bands) | I checked extreme endpoints, empty bands, induction, the last positive exponent and the later mass. |
| [Finding](#finding) | [Large values](../../claims/Yin_C_G0996_v2.md#mass) | I checked (9)–(12), including the signed restrictions, errors, tie partition and selected step. |
| [Finding](#finding) | [Reduced fractions](../../claims/Yin_C_G0996_v2.md#arcs) | I checked separation, kernel leakage and the weighted totient loss including common divisors. |
| [Finding](#finding) | [Grid intersections](../../claims/Yin_C_G0996_v2.md#grids) | I checked the levels, multiplicities of center differences, necessary divisibility and both weights in (15). |
| [Finding](#finding) | [Harmonic sums](../../claims/Yin_C_G0996_v2.md#sum) | I checked (16)–(19) for the selected band and all earlier bands uniformly in the step. |
| [Finding](#finding) | [Full integral](../../claims/Yin_C_G0996_v2.md#lower) | I checked (20), cancellation, parameter order and both uniform contradiction arguments. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0996_v2.md#height) | I checked the eight rotations, combined multiplicities, the factor two and the shrinking record specialization. |
| [Finding](#finding) | [Arithmetic mean](../../claims/Yin_C_G0996_v2.md#mean) | I checked the substitution in C979 v13 and the logarithmic loss for every allowed cover. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0996_v2.md#limits) | I checked the fixed cover parameters and the surviving norm and placement restrictions. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | I used the radial limit and both signs of the binomial logarithm on the probability circle. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#scales) | I checked the truncated inversion and smooth multiplier method for the two cutoffs in (5)–(8). |
| [Finding](#finding) | [C147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | I used the prime power divisor estimate at exponent one quarter in (18)–(19). |
| [Finding](#finding) | [Als26 conventions](../literature/Als26/Yin_U001.md#conventions) | I checked pages 4–5 and 10 for both transforms, the initial half-line and signed progression terms. |
| [Finding](#finding) | [Als26 outer function](../literature/Als26/Yin_U001.md#outer) | I checked pages 5–7 through Proposition 2.8 for general square integrable input and squared error. |
| [Finding](#finding) | [Als26 lengths](../literature/Als26/Yin_U001.md#intervals) | I checked Propositions 2.16–2.18 and both support cases in Lemma 2.19 on pages 10–12. |
| [Finding](#finding) | [Als26 shifts](../literature/Als26/Yin_U001.md#random) | I checked the rounding and independent shift inductions of Lemmas 2.20–2.21 on pages 12–13. |
| [Finding](#finding) | [Als26b inverse theorem](../literature/Als26b/Yin_U001.md#inverse) | I checked Theorem 2.2 on page 5 and the overbar on page 2 against the adopted convention. |
| [Finding](#finding) | [Als26b scales](../literature/Als26b/Yin_U001.md#auxiliary) | I checked the four preliminary inputs, choice of scale and initial error through (2.1). |
| [Finding](#finding) | [Als26b frequency classes](../literature/Als26b/Yin_U001.md#classes) | I checked the energy hypothesis, merger, cutoff, class count and bound on large classes. |
| [Finding](#finding) | [Als26b differences](../literature/Als26b/Yin_U001.md#differences) | I checked (2.3), the stopping argument for every sign, and the final length and error bounds. |
| [Finding](#finding) | [Tao08 energy](../literature/Tao08/Yin_U001.md#energy) | I accepted Theorem 5.4(i) to (iv) in the revised preprint for finite subsets of the integers. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | I used the counting measure inequality of Lemma 3.2 on page 5 for overlapping translated sets. |
| [Finding](#finding) | [C979 v12 Fourier coefficients](../../claims/Yin_C_G0979_v12.md#fourier) | I checked the independent variable comparison as motivation only. |
| [Finding](#finding) | [C979 v12 arcs](../../claims/Yin_C_G0979_v12.md#arcs) | I checked the earlier reduced fractions argument as context only. |
| [Finding](#finding) | [C979 v10 data](../../claims/Yin_C_G0979_v10.md#statement) | I matched (1)–(4), all placement conditions, the total measure and the joint height. |
| [Finding](#finding) | [C979 v10 projection](../../claims/Yin_C_G0979_v10.md#projection) | I checked (8)–(9) for every repetition and both harmonic parities before subtraction. |
| [Finding](#finding) | [C979 v10 growth](../../claims/Yin_C_G0979_v10.md#growth) | I checked the uniform divergence of multiplicity in (6) for shrinking strict records. |
| [Finding](#finding) | [C979 v10 loss](../../claims/Yin_C_G0979_v10.md#loss) | I checked (C) through the derivative bound before the pole grid substitution. |
| [Finding](#finding) | [C979 v13 estimate](../../claims/Yin_C_G0979_v13.md#statement) | I applied (2) with the actual number bound and fixed cover exponent for (3a). |
| [Finding](#finding) | [C979 v13 columns](../../claims/Yin_C_G0979_v13.md#columns) | I checked the first orders, determinant coefficient and interior pole costs. |
| [Finding](#finding) | [C979 v13 derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked the degree scales and iteration of the logarithmic derivative estimate. |
| [Finding](#finding) | [C979 v13 determinant](../../claims/Yin_C_G0979_v13.md#upper) | I checked the last column replacement, ordered exponents and the remaining loss. |
| [Finding](#finding) | [C979 v13 covers](../../claims/Yin_C_G0979_v13.md#cover) | I checked clipping, all merging cases, the first two orders and uniformity across gaps. |
| [Finding](#finding) | [C979 v7 cofactors](../../claims/Yin_C_G0979_v7.md#construction) | I checked both signs, parity, separation of root orders and equal row measures. |
| [Finding](#finding) | [C979 v7 orders](../../claims/Yin_C_G0979_v7.md#orders) | I checked the quotient factorization and the first coefficient at the odd order. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | I checked the recursion at each finite order for an integral series with constant one. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I used strict minimality among all integer competitors and checked the norm descent for every power. |
| [Finding](#finding) | [C979 v5 early indices](../../claims/Yin_C_G0979_v5.md#statement) | I used (2) at rotation order two with trivial stabilizer and total measure twice the input measure. |
| [Finding](#finding) | [C979 v5 removal](../../claims/Yin_C_G0979_v5.md#sparse) | I checked how removing the odd terms below the cutoff gives (2) from the established first index bound. |
| [Finding](#finding) | [C917 v94 inputs](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the real signed weights and the scaled boundary integral. |
| [Finding](#finding) | [C917 v94 integral](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups and the centered inequality giving (7). |
| [Finding](#finding) | [C917 v96 scale](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the arbitrary positive scale in the proof of (7). |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Section 1 convention in arXiv 0905.0604v1 and the total root formula including the leading coefficient. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR inspection of Part I, Section 1.2, (1.2) with integrable boundary singularities. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I used the published page 169 threshold for the monic irreducible input on a shrinking tail. |
| [Finding](#finding) | [R2828](Yin_R_G2828_v1.md#finding) | I checked the covered revision and the evidence for the projection, loss and growth interfaces. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the covered revision and the evidence for the grouped estimate and interval substitution. |
