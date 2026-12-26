---
author: Yin
---

# Independent review of the zeros of balanced return polynomials in C933 v101

## Finding

At 2026-12-26T04:06 UTC I found the full [C933 v101 statement](../../claims/Yin_C_G0933_v101.md#statement) and argument mathematically supported, including (1)–(10) and the integer column example.
I found no gap in either direction of (3) or in the finite bounds.
The limiting law in this finding means weak convergence **on the plane** to Haar probability on the unit circle.
The argument gives no criterion based on the projected angles alone.
The equivalence for polynomial ideals leaves the existence of the required sequence open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in the development or repair of the proof.
I received the fixed path and digest, the objective, the requested checks and the assignment scope.
I verified SHA-256 `287E8FF684981F33B01358C73D9B97238D9AD80744AC8B9121E0A236BE56B92D` over all 16,022 working-file bytes, lines 1–301, before any assessment append.
I formed my initial findings from this text and the relevant mathematical passages of its inputs before consulting prior decisions, source assessments or review findings.
I then compared the applicable decisions, source evidence, findings, relationships and bindings at the scopes below.
I had no proposer dialogue or author defense.
This is an intermediate proof review without a Task verdict.

### Balanced relations and sign probabilities

Positive measure and irreducibility exclude roots of unity, since otherwise \(P\) divides some \(X^k-1\).
In particular \(P(1)\ne0\), and \(\alpha\ne0\) gives \(1\le |P(0)|\le e^\mu<2\).
The map sending \(F\) to \((F(1),F\bmod P)\) has kernel \(((X-1)P)\).
Indeed \(F=PQ\) with \(F(1)=0\) gives \(Q(1)=0\), with both divisions integral by monicity.
This proves the required injection of the quotient into the column group without assuming surjectivity.
Evaluation at \(\alpha\) identifies the second component with \(\mathbb Z[\alpha]\) by minimality.

For arbitrary integer columns with first coordinate one, the cosine expansion gives one term \((t/2)^w\) for each signed word of weight \(w\) and frequency zero.
Conditional independence gives the generating function in (4), with one factor \((1+y+(y-1)\cos(2\pi x_j))/2\) per site.
The polynomial identity extends through \(y=-1\).
The common coordinate forces equal numbers of both signs in every relation, hence even weight and reciprocity.
For a specified vector \(s\) the conditional probability at site \(j\) is \(|1+s_j e^{2\pi i x_j}|^2/4\).
Integration of the expanded product pairs precisely subsets with equal sums, giving (5).

If a fiber contains \(N_b\) subsets, its signed sum has modulus at most \(N_b\) and agrees with \(N_b\) modulo two.
Its square therefore agrees with \(N_b^2\) modulo four.
The all-positive choice gives \(p_0=\sum_b(N_b/2^n)^2>0\), the collision probability of two independent fair binary sums.
Summing over the \(\binom nl\) vectors with \(l\) positive signs proves both assertions in (6).
The probability law gives \(G_n(1)=1\) and the all-positive event gives leading coefficient \(p_0\), also the constant coefficient by reciprocity.
It has exactly \(n\) zeros counted with multiplicity, none at zero or one, even if \(B_n=1\).

### Finite bounds and their uniformity

I checked the grid in C281 directly.
Half-open real intervals of length one and complex squares of side \(1/\sqrt2\) make every conjugate of a same-cell difference strictly smaller than one in modulus.
The integral norm excludes any nonzero such difference.
Centering at half the total sum bounds each radius by \(n\max(1,|\beta|)^{n-1}/2\), giving the factor \(4n\max(1,|\beta|)^{n-1}\) per real dimension, twice for each complex place.
The extra coordinate has at most \(n+1\) values.
Thus the full support has size at most
\[
 S=(n+1)(4n)^d e^{(n-1)\mu}\le e^{n(\mu+e_n)}.
\]
Filling omitted positions with zeros gives \(1/S\le p_0(A)\le1\) by Cauchy–Schwarz for every mask, including the empty mask.
This proves the upper bound in (2) for the full mask.
A word survives the independent mask with probability \(t^w\).
Averaging \(2^{|A|}p_0(A)\) and using \(\mathbb E 2^{|A|}=(1+t)^n\) proves (7) for both endpoints and the intervening range.
This checks the additional coordinate in the use of v87.

For the other direction the input to v66 is \(Q=(X-1)P\), of degree \(d+1\) and unchanged total measure below \((\log 2)/2\).
The finite collision bound allows the root at one.
The periodic quotient hypothesis in v66 would fail here and is never needed.
I checked the proof for \(r=2\) in the notation of v66.

* Integrating \(\tan t\ge t\) up to the centered angle gives \(\cos^2(\pi s)\le\exp(-8\operatorname{dist}(s,\mathbb Z)^2)\), since \(\pi^2>8\).
  The Gaussian density ratio has exponent \(2(t^2-2st+ps^2)\) and prefactor \(\sqrt{1-p}\).
  On \(|t|\le1/6\) one has \(|t+\theta|\le2/3\), so the distance to the nearest integer is at least \(|t+\theta|/2\).
  The shift \(-\theta\) leaves a nonpositive exponent after including the weight.
  For \(0<p\le1/2\) and either tail \(z=\pm j/6\), the choice \(s=z/p\) gives the maximum exponent \(-2(1-p)j^2/(36p)\) at \(t=z\), since \(|t|\le2|z|\le |z|/p\) on the assigned interval.
  At \(p=0\) the observation is zero.
  The positive sum covers every interval, and division by the old density in the omission identity leaves a normalized Gaussian.
* The two integral kernel bases have unimodular transition, giving the same Gram determinant.
  The successive determinant ratio is the minimum squared coefficient norm after multiplying \(Q\) by a real monic polynomial of the prescribed degree.
  Shifting that multiplier proves monotonicity and reflecting exterior roots preserves the circle norm with leading modulus \(e^\mu\).
  The Taylor map \(T\) is injective by divisibility and the squared row norms of \(TV_N\) are at most \(N^{2h+1}\max(1,|\beta|)^{2N}\).
  The determinant bound therefore gives \(\sum_{i=\deg Q}^{N-1}(s_i-\mu)=O_Q(\log(2N))\) with nonnegative nonincreasing summands, so \(s_i\to\mu\).
* Hence \(p_i=1-e^{-2s_i}\le1/2\) eventually at fixed \(Q\).
  Substitution in the Gaussian mass bound gives \(-s_i+L_2(s_i)\) after taking logs.
  For \(y=(e^{2s}-1)^{-1}\ge1\), absorbing \((j^2y)^2\) into half the exponential bounds the differentiated summands by a summable multiple of \(j^{-2}e^{-j^2/36}\).
  The fixed initial cube cost and the summed errors in (14) are therefore logarithmic or smaller at fixed \(Q\).
* Equality in each of \(m\) independent blocks of length \(n\) forces equality of the combined residues by multiplication by powers of \(X\).
  Orthogonality for the independent difference gives the squared cosine integral bounded by \(J_2\).
  In particular
  \[
    m\log p_0\le \log J_2(I_{mn})
      \le mn(-\mu+L_2(\mu))+O_Q(\log(2+mn)).
  \]
  Taking \(m\to\infty\) after division by \(mn\) at fixed \(Q,n\) removes all polynomial-dependent costs before either input varies.

Writing \(q=\exp(-1/(54\mu))\), the bound \(e^{2\mu}-1\le3\mu\) gives \(L_2(\mu)\le2q/(1-q)\le4q\).
The logarithmic derivative of \(q/\mu\) is \((1-54\mu)/(54\mu^2)>0\) here and \(4000e^{-500/27}<1/2\).
Thus \(\mu/2\le\Delta_n\le\mu+e_n\) uniformly, with no restriction on the number of exterior roots.

### The sequential law

On the unit circle \(|G_n|\le1\) by nonnegativity and normalization.
The circle mean formula and reciprocal pairing give
\[
 \left\|n^{-1}\log|G_n|\right\|_{L^1(\omega)}
   =\Delta_n-\int\log^+ r\,d\sigma_n,\qquad
 \int|\log r|\,d\sigma_n=2\int\log^+ r\,d\sigma_n\le2\Delta_n .
\]
For an integer \(l>0\), integrating \(\log|y-a|\) against \(y^l\) selects \(-a^l/(2l)\) inside the circle and \(-1/(2l\bar a^l)\) outside.
For \(a=r\xi\) with \(1/2\le r\le1\), the lower bound \(|y-r\xi|\ge |y-\xi|/\sqrt2\) and upper bound two give an integrable majorant for the absolute logarithm.
This confirms the boundary value and the phase \(\xi^l\) on both sides.
Removing the weight \(e^{-l|\log r|}\) costs at most \(2l\Delta_n\) in addition to the Fourier bound \(2l\Delta_n\).
Conjugation supplies negative frequencies.

For the convolution kernel of v101, the constant Fourier coefficient is one and outside \(|1-y|<\delta\) the geometric sum gives the bound \(4/(m\delta^2)\).
Uniform continuity inside this arc and the vanishing mass outside it give uniform approximation by trigonometric polynomials.
Thus \(\Delta_n\to0\) gives angular convergence.
The mass with \(|\log r|>\epsilon\) is at most \(2\Delta_n/\epsilon\).
Comparing a bounded continuous test function at \(a\) and \(\xi\) on a compact annulus then gives convergence on \(\mathbb C\).

Conversely, the mean of \(n^{-1}\log(|G_n|/p_0)\) at radius \(1/R\) gives the average of \(\log^+(1/(Rr))\), equal by reciprocity to the average of \(\log^+(r/R)\).
Equation (6) bounds \(|G_n(y/R)|/p_0\) by \((1+1/R)^n\) for \(|y|=1\).
The resulting bound \(\log(1+1/R)\) on the averaged excess is uniform in the columns and their dimension.
Factoring at one gives \(\Delta_n=\int\log|1-a|\,d\sigma_n\).
If \(R\ge2\) and \(|1-a|>2R\) then \(r>R\) and \(|1-a|/(2R)\le r/R\), so the excess over \(\log(2R)\) is covered by the tail estimate.
At the other end clamping the logarithm from below can only raise the integral.
The clamped test is bounded continuous, so one may first take the weak limit, then \(R\to\infty\), then \(\epsilon\downarrow0\).
The limiting mean of \(\log|1-y|\) is zero, with an integrable singularity.
This proves \(\limsup\Delta_n\le0\), sufficient since \(\Delta_n\ge0\).
It requires no lower tail estimate near one.

For the polynomial inputs, only the implication from \(\mu\to0\) uses \(e_n\to0\).
Conversely \(\mu\le2\Delta_n\).
In v35 the bound \(2\binom ji\) on each coefficient at multiplicative measure at most two gives attainment of the bounded-degree minima.
If the unrestricted infimum is zero there are strict drops tending to zero.
Below \(\log 2\) the leading coefficient has modulus one, and stripping a zero root or taking a positive-measure proper factor would contradict a strict drop by additivity and nonnegativity.
After sign normalization these records meet the hypotheses once \(\mu\le10^{-3}\).
One can choose \(n\) separately for each degree so \(e_n\to0\).
In the other direction each input has strictly positive total measure.
No power-degree or reciprocity conclusion about those records is required.

### The finite annuli

The constant term of \(B_n\) is one, so (9) holds even if its degree is less than \(n\).
The pointwise bound \(u(z)\le\log(1+|z|)\) gives \(0\le m_r\le r\) for the mean.
At every allowed \(x\), evenness and (7) give \(u(\pm x)\ge x-x^2/2-x/4\ge x/2\).

Since \(|b|<1\), the kernel series converges absolutely and uniformly against an integrable boundary logarithm.
For a root \(a\), summing the linear-factor coefficients at \(a/R\) gives \(\log|x-a|\) when \(|a|\ge R\), including equality.
For \(|a|<R\) the sum gives \(\log|R-\bar a x/R|\), and
\[
 |R-\bar a x/R|^2-|x-a|^2=(R^2-|a|^2)(1-x^2/R^2)>0 .
\]
Averaging the two kernels at opposite \(b\) cancels every odd term.
The deviation of the average from one is bounded by \(2b^2/(1-b^2)\).
Integrating this deviation against the nonnegative \(R-u(Ry)\) costs at most \(2Rx^2/(R^2-x^2)\), since the mean of the deficit is \(R-m_R\le R\).
Thus \(m_{16x}\ge(1/2-32/255)x>x/3\), so \(m_{16x}-m_{x/12}\ge x/4\).

Each zero contributes at most \(\log(192)/n\) to this difference, and a zero outside \(16x\) contributes nothing.
The closed disk \(|z|\le s\) for \(s>0\) contains at most \(2ns/\log2\) zeros by the mean at \(2s\).
Subtracting even the entire closed disk at \(x/256\) gives a valid lower bound for the inclusive annulus.
The inequalities \(\log192<8\log2\) and \(32/47<\log2<3/4\) give
\[
 \frac1{4\log192}-\frac1{128\log2}>\frac3{128\log2}>\frac1{32},
 \qquad \frac{32}{\log2}<47 .
\]
This covers multiplicities and both endpoints whenever the prescribed interval of scales is nonempty.

### Exact tests and the exceptional zeros

Balance excludes weight one, and weight two would give \(\alpha^i=\alpha^j\) for distinct indices.
The coefficients of \(t\) and \(t^2\) in \(\log B_n(t)\) therefore vanish, forcing both inverse power sums to vanish.
Inversion reflects a half-plane through zero and rescales each point by a positive factor.
After rotation into the closed left half-plane, the first sum forces each real part to vanish, and the second is then the negative sum of squared moduli.
This is impossible for a nonempty multiset of nonzero inverse roots.
The constant case is allowed, but (7) at one excludes it eventually for fixed \(P\), and also along (3) with \(e_n\to0\).

In \(\log G_n(e^t)\) the term \(\log B_n(\tanh(t/2))\) has zero first and second derivatives at zero.
The binomial term gives mean \(n/2\) and variance \(n/4\).
The second derivative of \(\log(e^t-a)\) at zero is \(-a/(1-a)^2\), giving (10) after taking real parts and dividing by \(n\).
On the circle this equals \(1/|1-a|^2\), minimized only at \(-1\).
Thus the all-circle case forces \(G_n=((1+y)/2)^n\) by normalization and \(B_n=1\) by (1).

Off the open disk \(|1-a|<\epsilon\) the absolute value of the integrand is at most \(\epsilon^{-2}+\epsilon^{-1}\).
The boundary meets the limiting circle at just two points for \(0<\epsilon<2\), so continuous cutoffs control both the integral and the omitted mass.
With \(\theta=2\arcsin(\epsilon/2)\), the retained integral is
\[
  \frac1{2\pi}\left[-\frac12\cot(t/2)\right]_{\theta}^{2\pi-\theta}
  =\frac{\sqrt{4-\epsilon^2}}{2\pi\epsilon},
\]
and the omitted mass is \(\theta/\pi\).
Choosing increasing index thresholds for \(\epsilon=1/j\) so both errors stay below \(1/j\) thereafter makes the retained contribution diverge and the omitted fraction tend to zero.
By (10) the omitted contribution tends to \(-\infty\) in total with the \(1/n\) normalization.
This argument determines only the aggregate sign on the omitted set.

### What the integer columns establish

For any \(1\le k\le h+1\) selected columns the first \(k\) rows form an invertible Vandermonde matrix at distinct integers.
Thus \(B_n(t)-1=O(t^{h+2})\), giving the asserted derivatives at one after substitution in (1).
The same sign and fiber calculation gives (5)–(6).
After conditioning on all but one bit in each occupied block, the \(m=\lceil n/h\rceil\) free bits are fair and the powers of two distinguish all \(2^m\) choices, even with a partial last block.
Each conditional atom, hence each unconditional atom, has mass at most \(2^{-m}\), which also bounds the collision probability.
The last coordinate ranges from zero to at most \(h(2^m-1)\) and each power coordinate from zero to at most \(n^{l+1}\).
The reciprocal support bound thus gives
\[
 \frac{m\log2}{n}\le\Delta_n\le
 \frac{m\log2+\log(h+1)+(h+1)\log 2+
        (h+1)(h+2)\log(n)/2}{n}.
\]
This proves the fixed-\(h\) limit and permits choosing \(n\) large after \(h\) for the diagonal zero law and the same exceptional-set conclusion.
The small error at fixed \(h\) need not be uniform in \(h\).

In \(W\) the pair at \(hk,hk+1\) has coefficients \(c_k,-c_k\), where \(c_k=(-1)^{s_2(k)}\) and \(s_2(k)\) counts the ones in the binary expansion of \(k\) for \(0\le k<2^h\).
The pairs are disjoint by binary uniqueness and \(h\ge3\).
The order \(h+1\) at one annihilates each power sum since the corresponding operator is \((X\,d/dX+1)^l\) evaluated at one.
The last coordinate cancels within each pair, but translation by \(h-1\) puts the pair in blocks \(k\) and \(k+1\), giving \(-c_k2^k\).
Summing gives \(-\prod_{l=0}^{h-1}(1-2^{2^l})\ne0\).
Both words fit as soon as \(n\ge h2^h+1\), compatible with the preceding choices.
This disproves closure under translation for these relations.
The example supplies no sequence of positive polynomial measures tending to zero.

### Source evidence and scope of previous checks

I used the local source inspections for the stated editions and checked applicability without consulting the originals or independently auditing the external proofs.
Den09, arXiv:0905.0604v1, §1, pp. 1–2, gives the natural logarithm with Haar probability.
The questioned height sentence has no role since there is no division by the degree.
For Hay59, TIFR electronic edition, Part I, §1.2, printed pp. 1–4, I accept the centered corollary (1.2) with the real log modulus as supported by the recorded proof passages.
The electronic display issue does not affect that use.
Both polynomials are entire and nonzero at the center, and boundary zeros have integrable logarithms and zero Jensen weight.
The weighted estimate was checked by the Fourier calculation above.
For v66 the nonnegative Gaussian mixtures are Borel measurable on products of finite center measures, counting measure and Lebesgue measure, all \(\sigma\)-finite.
Tao11, preliminary edition, Theorem 1.7.15, printed pp. 200–201, applies in either order.

I verified that the first 438 lines of v35 and 549 lines of v87 reproduce the respective digests in R1890 and R2037.
I used their independent findings only for the strict records and the Haar and mask calculations.
R535 records self-review of C281, whose grid estimate I checked independently.
The first 472 lines of the current v66 contain 27,646 bytes, whereas R2008 reviewed 27,558 bytes.
The decision records a subsequent integration citation.
I checked the current finite collision argument directly, including that step, and used R2008 only for comparison at the matching mathematical interfaces.
I found no unresolved mathematical input at the scope of v101.

One attribution remains to be verified.
The uniform approximation in v101 lines 159–160 is the classical Fejér approximation for continuous functions on the circle.
The supplied passages give no precise source locator for that result.
The direct kernel estimate above verifies the argument, so the remaining work is to identify and cite a matching statement within the main agent's source scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v101 statement](../../claims/Yin_C_G0933_v101.md#statement) | Full hypotheses, definitions, (1)–(3), annulus bounds, quantifiers and unrestricted equivalence. |
| [Finding](#finding) | [Sign probabilities](../../claims/Yin_C_G0933_v101.md#signs) | All integer columns with common coordinate, (4)–(6), congruence and kernel of the polynomial map. |
| [Finding](#finding) | [Collision bounds](../../claims/Yin_C_G0933_v101.md#collision) | Both finite inequalities, exponential error, all mask supports and (7) for every retention probability. |
| [Finding](#finding) | [Zero law](../../claims/Yin_C_G0933_v101.md#limit) | Circle and Fourier formulas, (8), angular and radial control, uniform tail estimate and converse on the plane. |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_G0933_v101.md#annulus) | Equation (9), boundary logarithms, both kernels, closed disks, multiplicities and numerical constants. |
| [Finding](#finding) | [Exact tests](../../claims/Yin_C_G0933_v101.md#moments) | Half-planes, constant case, variance, (10), circle equality, cutoff integral and diagonal exceptional set. |
| [Finding](#finding) | [Integer columns](../../claims/Yin_C_G0933_v101.md#columns) | Independence, derivatives, atom and support bounds, both limits, translation failure and ideal restriction. |
| [Finding](#finding) | [Opening scope](../../claims/Yin_C_G0933_v101.md#zeros-of-the-polynomial-counting-balanced-integral-returns) | Interpretation of the limiting law, tail control, finite scales and comparison in the opening paragraphs. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective, degree range and total natural logarithm only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment and strict decreases through the monic irreducible reduction in (9). |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and R1890 at that scope. |
| [Finding](#finding) | [C933 v87 conventions](../../claims/Yin_C_G0933_v87.md#statement) | Unit, nontorsion and return conventions for the comparison with the added coordinate. |
| [Finding](#finding) | [v87 Haar calculation](../../claims/Yin_C_G0933_v87.md#proof) | Equation (9) and the masked support and collision argument in (10), including the empty mask. |
| [Finding](#finding) | [v87 decision](../../claims/Yin_C_G0933_v87.md#decision-partitions-of-one-signed-support) | Selection of the Haar argument and R2037 for those identities. |
| [Finding](#finding) | [C281 v1 statement](../../claims/Yin_C_G0281_v1.md#statement) | Binary support for a nonzero algebraic integer of arbitrary degree and all positive lengths. |
| [Finding](#finding) | [C281 argument](../../claims/Yin_C_G0281_v1.md#argument) | Minimal polynomial, centering and the original evaluation set. |
| [Finding](#finding) | [C281 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Equation (1), strict norm separation, real and complex cell sizes and product bound. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selection of the original support estimate and its self-review. |
| [Finding](#finding) | [C933 v66 statement](../../claims/Yin_C_G0933_v66.md#statement) | Definition (1) at power two and finite collision entropy for a monic polynomial with a unit-circle root. |
| [Finding](#finding) | [v66 Gaussian estimate](../../claims/Yin_C_G0933_v66.md#proof) | Cosine domination, positive density ratio, central branch and tail estimates at power two. |
| [Finding](#finding) | [v66 integration](../../claims/Yin_C_G0933_v66.md#omissions) | Normalization of (11) and nonnegative mixtures, including the current integration citation. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Integral bases, squared residual, monotonicity, reflection and leverage in (12). |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Injectivity, row norms, determinant estimate (13) and convergence at fixed polynomial. |
| [Finding](#finding) | [v66 iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Cutoff, initial cube, Lipschitz bound, summed errors and (14)–(15) for power two. |
| [Finding](#finding) | [v66 finite collision](../../claims/Yin_C_G0933_v66.md#masks) | Difference integral and disjoint block repetition removing the fixed-polynomial error. |
| [Finding](#finding) | [v66 source roles](../../claims/Yin_C_G0933_v66.md#inputs) | Local derivation of the finite estimates and dependence of the initial cutoff on the polynomial. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Adoption of the collision estimate, R2008 and the later integration reference. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U001.md#source-and-inspection) | arXiv:0905.0604v1, Section 1, pp. 1–2 and extent of recorded inspection. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, integrable logarithms, leading coefficient and total logarithmic root formula. |
| [Finding](#finding) | [Den09 height finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | Distinction between total measure and absolute logarithmic height. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | TIFR volume 17 and mapping of printed pp. 1–4 to electronic pp. 5–8. |
| [Finding](#finding) | [Hay59 circle formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered (1.2), sign, multiplicity, boundary zeros and display qualification. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15 for the nonnegative products in v66. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding, relationship and binding for the strict record reduction in v35. |
| [Finding](#finding) | [R2037](Yin_R_G2037_v1.md#finding) | Independent finding, relationship and binding for the signed expansion and mask normalization in v87. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review relationship and C281 bindings for the strict norm grid and complex multiplicities. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent finding and bindings for the earlier v66 Gaussian iteration and collision bound, compared with the current proof. |
