---
author: Yin
---

# Independent review of the degree cost of correcting a common power

## Finding

I found no mathematical gap in [C904 v329](../../claims/Yin_C_G0904_v329.md#statement), including (2)–(4), the bounded degree consequence and the scope of the periodic example.
This finding covers the complete intermediate argument at the working revision with SHA-256 `F30EA8E33EE67343701339E470853560C81F155B5A4170F16BCEF1377C39959E`.
The review took place at 2026-12-30T14:40 UTC for Sheng Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld, then compared the relevant fixed decisions, selected review passages and local source inspections.
I used the introductory delegate observations only as motivation.
The proof gives necessary conditions for these prescribed residues and leaves the existence of shrinking records undecided.

### Hypotheses and the finite estimate

On strict records below $\log 2$, the constant coefficient is a unit by the root product and exclusion of a removable zero root.
Additivity and nonnegativity on integer factors force irreducibility.
If a positive power generates a proper subfield $L$ of $\mathbb Q(\alpha)$, each fiber over an embedding of $L$ has a common root modulus.
Taking the relative norm $\gamma$ of $\alpha$ therefore gives $m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0$ in smaller degree, contradicting strict decrease even at equality.
This verifies the required power condition without using reciprocity.

For $e<n$ the matrix of powers $1$ through $n$ is a Vandermonde matrix times a nonsingular diagonal.
The vector of evaluations of $Q$ is nonzero, so the first index $j$ exists and is unchanged under every embedding.
The coefficients of $D$ are integral and $D(0)$ is a unit.
Thus multiplication by either $X$ or $X^{-1}$ preserves the integral remainder lattice, proving contraction for every Laurent input.
Evaluation of $X^{j-k}DQf$ at $\beta$ cancels the simple pole and gives $c\beta^jD'(\beta)Q(\beta)$, including zero when $Q(\beta)=0$.
Interpolation gives leading remainder coefficient $cb_j$ for every integer $k$.

The finite maximum is multiplicative by reduction after scaling, and $\|D\|_v=1$.
For the nonzero scalar $cb_j$ the product formula gives
$$
\mathbb E_\sigma\log\frac{|\sigma b_j|}{n\ell(Q^\sigma)}
=-\frac1l\sum_v\log|cb_j|_v
 -\mathbb E_\sigma\log|n\sigma c|-\mathbb E_\sigma\log\ell(Q^\sigma).
$$
Use $|cb_j|_v\le\|Q\|_v\|f\|_v$ and enlarge only $\log\|f\|_v$ to its positive part.
This yields exactly $-C_f-h_\ell(Q)$ as a lower bound, with no restriction on the valuations of $c$.
Both complex embeddings in a conjugate pair count, and scaling $Q$ cancels by the same product formula.

### Reflection and the two interval bounds

The powered list has a nonzero integral discriminant $\Delta_j$ and exterior logarithmic sum at most $j\mu$ at each embedding.
For two points in the closed disk the disk inequality bounds their distance, and for two exterior points reflection divides their distance by the product of their moduli.
For a mixed pair the normalized distance equals the disk kernel modulus.
The smoothing step follows from $|1-r^2z|^2-r^2|1-z|^2=(1-r^2)(1-r^2|z|^2)$.
The absolutely convergent energy series is consequently bounded by
$$
2(n-1)j\mu-\log|\sigma\Delta_j|+n(n-1)\log(1/r)+n\log(1/(1-r^2)).
$$
The discriminant term has nonpositive average by its integral norm, even for an arbitrary subset.
After division by $n^2$, keeping frequency one gives the first estimate in (6).
At $j=1$ the weights $r^{2l}$ are at least $\exp(-4)$ through $2n$, giving the second estimate since eventually $\mu\le1$.

For $h\ge1$ the Poisson measures or boundary atoms give the stated moments and $0\le\tau_h\le\tau_0$ with mass at most $M=\min(1,\mu/(n\rho))$.
The two frequencies $\pm j$ in $K_m$ have combined weight at least one through $m$.
Pointwise positivity permits replacing the second measure by $\tau_0$.
Cauchy–Schwarz on the nonconstant frequencies and absorption of $Z_h/2$ give
$$
\sum_{j=1}^m|\widehat\tau_h(j)|^2\le Z_h\le 2M+2\sum_{j=1}^{2m}|v_j|^2.
$$
The last sum has mean $O(m\lambda)$ by (6), uniformly in $h$.
Minkowski applied to the exponential series gives an absolutely summable bound in the Euclidean norm over indices with mean square over embeddings.
Its squared error is $O((\exp(2m\rho)-1)^2(M+m\lambda))$.
For $m\rho\ge1$ use $M\le m/n$, and for $m\rho<1$ use $(m\rho)^2M\le m/n$.
Adding the reflected part gives the first bound of (7).
Squaring the direct bound $2j\mu\exp(j\rho)/n$ and summing gives the other bound, including the factor $m^3$.

### Sparse multiplication with unrestricted gaps

For bounded $q$ the triangular coefficient recursion has uniformly bounded inverse at each of the finitely many indices since $|H(0)|\ge c_0$.
On a violating subsequence with $q\to\infty$, fixed support count allows simultaneous limits of all ordered exponents divided by $q$, including infinity.
The constant term stays in $H_0$, and one fixed $\eta>0$ separates all remaining shifts from zero on this subsequence.

For $0<c<a\le1$ the difference of the two squared geometric sums has the required Fourier coefficients after division by $m_2-m_1$.
Its normalized integral of absolute value is at most $(m_2+m_1)/(m_2-m_1)$, so the tapered polynomial $TW$ is uniformly bounded up to the boundary.
Integration on smaller circles gives $\|W\|_2\le1$ in coefficient norm.
A shift by $l$ changes the weights by at most $l/(m_2-m_1)$.
Since $\ell(H_0)\le1$ and $\deg H_0=o(q)$, commuting $H_0$ past $T$ costs $o(1)$ in the full norm.
The last nonzero weight has index less than $aq$, so the stated prefix hypothesis gives $\|H_0TW\|_2\to0$.
Jensen at zero applies also with circle zeros.
Using $|H_0|\le1$ gives the sublevel measure bound $\log(1/c_0)/\log(1/\epsilon)$.
The squared norm of $TW$ is bounded by a fixed multiple of this measure plus $\epsilon^{-2}\|H_0TW\|_2^2$.
Taking the limits in that order controls every index through $cq$.

Below $\eta q$ the large shifts contribute nothing.
Once the prefix through $cq$ is small, every large shift contributing below $\min(1,c+\eta)q$ uses that prefix and the sum of its multiplier moduli is at most one.
Starting at $c=\eta/2$ and advancing by $\eta/2$ reaches the step with $a=1$ after finitely many applications, giving every fixed $\theta<1$.
This proves (8) even with shifts beyond the observation interval and requires no uniform separation across different subsequences.

### Transfer to the first nonzero coefficient

Reversing $Q^\sigma$ gives $[z^{e+i}]HT=\sigma b_i/(n\ell(Q^\sigma))$ for every $i\ge1$.
Vanishing for $i<j$ and convolution with $\ell(H)=1$ reduce the prefix below $q=e+j$ to the norm of $T$ through $e$.
For the selected list the squared norm of $F-1$ is $\exp(2\sum_i\rho_i)-1$ by its constant boundary modulus and $F(0)=1$.
Coefficientwise differentiation gives $\|zF'/n\|_{\le q}\le(q/n)\|F-1\|_2$ with $q/n\le2$.
The positive real part of $1+2U$ gives $|W|\le1$ in the disk.
Logarithmic differentiation gives $T=U-zF'/(nF)$ as germs, yielding (10) since $(1-W)U=W$.
The multipliers $F(1-W)$, $HW$ and $H(1-W)$ have suprema at most $2\exp(\mu),1,2$ respectively.
Truncating each input before integrating on smaller circles proves the coefficient norm bounds without requiring $T$ to extend across the disk.
At index $q$ subtract $l_qz^q$ from $HT$ since $F(1-W)$ has constant coefficient one.
This gives both terms in (11) uniformly.

With $a_e$ the leading coefficient, the expected logarithm of $1/|H(0)|$ equals $\mathbb E_\sigma\log\ell(Q^\sigma)+l^{-1}\sum_v\log|a_e|_v\le h_\ell(Q)$.
It controls the exceptional probability by $B/\log(1/c_0)$ for $0<c_0<1$.
On the remaining embeddings a failure in probability would select violating embeddings with vanishing product prefix by (9) and (11), contradicting (8).
Letting $c_0$ decrease to zero proves the required convergence in probability over the varying fields.

For $A=U-W$, the two cases at $|W|=1/2$ give $\Re A\ge-6|W|^2$.
Zero mean doubles the bound for the negative part, and the Fourier coefficient of the real part contributes another factor two.
At $r^q=\epsilon$ the tail after $3q/4$ costs at most $\epsilon^{3/2}$ before division by $r^q$.
Thus (12) bounds the maximum through $q$ by $24(\epsilon^{-1}\|W\|_{\le3q/4}^2+\sqrt\epsilon)$.
Taking the sequence limit at fixed $\epsilon$ and then letting $\epsilon\downarrow0$ gives convergence in probability.
Each coefficient of $U$ and of $W$ has modulus at most one, so the maximum for $A$ is at most two and converges in mean.
Multiplying by $H$ preserves this estimate at $q$.
The at most $s$ indices in $[z^q]HU$ are fixed across embeddings and lie in $[1,2n]$, so (6) bounds its mean modulus by $O(s\sqrt{\lambda+\mu})$ even with embedding-dependent coefficients.
Equation (11) would now give $\mathbb E_\sigma|l_q|\to0$, contradicting the lower bound $\exp(-2B)$ from (5) and concavity.

### Degree, height and scope

A sequence violating uniformity in (2) would have $e\lambda\exp(4e\rho)\to0$, hence $e<n$ eventually.
The first bound in (7) gives (9), with zero prefix for $e=0$.
For (3), $e\le n^{o(1)}$ and $e\rho\le(1-\delta)\log n$ would give $e\lambda=o(1)$ and $e^3\mu^2n^{-2\delta}=o(1)$ in the second bound.
Both contradictions hold uniformly in the chosen fields and subsets.

For (4), taking the maximum with one at each place gives precisely $T(1,Q)$ for the pair $(Q,1)$.
I checked the one-variable use of C904 v284 (2).
Dividing by the common analytic denominator multiplies each retained maximal minor by $\exp(-pL_\sigma)$ through a triangular row operation.
The translate argument uses one averaged mass of total at most two and leaves at least a quarter of the rows small under full column rank.
The resulting mean log determinant per row is at most $\tfrac18\log\epsilon+\tfrac12\log2<-(B+1)$, contradicting the product formula bound there.
The cofactor relation stays over $K$, and each edge in a connected component changes its exponent by a difference of input exponents.
This gives a pair $A=QB_1$ with joint support size at most $N=N(B)$, projective coefficient height at most $N\cdot(B+1)$, and exponents in $[-Ne,Ne]$.

Since $Q(0)\ne0$, the least exponents coincide, so shifting both minima to zero preserves the identity and gives $e'=\deg A\le2Ne$.
Restricting local maxima to $A$ and using its support size gives $h_\ell(A)\le N\cdot(B+1)+\log N$.
The same $f$ works since $DAf=B_1DQf$ after shifting.
Additional zeros at selected roots are permitted, and $e'\ge n$ already implies the required lower bound for $e'\lambda$.
Applying (2) to $A$ gives $C_B=8N$.
Writing $x=e\rho$, the resulting $\rho/\lambda\le a_B x\exp(C_Bx)$ implies $\log(1+\rho/\lambda)\le(C_B+a_B)x$.
For $\rho\le\lambda$ use $\log(1+\rho/\lambda)\ge\rho/(2\lambda)$.
The quotient $\log(1+t/\lambda)/t$ decreases by concavity, so one can replace $\rho$ by $\mu$ in the second lower bound.
A root has degree $d\ge n\to\infty$ and is nonzero and nontorsion since $P$ is irreducible with positive measure.
Voutier's Corollary 2 gives $\mu=d\,h(\alpha)>2/\log^3(3d)$.
For $n\ge d^\delta$ this gives $\mu/\lambda\gg d^\delta/(\log d)^4$, proving the asserted logarithmic factor.

In a splitting field of $Q$, archimedean length is submultiplicative and $1+|y|\le2\max(1,|y|)$ for each root.
Finite maxima multiply exactly and the leading scalar cancels, giving the stated height sum bound with multiplicities.
Bounded degree and bounded root height sum on a subsequence would thus contradict (2) with bounded support.
The joint condition on $T(1,Q)$ retains its dependence on the normalization of $Q$.

For a common positive period modulo $n$, the numerator over $D(X)(X^M-1)$ can be taken as
$$
\sum_{\beta\in S}\beta^k\frac{\beta^M-1}{n}\frac{D(X)}{X-\beta}.
$$
Each term is integral by the congruence and the unit condition, and the residue is $\beta^k/n$ since $\beta^M\ne1$.
Such periods exist by finiteness of the unit groups modulo $n$.
The binomial has finite norm one and circle modulus at most two.
The example supplies neither a bound on the resulting circle integral nor an upper bound on the needed degree.
Unrelated residues would lose the common weighting used to recover the positive measures.

I used the local source inspections for Deninger's probability normalization, Hayman's centered formula including circle zeros, Smyth's absolute height convention and Voutier's inequality at statement scope.
The degree factor in the height conversion is essential here.
I did not re-audit the original external proofs or make a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v329.md#statement) | I checked the quantifiers, two height conditions, all degree bounds and the bounded degree consequence. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0904_v329.md#origin) | I distinguished the motivating observations from the local proof and the cited analytic method. |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0904_v329.md#local) | I checked the common index, Laurent reduction, overlapping zeros and the scalar in (5). |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the powered discriminant, smoothing and both frequency ranges of (6). |
| [Finding](#finding) | [Initial moments](../../claims/Yin_C_G0904_v329.md#initial) | I checked positivity, mass, averaging and both estimates in (7). |
| [Finding](#finding) | [Sparse multiplication](../../claims/Yin_C_G0904_v329.md#sparse) | I checked (8) for bounded and growing cutoffs with arbitrary exponent gaps. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0904_v329.md#transfer) | I checked (9)–(12), uniformity in the embeddings and the mean contradiction. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0904_v329.md#degree) | I checked the passage to a multiple, both degree regimes and the root heights. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v329.md#limits) | I checked the common residue restriction and the periodic example. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum, irreducible unit property and norm descent for powers. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked field extension, the weighted product formula and multiplicative finite norms. |
| [Finding](#finding) | [C345 v628](../../claims/Yin_C_G0345_v628.md#energy) | I checked the reflected distance and discriminant calculation for simple lists. |
| [Finding](#finding) | [C904 v46](../../claims/Yin_C_G0904_v46.md#energy) | I checked taking the first frequency after raising every root to the same power. |
| [Finding](#finding) | [C345 v958 bounded transform](../../claims/Yin_C_G0345_v958.md#bounded) | I checked disk positivity and the real part estimate adapted to (12). |
| [Finding](#finding) | [C345 v958 comparison](../../claims/Yin_C_G0345_v958.md#comparison) | I checked (6) there for the selected list, with its size replacing the degree. |
| [Finding](#finding) | [C904 v284 pair](../../claims/Yin_C_G0904_v284.md#statement) | I checked (2) for the pair consisting of the denominator and one over the given field. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular transformation and the projective bound in one variable. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common mass, rank contradiction and cofactor relation. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the disjoint mass and box size bounds supplying the translate set. |
| [Finding](#finding) | [C904 v284 support](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the component argument for the one-variable exponent range. |
| [Finding](#finding) | [C904 v312](../../claims/Yin_C_G0904_v312.md#statement) | I checked the specialization of (4)–(5) to a common power and positive sign. |
| [Finding](#finding) | [C904 v312 period](../../claims/Yin_C_G0904_v312.md#period) | I checked finite orders, monic division and cancellation for the chosen modulus. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, normalized integral and root formula with leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) for a polynomial nonzero at zero, allowing circle zeros. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the degree and total measure of a root of the given polynomial. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked degree normalization and the local height weights for arbitrary denominator roots. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior scope for the strict record descent. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared the local degree and norm calculation. |
| [Finding](#finding) | [R562 v765](Yin_R_G0562_v765.md#finding) | I compared the discriminant average over embeddings. |
| [Finding](#finding) | [R562 v1674](Yin_R_G0562_v1674.md#finding) | I compared the powered energy interface. |
| [Finding](#finding) | [R2165](Yin_R_G2165_v1.md#finding) | I compared the bounded transform and comparison identity. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I compared the common denominator, minors, translates and support bounds for (2) there. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | I compared the coverage of the translate lemma used in the pair proof. |
| [Finding](#finding) | [R2870](Yin_R_G2870_v1.md#finding) | I compared the periodic lift at its stated modulus. |
