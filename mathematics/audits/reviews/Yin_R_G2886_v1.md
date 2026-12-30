---
author: Yin
---

# Independent review of boundary sampling at cofactor roots in C904 v319

## Finding

I found no mathematical gap in (1)–(3) under the stated hypotheses.
The coefficient of the original radial sum in (3) is one at each embedding.
The Green sum for unmatched roots has the stated bound after averaging.
This finding covers the entire intermediate argument through (10) and the concluding estimates for a fixed nonempty set of algebraic labels \(J\).
It makes no Task assessment.

I conducted this isolated review for Sheng Yin at 2026-12-30T13:13 UTC as a separate agent who took no part in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G0904_v319.md` with SHA-256 `40AB86B0395BDE372E2BCB7B806C6C291AC0CD44CCF4B13C0766E326BF2F0871`.
The delegation supplied the Task context and identified v318 as adopted.
I formed my initial findings from the candidate and the cited mathematical passages of v313, v316, v317 and v318 with assessment histories withheld.
I then checked the selected input decisions and the cited Hay59 inspection.
I used no development dialogue, author defense or earlier review verdict.

### Circle integrals and multiplicity

The factorization \(2\cos\theta-v=-z^{-1}(1-ze^{\mathrm i\theta})(1-ze^{-\mathrm i\theta})\) gives the constant \(R(v)\) and two integrable logarithms.
For \(u=e^{\mathrm i\theta}\) their moduli come from \(u-\bar z\) and \(u-z\).
The two choices on the circle interchange the factors, and at \(v=\pm2\) the repeated factor counts twice.
The scalar contributes \(\log|\sigma c|\) to the mean and remains in the norm of the full logarithm.

In v317 (9) take the center direction \(\eta\) on the circle, \(r=e^{-h}\), \(a=1-r\) and \(\rho=z\) or \(\bar z\).
The difference of squares \(|\eta-r\rho|^2-|r\eta-\rho|^2=(1-r^2)(1-|\rho|^2)\) selects the required logarithm.
In the disk substitution the numerator is \(D+Ew\) with \(D=r\eta-\rho\) and \(E=\eta-r\rho\).
On the boundary its modulus is \(|E+D\bar w|\), so the centered formula applies with \(E\ne0\) even if \(D=0\).
The denominator \(1+rw\) has mean logarithm zero.
I accept the centered Jensen formula from the Hay59 unit for the TIFR electronic edition, Part I, Section 1.2, printed pages 1–4, formula (1.2).
The unit addresses the defective theorem display and confirms integrability and zero contribution for boundary zeros.
This source evidence suffices for both uses here.
I did not re-audit the original source proof.

Write \(S_m=\sum_\zeta d_\zeta\Re(\zeta^m)\), counting each entry of the two lists separately even at a common root.
The coefficients of (4) at both frequencies \(\pm m\) are \(-e^{-mh}S_m/m\) for \(m>0\).
Differentiation on compact subintervals of \(h>0\) gives \(2e^{-mh}S_m\) as the cosine coefficient of \(\partial_h f_h\).
The two Poisson kernels in (5) give \(4e^{-mh}S_m\) and total constant \(2(b+e)\).
The differentiated kernel has norm at most \(2r/(1-r^2)\) by integration against probability arclength.

For \(h=S/(1000b)\) each shallow root contributes at least \(s_i/(9\pi)\) on its own arc to the integral of the left side of (5).
Positivity preserves this sum on the union even with overlap.
There the lower bound \(S/(9h)\ge4(b+e)\) gives the factor four multiplying the absolute derivative.
Using \(s_i<2S\) costs \(O(b\|f\|_1)\) per dyadic group.
The deeper roots together cost at most \(2000b\sum_i s_i R(\sigma v_i)\).
Averaging and counting \(O(\Lambda)\) groups gives the first estimate in (1).

### Distances and the two uses of energy

For \(x=y_i-y_j\ne0\), v313 gives \(-\mathbb E_\sigma\log|\sigma x|=[K:\mathbb Q]^{-1}\sum_{\mathfrak p}\log|x|_{\mathfrak p}\).
This sign follows from the norm with both complex embeddings counted and the finite logarithm \(-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p\).
The relative ramification and residue degree products sum to the extension degree, which also counts the extensions of each embedding.
Thus the normalization in v316 (1) is invariant under field extension.
The ultrametric bound charges at most the two finite positive parts, including for nonintegral roots.
Only the original nodes use integrality to give \(\sum_j\mathfrak h(t_j)\le1\).

In (6) the factor \(1-\xi_i\bar\xi_j\) cancels between the two kernels and the other factors give the trace difference.
Distinct traces exclude singularities.
The identity \(2\Re u\Re v=\Re(uv)+\Re(u\bar v)\) gives the stated energy normalization.
Since \(|1-qx|^2-q|1-x|^2=(1-q)(1-q|x|^2)\), replacing \(L_1\) by \(L_q\) in the upper bound for the energy costs at most \(\epsilon\) per unit of off-diagonal weight.
The diagonal costs \(O(\Lambda\sum_i m_i^2)\).
Summing over ordered pairs gives (7), with the height term bounded by \(2(\sum_i m_i)\sum_i m_i\mathfrak h(y_i)\).
The three choices of weights in (8) are \(1,s_i,1\), respectively.
The fixed labels of \(J\) suffice for the product formula.

For the mixed angular sum the diagonal removed after damping has weight \(p\), and the expected absolute bilinear bound is \(O(A)\) by (8).
Monicity gives \(C_{s_i}(v_i)=\prod_{k\ne i}(v_i-v_k)^{s_k}\), including the empty product.
Dropping \(-G\) gives the one-sided logarithmic bound in (2).
Solving (6) for \(G\) and using the product formula on every difference gives the second bound.
Both calculations cost at most \(eH+nL\) in heights, and \(ne\epsilon\) is absorbed by \(U\).

### Absolute values and sampling

The two Fourier signs give \(\mathcal D(f_\epsilon)=2\sum_{m\ge1}q^{2m}S_m^2/m\le2(E_B+E_C)\).
For a finite projection the factor \(1/2\) in the squared translation difference yields \(1-\rho^{|k|}\) after Poisson averaging.
The reverse triangle inequality decreases the integrand under absolute value.
The full sum for \(f_\epsilon\) divided by \(1-\rho\) is bounded by \(\mathcal D(f_\epsilon)\).
Passing to the limit for each finite projection of \(|f_\epsilon|\) and then taking the supremum proves (9) without differentiating at zeros.

The pointwise estimate for each logarithm is signed, with the original value minus the damped value at most \(\epsilon/2\).
Jensen gives both means zero, so the integral of the absolute difference is twice the integral of its positive part and is at most \(\epsilon\).
The \(2(b+e)\) factors and the kernel maximum \(O(b^3)\) cost \(O(nb^4\epsilon)\).
For retained points \(1-|z_i|\ge b^{-3}/2\) dominates \(1-q\), giving \(P_{z_i}\le4P_{qz_i}\).
Positivity permits extension to all of \(J\).
Evenness of \(g=|f_\epsilon|\) makes its Fourier coefficients real, and the two signs in \(\mathcal D(g)\) and the factor two in \(E_J\) account for the full cross term by Cauchy–Schwarz with \(q^{2m}\le q^m\).
Convolution contracts the norm, and averaging with (8) gives \(O(nW+A)\).

### Regularization and matching

The minimum term of \(G_q\) is the inner product of two interval indicators.
Integrating the product of exponentials with factor \(2k\) gives exactly \(e^{-k|s-t_0|}-e^{-k(s+t_0)}\).
The cosine difference splits into the two real angular coordinates, so absolute convergence preserves positivity of the quadratic form even for repeated points.
For \(r=|z|\ge a=|w|\) the squared numerator minus squared denominator in the ratio for \(G_q\) is \((1-r^2)(1-q^2a^2)\ge0\).
This also proves the pointwise nonnegativity needed to enlarge the cross sum.

On the diagonal the extra logarithm is at most \(\log(1/(1-q))=O(\Lambda)\).
For the upper bound on \(G_q-G\) in (10), the undamped numerator is at least \(1-e^{-2b^{-6}}\).
For the reverse comparison the undamped denominator is \(|z-w|/\max(|z|,|w|)\ge b^{-6}\).
In each case an increase of the relevant logarithm costs \(O(\epsilon b^6)\) and a decrease of the other costs at most \(\epsilon/2\) by the squared inequality.
These comparisons avoid evaluating \(G\) at a coincident pair.

Every zero-distance pair is taken since each retained list is internally distinct.
Each matched node occurs once, and \(|z_i|\ge e^{-1}-b^{-6}\) bounds the derivative of the radial logarithm uniformly along the interval of moduli.
Summing the error \(O(b^{-6})\) over at most \(n\) pairs gives the coefficient one in (3) with no multiplicity factor.
For a fixed unmatched \(i\), every nearby retained \(j\) already has a distinct partner \(k(j)\) with \(|z_i-z_k|\le2|z_i-w_j|\), including ties.
Writing \(X=|1-z_i\bar z_k|/|z_i-z_k|\), we have \(X\ge b^3/4\) and \(1-|z_i|^2\le2|1-z_i\bar z_k|\).
Thus \(G(z_i,w_j)\le\log(1+4X)\ll\log X\).
The map from these pairs to ordered pairs \((i,k(j))\) is injective, so \(s_k\ge1\) allows the charge in (2).

For distant retained pairs the total comparison error is \(O(b^8\epsilon)\).
The diagonal sums use the averaged radial bounds \(H\) and \(1\).
The off-diagonal sums reduce by (10) to the nonnegative \(G\) sums on the full fixed lists in (7) with unit weights.
This order permits the retained sets to vary with the embedding.
Cauchy–Schwarz for the kernel and then over embeddings costs \(O(\sqrt{nb\Lambda(\Lambda+H)})=O(A)\).
An omitted node has \(1-|w_j|^2\le2b^{-6}\) and distance \(\gg b^{-3}\) from every retained root, so all omitted terms cost \(O(nb^{-2})\).
This proves the remaining bound in (3), including empty retained sets.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v319 statement](../../claims/Yin_C_G0904_v319.md#statement) | I checked all hypotheses, weights, quantifiers and estimates in (1)–(3). |
| [Finding](#finding) | [C904 v319 motivation](../../claims/Yin_C_G0904_v319.md#origin) | I distinguished the interpolation motivation from the general factorization used here. |
| [Finding](#finding) | [C904 v319 multiplicity](../../claims/Yin_C_G0904_v319.md#multiplicity) | I checked (4)–(5), arc overlap and the dyadic estimate. |
| [Finding](#finding) | [C904 v319 energy](../../claims/Yin_C_G0904_v319.md#energy) | I checked (6)–(8), the mixed diagonal and both conclusions in (2). |
| [Finding](#finding) | [C904 v319 sampling](../../claims/Yin_C_G0904_v319.md#sampling) | I checked (9), the signed damping estimate and the Poisson sum in (1). |
| [Finding](#finding) | [C904 v319 Green kernel](../../claims/Yin_C_G0904_v319.md#green) | I checked the quadratic form, repeated points and each comparison in (10). |
| [Finding](#finding) | [C904 v319 matching](../../claims/Yin_C_G0904_v319.md#matching) | I checked the injection and the contributions of near, distant and omitted pairs to (3). |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula and field invariance for the difference and height sums. |
| [Finding](#finding) | [C904 v316 statement](../../claims/Yin_C_G0904_v316.md#statement) | I checked the radial and finite conventions of (1). |
| [Finding](#finding) | [C904 v316 matching](../../claims/Yin_C_G0904_v316.md#matching) | I checked the greedy ordering and distinct partners after changing to disk distance. |
| [Finding](#finding) | [C904 v317 Poisson integral](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) for both linear factors, including circle zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded source evidence for logarithmic integrability and the centered means used in (4) and after (9). |
| [Finding](#finding) | [C904 v318 statement](../../claims/Yin_C_G0904_v318.md#statement) | I checked the quadratic interpolation context only. |
