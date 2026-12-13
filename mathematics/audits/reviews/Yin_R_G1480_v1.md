---
author: Yin
---

# Independent review of the double exponential bound for quotient presentations

<a id="finding"></a>
## Validity for normalized arclength

At 2026-12-12T14:37 UTC I found the full proof of [G0147 v203](../../claims/Yin_C_G0147_v203.md#estimate) valid for normalized arclength \(d\nu=d\theta/(2\pi)\) on the unit circle, with the same measure in the norm.
This covers all pairs of nonzero integer polynomials, all three bounds in (1) with one absolute \(C\), and the auxiliary results (2) and (3).
The opening phrase “probability measure” leaves implicit the normalization used in the linked Mahler measure argument.
The assertion for arbitrary probability measures is false.

Indeed, take \(\nu=\delta_\zeta\) with \(|\zeta|=1\) and \(|\zeta-1|=1/4\).
For \(P=(2z-2)^n,\ Q=1\) we have \(H=0\) and \(\|\log|P/Q|\|_2=n\log 2\).
Every presentation satisfies \(U=PV\), so the leading coefficient of \(U\) has modulus at least \(2^n\), also forcing its length to grow.
Even the initial nonnegativity fails for \(P=Q=2z-2\) at this measure.
The Poisson mean and the measurable-set estimate both require the stated normalization.

I was the separate reviewing agent for Yin and had no role in proof development or repair.
I received the fixed candidate and review instructions without proposer discussion, defenses or prior verdicts.
The inspected working file had SHA256 `1ADFF953B4F69942774E8315B64076D18B991DB7CA34BD8BBD674A17D8FE64A1`.
I checked the argument, the relevant v199 proofs and the printed inequality directly before comparing the source unit and the applicable parts of [R1473](Yin_R_G1473_v1.md#finding).
I rely on my own checks of these interfaces.
This finding makes no adoption decision and does not address completion of Lehmer's problem.

### Height and separation

The maximum \(f\) of the two boundary logarithms is even and integrable, since each logarithm has at worst finitely many logarithmic singularities, including at common roots.
For a root \(\alpha\) inside the disk the reflected factor satisfies
\[
 |1-\bar\alpha z|^2-|z-\alpha|^2=(1-|\alpha|^2)(1-|z|^2).
\]
Its logarithmic modulus thus gives the boundary values and majorizes the original logarithm inside, also for \(\alpha=0\).
An exterior factor has harmonic logarithmic modulus up to the boundary.
For a circle root the radial series for the logarithmic modulus converges in \(L^2\) by square summability of \(1/k\) and has the desired limit away from the root.
Consequently the mean of \(\log|P|\) is \(\log|\operatorname{lc}(P)|+\sum_\alpha\log^+|\alpha|\ge0\), counting multiplicities, so \(H\ge0\).

By positivity the Poisson extension of \(f\) majorizes both logarithms in the disk.
Exponentiating \(\widehat f(0)+2\sum_{k\ge1}\widehat f(k)z^k\) gives the zero-free \(O\) of v199 with real coefficients and \(O(0)=e^H\).
Thus \(|A|,|B|\le1\), and orthogonality at radius \(r<1\) followed by \(r\uparrow1\) gives \(\sum_j(a_j^2+b_j^2)\le2\).
If \(PX+QY\ne0\), division by \(O\) multiplies its first nonzero coefficient by \(e^{-H}\).
That coefficient was a nonzero integer, so separation holds independently of its index.
The small-energy band in v199 is accurately described for comparison.
Neither its truncation nor its qualitative length conclusion enters this proof.

### Translates

The empty list gives a nonempty singleton box.
Coordinatewise translation by \(\pm Jb\) covers the doubled box, and taking its image still gives a cover by at most \(2^l\) translates.
The \(J\) successive cardinality ratios have product at most \(2^l\le2^D<(3/2)^J\), proving the required choice of \(j\).
An intersection of \(x-S\) with \(B_b\) would give \(x\in S+B_b\subseteq T\).
Hence each failure adds disjoint mass strictly greater than \(\epsilon\).
Each new point has a representation with old coordinates bounded in modulus by \(jb\) and new coordinate one.
Since \(j<2J\), replacing \(b\) by \((2J+1)b\) retains the entire collection.
Total mass at most two allows at most \(D\) additions, even for infinite support.
For \(D\ge4\), \(J\le5D/2\), whence
\[
 \log |S|\le D\big(\log(4J+1)+D\log(2J+1)\big)
 \le 2D^2\log(11D).
\]
This gives (2) since \(D\le3/\epsilon\).
Shifting both sets by \(-\min S\) preserves the exceptional-set assertion by shifting \(x\) by the same amount.

### Entropy and the exact presentation

Write \(R=M/q\ge8\) and \(u_i\) for the real weights in a coordinate.
Independence and centering give \(\mathbb E Z^2\le M^2v\) and
\[
 \mathbb E Z^4\le M^4\Big(\sum_i u_i^4+6\sum_{i<j}u_i^2u_j^2\Big)\le3M^4v^2.
\]
On \(W\ne0\) one has \(|Z|\ge q/2\) and \(|W|\le2|Z|/q\), even at ties.
This yields both \(4R^2v\) and \(48R^4v^2\) as bounds on \(\mathbb E W^2\).
Concavity of the logarithm applied to the ratio of normalized Gaussian masses to actual masses on the support gives the entropy comparison in v199.
At \(t=R^{-2}\) comparison of the Gaussian sum with its integral plus one gives at most \(8+\log(1+\sqrt\pi R)\), so \(C_1=10\) works.
At \(t=\log(1+v^{-2})\) for \(v>0\), summing \(e^{-t|j|}\) gives \(1+2v^2\).
Dividing the resulting entropy bound by \(R^4v^{3/2}\) gives at most
\[
 48\sqrt v\log(1+v^{-2})+2\sqrt v/R^4.
\]
For \(v\le1\) the first term is at most \(48(\log 2+4/e)\), and for \(1\le v\le2\) it is at most \(48\).
Thus \(C_2=128\) suffices for (3), and \(v=0\) gives zero entropy directly.

Put \(h=1+H\).
Taking \(C_3=40\) gives
\[
 2\log(2M+1)-\tfrac32(\log R+10)-1
 >\tfrac12\log M-\tfrac32 H-\log 2-16>0.
\]
With \(c=2^{-16}\), \(\epsilon=cR^{-8}\) lies in the range of (2) and \(2C_2R^4\sqrt\epsilon=1\).
Each coordinate uses only \(2|S|\) independent digits, with distinct indices \(x-s\) within each coefficient list.
Hence \(v_x=w(x-S)\le2\) and summing over shifts gives \(\sum_x v_x\le2|S|\).
Each unrounded output tends to zero along the coefficient list by square summability and finite convolution.
The union of the rounded supports over the finite input set is finite.
Comparison of the joint law with the product of its marginals therefore bounds joint entropy by the sum of coordinate entropies without assuming independent outputs.
Off \(T\), the bound \(v_x^{3/2}\le\sqrt\epsilon\,v_x\) limits the total entropy contribution to \(C_2R^4\sqrt\epsilon\sum_x v_x\le|S|\).
On \(T\) the cost is at most \(\tfrac32|S|(\log R+10)\).
The strict deficit from the entropy of the uniform input rules out injectivity.

For equal rounded lists the two scaled values at each index differ by at most one, so every coefficient of \(AX'+BY'\) has modulus at most \(q<e^{-H}\).
Separation forces \(PX'+QY'=0\).
The differences cannot vanish singly in the polynomial domain or jointly for distinct inputs.
Thus \(U=-Y'\), \(V=X'\) have the required quotient, coefficient moduli at most \(2M\), and lengths at most \(K=2M|S|\).
Indeed \(\log(2M)\le42h\) and \(\log(1/\epsilon)=16\log2+8\log R\le360h\) since \(M\le2e^{40h}\).
The box estimate gives
\[
 \log K\le42h+18e^{720h}(\log33+360h)\le e^{730h}.
\]
All choices include \(H=0\) and are independent of degrees and common factors.

### Second moment and source coverage

I checked [Bownik and Speegle, Theorem 2.1](../../literature/pdf/BS13--author-journal.pdf#page=3), printed p. 556, including its attribution to Nazarov, Theorem I, and reference 13 on p. 566.
I accept the established inequality at statement and applicability depth as in [BS13-U001](../literature/BS13/Yin_U001.md#bs13-u001).
I did not inspect Nazarov's original proof.
The [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) agrees with [Deninger, arXiv:0905.0604v1, p. 1](../../literature/pdf/Den09.pdf#page=1) on Haar probability.
Only that convention is relevant here.
I found no missing substantive source input for the normalized statement.

For any nonzero integer polynomial \(F\) of length at most \(K\), each coefficient is a Fourier average bounded in modulus by \(\sup|F|\).
Thus \(1\le\sup|F|\le K\) and the number \(s\) of nonzero terms satisfies \(1\le s\le K\).
The positive logarithm is bounded by \(\log K\).
For \(s\ge2\) take the \(s\) distinct exponents \(ij\) of \(F(e^{i\theta})\) and \(E_t=\{\theta\in[0,2\pi]:|F(e^{i\theta})|<e^{-t}\}\).
For \(p_t=|E_t|/(2\pi)>0\) the exponential factor in Theorem 2.1 is one and
\[
 1\le (A_0/p_t)^{s-1}e^{-t}.
\]
Thus \(p_t\le A_0 e^{-t/(s-1)}\), also for a null set, with no frequency dependence.
Integrating the tail against \(2t\,dt\) bounds the squared norm of the negative part by \(2A_0(s-1)^2\).
A single integer monomial has zero negative part.
Outside the finite zero sets the logarithm of the quotient modulus is the difference of the two logarithms.
Applying these estimates to \(U,V\) and using the triangle inequality gives a bound \(LK\) with \(L=2(1+\sqrt{2A_0})\).
Since \(h\ge1\), taking \(C=730+\log(1+\log L)\) covers \(\log(LK)\le\log L+e^{730h}\le e^{Ch}\) and both presentation bounds.
The source supplies an absolute \(A_0\) without a numerical value.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Full statement (1) for Haar probability, both polynomials nonzero and integral, one absolute constant, and failure for arbitrary probability measures. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v203.md#shifts) | All of (2), covering, mass invariant, termination, size and simultaneous translation. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Both bounds in (3), absolute choices, joint entropy of the full list, separation, signs and sizes. |
| [Finding](#finding) | [Moment](../../claims/Yin_C_G0147_v203.md#moment) | Measurable sublevel sets, both logarithmic parts, one term, quotient and common constant. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Joint height and circle normalization. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Common majorant, reality, energy and first surviving integer coefficient at the actual height. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison for arbitrary positive parameter and the two digit moments before the new choices. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0147_v199.md#supports) | Comparison only with the earlier band of small energy. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, pure imaginary exponents, arbitrary positive-measure subsets and absolute constant. |
| [Finding](#finding) | [Mahler normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability convention only. |
