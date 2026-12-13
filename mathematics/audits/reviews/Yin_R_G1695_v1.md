---
author: Yin
---

# Independent whole-proof review of small exterior depth in C0917 v108

<a id="finding"></a>
## Finding on the counterexample and its limits

**I recommend acceptance of [C0917 v108](../../claims/Yin_C_G0917_v108.md#statement) for every fixed \(2<p<\infty\) at the stated list and prefix scope.**
I found no mathematical gap or unresolved necessary premise.
The bound excluded is uniform in the horizon under fixed upper bounds on the indicated costs.
I read the qualification about \(W_H\) as concerning uniform control from (3) alone.
This finding makes no adoption or Task decision.

I completed the review at 2026-12-13T08:13 UTC as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received no proposer discussion, defense or earlier verdict on this candidate.
I checked the statement, all four proof sections, constants, implications and dependency arguments before consulting the corresponding project review findings.
The fixed input was the full 150 lines of `mathematics/claims/Yin_C_G0917_v108.md`, SHA-256 `47BA06E989E3E9FFE3E1BEAA0FBF04621AC64A9FF99044A760FA4EA43655C79E`.

### Admissibility and depth (lines 10–73)

Fix \(p\) first.
For every sufficiently large integer \(a\), every even \(N\ge a^{8p/(p-2)}\) and either choice of \(c\), the construction permits an outcome depending on all these parameters.
It requires neither an arbitrary prescribed horizon nor a common outcome for varying \(p\).
Indeed \(a_b>3a/4-\sqrt a>a/2\) for \(a>16\), and all \(M_i=Na_i\) are distinct with \(M_b\le M_i\le H=Na\).
Only the divisor \(l=1\) can have \(n/l\) occupied for \(n\le H\), so \(Je=e\) there.
The mass and its octave maximum both equal \(b=\lfloor\sqrt a\rfloor\).
The first choice gives \(M_1=H\).
The second gives \(3H/8<H/2<M_b\le M_1\le3H/4\), and real octave endpoints are allowed.

Each group contributes exactly \(N\) labels, including both copies at a real phase and all repetitions across draws.
All weights are one, so conjugation preserves the weighted multiset and every distinct base has positive combined weight.
The \(M_i\)-th power of either member is \(\alpha_i=e^{t_i}\) since \(2\sinh t_i=a_i\).
The displayed monic polynomial has constant term \(-1\), making both the base and its inverse integral regardless of reducibility.
For every outcome \(u_i>0\), and \(\alpha_i\le a_i+1\) gives
\[
  0<\Delta=\sum_i N u_i=\sum_i t_i/a_i
      \le 2b\log(a+1)/a\longrightarrow0 .
\]
This is the full unweighted depth in v104, with no division by the list length.

### Simultaneous estimate (lines 75–115)

For \(\gamma=e^{u+i\theta}\), the reflected term \(\bar\gamma^{-n}\) has the same phase \(e^{in\theta}\) as \(\gamma^n\).
Thus the pair contributes \(2\sinh(nu)/n\) times \(2\cos(n\theta)\).
At \(M_i\) the group contributes \(Na_i/M_i=1\) exactly.
At any other positive \(n\le H<2M_i\), including another target, the ratio \(e^{2\pi\mathrm i n/M_i}\ne1\) has \(M_i\)-th power one.
Averaging over the full residue set centers each real summand, with no coprimality condition.
Independence is between draws, with each conjugate pair treated as one summand.

Put \(s=\lceil p/2\rceil\).
The even moment expands without absolute values since \(Z_i(n)\) is real.
Any singleton draw index contributes zero by independence.
At most \(s\) distinct indices occur in a contributing tuple, and allowing all assignments to \(k\) ordered labels overcounts them safely.
Consequently off the target
\[
 \mathbb E|Z_i(n)|^{2s}
 \le 2^{2s}\sum_{k=1}^s (N/2)^k k^{2s}
 \le 2^{2s}s^{2s+1}N^s,\qquad
 \|Z_i(n)\|_{L^p}\le D_p\sqrt N,\quad D_p=2s^{1+1/(2s)} .
\]
The last step uses probability mass one and \(p\le2s\).
The positive power series for \(2\sinh(nu_i)/n\) gives its maximum at \(H\).
Since \(Hu_i<2t_i\), this maximum is bounded by \(a_i\sqrt{a_i^2+4}/(Na)\le2a/N\).
The centered group error vanishes at its own target, so its product-space norm is at most \(2D_p H^{1/p}a/\sqrt N\).
Summing these norms gives
\[
 \left(\mathbb E\sum_{n\le H}|r_n-(Je)_n|^p\right)^{1/p}
 \le 2D_p b a^{1+1/p}N^{-(p-2)/(2p)}
 \le 2D_p a^{-5/2+1/p}.
\]
In particular the lower bound on \(N\) saves \(a^4\) for every fixed \(p>2\), with no upper bound on \(N\).
At \(p=2\) the power of \(N\) vanishes.
The estimate uses counting measure in \(n\) and requires no independence across frequencies.

On the finite sample space at least one outcome has total \(p\)-th power error at most its mean.
The same error bound holds for this outcome through \(H\) and on every smaller prefix.
The supremum error is at most the counting \(\ell^p\) error, so uniformly \(r_n=o(1)\) before \(M_b\), \(r_{M_i}=1+o(1)\) at every target and \(\max_{n\le H}|r_n|=1+o(1)\).
This proves (1)–(3) with the asserted quantifiers.

### Exterior conjugates (lines 117–133)

The quadratic for \(\alpha_i\) has neither possible rational root \(\pm1\), and the other root is \(-1/\alpha_i\).
Thus \(E\) is real quadratic.
Since \(F=E(\gamma)\) is separable, the \(d\) extensions of the chosen embedding give distinct images with \(M_i\)-th power \(\alpha_i\), all of modulus \(e^{u_i}\).
Their product lies in \(E\), and both that product and its inverse are algebraic integers.
Changing its sign to be positive gives a unit \(\xi=e^{du_i}>1\).
Unlike the reciprocal case of [C0345 v181](../../claims/Yin_C_G0345_v181.md#norm), both rational norm signs must be allowed.
For \(1<\xi<3/2\) the trace would satisfy either \(2<\xi+\xi^{-1}<13/6\) or \(0<\xi-\xi^{-1}<5/6\), excluding both signs by integrality.
Even one copy of each of these exterior images therefore costs at least \(\log(3/2)\).
Once the entire depth is smaller, every selected base lacks at least one exterior conjugate in the entire list, even allowing other groups to supply images.
This holds for every outcome.
Any nonzero integer polynomial with such a root contains all those conjugates and has leading coefficient of modulus at least one.

### Quadratic cost and first crossings (lines 135–148)

I checked [v104 (4)](../../claims/Yin_C_G0917_v104.md#multiplier) for arbitrary \(m\ge1\), with \(\delta=\Delta\in(0,1)\).
For \(S=\{j:mu_j\ge1\}\) in occurrence notation, its product \(D\) has \(d_0=1\) and circle modulus \(e^{\sum_S u_j}\).
Orthogonality gives \(\sum_{k\ge1}|d_k|^2\le(e^2-1)\Delta\) by convexity.
The Taylor coefficient of \(-zD'/D\) at degree \(n>0\) is \(nr_{S,n}\) because every weight is one.
After multiplication by \(D\) all interior poles cancel even for repeated labels, and truncating the Taylor series of the logarithmic derivative at \(m\) preserves the product coefficient at \(m\).
On the circle each \(zD_j'/D_j\) is the mass-one Poisson kernel at \(1/\gamma_j\).
Hence the retained contribution to the coefficient at \(m\), after division by \(m\), costs at most \(e|S|/m\le e\Delta\).

For \(mu_j<1\), the two Poisson modulations have sum of coefficients
\(e^{mv}(e^{-v|n-m|}+e^{-v|n+m|})=e^{nv}+e^{-nv}\) after scaling, for \(0\le v\le u_j\) and \(1\le n\le m\).
At \(v=0\) the Poisson probability is interpreted as the point mass at one.
Rotation by \(\bar\gamma_j/|\gamma_j|\) supplies the required phase under the \(z^{-n}\) convention.
Integration costs at most \(2eu_j\) per occurrence.
The factor \(n/m\) becomes \(1-k/m\) for \(k=m-n\), giving the degree \(m-1\) Fejér mean of \(D\) with supremum at most \(e\).
Thus the omitted contribution costs at most \(2e^2\Delta\).
Isolating \(d_0r_m\) and applying Cauchy–Schwarz to the rest gives
\[
 |r_m|\le (e+2e^2)\Delta+\sqrt{(e^2-1)\Delta Q_m},
 \qquad Q_m=\sum_{1\le n<m}(n/m)^2|r_n|^2 .
\]
This only uses the factor and additional-list calculations in [v95](../../claims/Yin_C_G0917_v95.md#cutoff), with no main-list power condition.

Take \(m=M_b\) and \(x=Je-r\).
Eventually \(|r_m|\ge3/4\) and \((e+2e^2)\Delta\le1/4\).
Since \(x_n=-r_n\) for \(n<m\),
\[
 \frac{1}{4(e^2-1)\Delta}
 \le Q_m
 \le \sum_{j\ge0}4^{-j}\sup_{1\le T\le H}\|x|_{I_T}\|_2^2
 =\frac43\sup_{1\le T\le H}\|x|_{I_T}\|_2^2 .
\]
Use the nonempty octaves ending at \(m2^{-j}\), omitting \(m\) from the first sum over indices.
This forces divergence of the supremum of quadratic norms, without asserting divergence on every octave.

For fixed \(0<\eta<1\), the [first crossing in v104](../../claims/Yin_C_G0917_v104.md#threshold) exists since a surviving base gives a pole at its reciprocal in \(\sum n r_nz^n\), impossible for bounded \(B_k(r)\).
Up to that crossing \(Q_k\le(k-1)B_{k-1}(r)/k<\Delta^{-1+\eta}\) for \(k\ge2\), with \(Q_1=0\).
The resulting maximum of \(|r_k|\) through the crossing is \(O(\Delta^{\eta/2})\).
Indeed \(B_{m-1}(r)\ge Q_m\gg\Delta^{-1}\), so the crossing precedes \(m\) eventually.
The order-one values at the occupied indices occur beyond that initial segment.

### Implications and limits (lines 10–13, 35–37 and 148–150)

Take \(g=0\) and \(x=Je-r\).
The zero measures give \(W_H(g)=0\), and every octave norm of \(x\) is bounded by the vanishing global \(\ell^p\) norm.
For every fixed \(C>1\) and every fixed positive upper tolerance on \(\Delta\), the costs thus fit the proposed replacement in [v107](../../claims/Yin_C_G0917_v107.md#statement) eventually, while \(A=b\to\infty\).
In particular, for fixed \(S=(KpC)^{1000p}\) even \(\Delta\le e^{-(S+2)^7}\) cannot imply the conclusion of (20).
For the analogue of (19) one must account for its moving threshold.
Fix an integer \(q\) with \(\log(2+q)\ge S\) and, once \(b\ge q\), truncate at \(H'=M_{b-q+1}\) keeping the same exterior list.
Exactly \(q\) targets remain, all above \(H'/2\), and the errors only restrict.
Now \(L'=\log(2+q)\) is fixed and eventually \(\Delta\le e^{-(L')^7}\).
This argument does not require that last inequality at the original growing \(L\).
The actual uniform error \(\epsilon=\max|r_n|\) tends to one, so neither original assertion is contradicted.

For clarity, (3) gives a dimension-dependent estimate \(W_H(x)\le H^{1/2-1/p}\|x\|_p\) by using the polynomial densities \(\sum_{n\le h}(n/h)x_nz^n\) at each \(h\) and bounding their integral norms by their quadratic norms.
The loss cannot be dropped for arbitrary data satisfying (3).
As a check, let \(D\) be the largest power of two at most \(H/2\) and put signs times \(a/\sqrt N\) on the last \(D\) indices, zero elsewhere.
Use the signs of the first polynomial in the [Rudin–Shapiro recursion](../literature/Erd14/Yin_U001.md#erd14-u001), §1, pp. 2–3, (1.1).
Starting at \(P=Q=1\), the step \(P\pm z^d Q\) at length \(d\) concatenates signs and doubles the sum of squared moduli on the circle, giving \(\|P\|_\infty\le\sqrt{2D}\).
These data have norm at most \(H^{1/p}a/\sqrt N\).
Testing any interpolant at \(h=H\) against \(z^{-(H-D+1)}P(z^{-1})\) gives pairing at least \(Da/(2\sqrt N)\), hence variation \(\gg a\sqrt{D/N}\gg a^{3/2}\).
This checks only the inference from the norm estimate.
It makes no assertion about divergence of \(W_H\) for the actual selected residuals.

The example concerns freely chosen exterior lists.
It establishes neither alternative for total Mahler measure in the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Sources and prior evidence

I found the inputs adequately identified and applicable at these scopes.
For Minkowski's inequality I checked Christoph Kehle, [Keh25](../../literature/pdf/Keh25.pdf), MIT 18.102, May 2025, Lemma 1.44, printed and PDF p. 12.
It states the sequence inequality for \(1\le p<\infty\) and leaves the proof to an exercise.
Flattening the finite array with each outcome weighted by its probability to the power \(1/p\) gives that norm exactly.
The bound used here also follows directly by integrating \(|\sum_i f_i|^p\le b^{p-1}\sum_i|f_i|^p\) for the group errors.
For the multiplier I checked the [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) and [modulation](../../claims/Yin_C_G0917_v29.md#endpoint) and the recorded identifications in [GMR18 v2, §7, p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001), [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) and [Smy08, §4](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems).
The constant scaling of a disk factor leaves its logarithmic derivative unchanged, and the nonnegative kernel \(m^{-1}|1+\cdots+z^{m-1}|^2\) has integral one.

After the independent checks I compared [R1686](Yin_R_G1686_v1.md#finding) on (4) and the crossing.
The first 12,606 bytes of v104 reproduce its reviewed SHA-256.
I also compared the relevant passages of [R1648](Yin_R_G1648_v1.md#finding), [R1636](Yin_R_G1636_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R0562 v181](Yin_R_G0562_v181.md#trinomial-factor-gap).
Only the indicated v104 estimates enter as substantive prior project results.
The definitions, the comparison with v107 and the relative-norm idea do not require the other claims' full theorems.
I found no circularity.
This is a mathematical proof review without a new whole-source audit, proof-assistant verification or Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v108 statement](../../claims/Yin_C_G0917_v108.md#statement) | Entire claim, (1), both support alternatives, limiting maxima, missing conjugates, failure of a uniform octave bound and limits. |
| [Finding](#finding) | [v108 construction](../../claims/Yin_C_G0917_v108.md#construction) | Floors, endpoint ranges, all allowed even sizes, divisors, paired samples, units, multiplicities and (2) for every outcome. |
| [Finding](#finding) | [v108 moments](../../claims/Yin_C_G0917_v108.md#moments) | Resonances, centering, moment count, dependence on the exponent, product norm, (3), simultaneous choice and uniform errors. |
| [Finding](#finding) | [v108 orbit restriction](../../claims/Yin_C_G0917_v108.md#scope) | Every base, extension degree, unit and trace with both norm signs, depth lower bound and polynomial consequence. |
| [Finding](#finding) | [v108 quadratic cost](../../claims/Yin_C_G0917_v108.md#quadratic) | Weighted lower bound before the first target, octave divergence, comparison with first crossings, interpolation and scope limits. |
| [Finding](#finding) | [v104 statement](../../claims/Yin_C_G0917_v104.md#statement) | (1)–(2) only for the first crossing and exterior maximum at fixed exponent. |
| [Finding](#finding) | [v104 lists](../../claims/Yin_C_G0917_v104.md#scale) | Unit occurrence weights, survival, unsigned depth, reflected phase, quadratic scale and threshold. |
| [Finding](#finding) | [v104 multiplier](../../claims/Yin_C_G0917_v104.md#multiplier) | (4) at all positive integers, analytic cancellation, shallow interpolation, Fejér mean and absolute constants. |
| [Finding](#finding) | [v104 first crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Existence and maximum up to the crossing, distinguished from the predetermined horizon. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Factor and additional-list identities behind v104 (4) only. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single-factor boundary derivative and cancellation in (8). |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Two integer modulations and phase in the interpolation underlying (12). |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor weights, counting measure, zero extension on prefixes and real octave endpoints. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate weighted interpolation at every integer cutoff and the zero list. |
| [Finding](#finding) | [v107 statement](../../claims/Yin_C_G0917_v107.md#statement) | Comparison only with (1), (19) and (20), including both tolerances and the fixed cost parameter. |
| [Finding](#finding) | [C0345 v181 norm](../../claims/Yin_C_G0345_v181.md#norm) | Embedding and relative-norm mechanism only, with the sign restriction removed and checked directly in v108. |
