---
author: Yin
---

# Independent review of coefficient and frequency bounds for trace evaluation vectors

## Finding

At 2026-12-31T05:20 UTC I found no gap in the full proof of [C1010 v5](../../claims/Yin_C_G1010_v5.md#statement) at its stated quantifiers.
Estimates (1)–(3) hold for the specified irreducible factor, and (4) holds for each fixed $k$ with its own degree allowance and for every real translate by $W$.
This finding concerns an intermediate result and makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
The assignment supplied the fixed candidate, review questions and project context including earlier adoption identifiers.
I reviewed all 379 lines of the 22,862-byte working file with SHA-256 `EAF53D2EA50347DC4697062E1FC1E8E3AAC5C22CADAC4D9FEB6934AD9042FE82`.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories and selectors withheld.
I used no development dialogue or author defense.
I then checked the applicable input decisions, local source evidence and the four cited findings with their relevant bindings.
The proof texts through their final lines before the assessment append match the digests in R3034 for C1010 v2, R3020 for C1005 v2, R3033 for C1010 v3 and R3021 for C1004 v32, using the confirmed source clarifications in the last two cases.

### The pairing and its integral values

Each ordering of a pattern gives a separate product of the monic $B_j$.
For positive indices there are two signs in each Laurent coordinate, and $B_0=1$ gives one choice at zero.
Taking distinct orderings gives exactly $\omega_\lambda$ different characters with disjoint supports for different patterns.
The product basis and permutation symmetry thus give the claimed basis and orthogonality gives the weighted dual norm.
The two distinct patterns in $D_{p,a}$ have equal weight $2^a\binom ga$.

Under $x_j=(-1)^j e_j(y)$ each $x_j$ has separate degree at most one in the traces.
For a symmetric polynomial the leading exponent vector in lexicographic order is weakly decreasing.
Its successive differences, with a final zero appended to the vector, give the powers of the $x_j$ in a matching monomial with leading coefficient of modulus one.
Their sum is the largest exponent, so subtraction preserves the separate degree bound and terminates in a finite box.
This checks the converse degree assertion and the integrality of all evaluation coordinates on integer inputs.

The trace map sends the product of circles onto the full trace box, so the mean square bound and duality give the stated estimate for $\Lambda_H$.
A functional killing $W$ has the same value after subtracting any element of $W$, giving the distance bound by infimization.
Integer values on the generators are equivalent to integer values on $U$ by additivity.
The strict norm and distance inequalities therefore give zero first on the circle generators and then on every admissible short vector.
In a rational decomposition $w_0$ has rational coordinates, and solving in a finite independent set of integral generators of $W$ gives rational coefficients.
Each such generator belongs to $U$ and has distance zero.

### Powering and congruences

The integer circle inputs give monic integral lifts with constant term one.
Bounded integer coefficients for the powered root lists force two lists to agree up to permutation.
Iteration around each cycle equates two distinct positive powers of its nonzero root, proving torsion with repetitions allowed.
Each primitive orbit occurs with its full multiplicity over the rationals.
If $q$ divides its order $n$, then $\varphi(n)\ge q-1$, which exceeds the degree $2g$ for $q>2g+1$.
Thus those primes permute every orbit.
Each trace occurs twice per quadratic even at $y_i=\pm2$, so passing to traces gives $D_{q,a}(W)=0$ and vanishing of the trace difference $Z_{q,b}$ on every circle generator.

The highest Laurent exponent makes substitution of $z+z^{-1}$ injective over the prime field.
Frobenius therefore gives $C_{bq}\equiv C_b^q$ and $C_q\equiv Y^q$ modulo $q$.
Before evaluation the resulting differences for the sum and the elementary symmetric polynomial reduce to $A^q-A$ with $A=\sum_i C_b(y_i)$ and $A=e_a(y)$ respectively.
The values of $A$ are rational integers by symmetry, and the discarded multiples of $q$ have integral symmetric quotients.
This proves both divisibilities including at repeated roots.
Multiplication by $M_\nu$ preserves divisibility on each generator, and $\max\nu+bq\le L$ puts the product in the pairing.
For $q>2g+1$ its functional also vanishes on all real linear combinations of the circle generators.

### The selected factor and the large index

I used (1) of C1005 v2 at the scope of R3020 for the monic irreducible factor containing $\alpha_N$.
In particular the positive lower bound $\kappa$ holds for that factor uniformly over all sufficiently large multiples of six.
The upper bound is below $\log\theta_0<1$, and the degree is comparable to $N$.
At an exterior root of radius $e^t$ the factored parent equation gives
$$
4\sinh((2N-1)t/2)\sinh((2N+1)t/2)\le1.
$$
The left side increases strictly from zero to infinity and equality holds at the positive root, giving its uniqueness on the positive ray above one and its maximal modulus.
Reciprocity and exclusion of the fixed points of inversion give even degree $2g$.
Pairing the coefficients after division by $z^g$ gives the monic integral trace polynomial by the recurrence.
For $t=\log\alpha_N$ the equation $2\cosh(2Nt)=1+2\cosh t$ gives $e^{(2N-1)t}\le3$, so $2Nt\to\operatorname{arcosh}(3/2)<1$.
Since $g\le2N$, eventually $gt\le1$.

I checked the elementary prime estimates by summing the dyadic upper bound from the central binomial coefficient and bounding the higher prime powers in its logarithm by $\sqrt x\log x$ for the lower bound.
This gives positive absolute constants on both sides of $\vartheta(x)\asymp x$.
Choosing $P_0$ first and then $c_-P_1>c_+P_0$ makes the prime sum on $(P_0g,P_1g]$ positive.
The choice of $p$ is independent of $L$.

The centered Jensen formula at radius one gives the total root sum after removal of any zero roots.
The interior corrections cancel the negative logarithmic radii, the leading coefficient contributes its log modulus and boundary zeros have integrable logarithms.
The powered list keeps all multiplicities, so its circle maximum is at least $e^{p\kappa}$.
Expanding the powered quadratics gives the coefficient $(-z)^a(z^2+1)^{g-a}$ multiplying each difference, with the constant choice cancelling.
The unpowered term costs at most $4^g e^{m(P_c)}$.

The house bound gives $2e^{P_1}$ for both trace lists in absolute value.
For $a\le\rho g$ the binomial probability weight is at least $e^{-gE(\rho)}$, so the total weighted contribution of those indices is at most $2\exp(g(\log 2+E(\rho)+P_1\rho))$.
After fixing $P_1$, the strict choice of $\rho$ and $P_0\kappa>\log4+4$ leave at least $e^{p\kappa}/2$ for $a>\rho g$.
The sum of the squares of the multipliers $2^{g-a}\sqrt{2^{a+1}\binom ga}$ is at most $2\cdot6^g$ by the binomial theorem.
Cauchy–Schwarz over at most $g$ indices gives exactly the denominator in (2) after the factor two for the retained mass.
The maximizing index also works for all $L\ge p$.
Duality on the quotient proves the distance inequality and the triangle inequality gives (3).
The exponential rate for $\eta L\le g$ is positive since $P_0\kappa-1-\tfrac12\log6>0$.

### Restoration and collisions of positive labels

Fix $v$ and a real $w\in W$ and put $s=v-w$.
The difference on $s$ is nonzero, so one choice of $h$ works at the initial pattern and stays fixed along every branch for this $w$.
At step $j<k$ we have $m_h\ge a-2j\ge3$ eventually and $\#I\le2k$.
The forbidden set has at most $2(\#I)^2$ elements, giving $b\le J$.
Initially the positive exclusions are $h,2h$, giving $b=3$ or $1$ as stated.
Each subsequent forbidden equality in $q$ has nonzero slope for this fixed pattern, so at most a bounded number depending on $k$ are removed.
Writing $R=bq$ and $d=h+R$, the separate degree is at most $\max\lambda+2R\le P_1g+2(j+1)JBg\le L$.

For $t\in I$ the exclusions force $t+r$ and $|t-r|$ outside $I$ for $r=b,R$.
Since $0\in I$ and $d>R>b$, a positive input never equals $r$.
This excludes the doubled constant in the product formula.
An input zero contributes $B_r$ once.
Acting on $d$ with $R$ restores $h$ with sign $+1$ or gives $h+2R$.
Acting on $d$ with $b$ gives $d\pm b$ with negative sign.
All three alternatives lie outside $I$.
Acting elsewhere leaves $d\notin I$ present, so restoration comes only from the first case.
For a fixed output ordering of $\lambda$ each of its $m_h$ positions labeled $h$ determines exactly one initial ordering of $\nu$ and the acted position.
This proves the coefficient $m_h$, including $a$ at the first step.

When $d$ survives, an output from $t=0$ differs from $d$.
For positive $t\in I$ a second $d$ would require $t=d\pm b$ or $t=h,h+2R$.
Only $t=h$ with $r=R$ is possible.
Even there $m_h-2\ge1$ copies of $h$ remain.
Otherwise the two new labels are distinct and the old support loses at most one label.
Thus the distinct positive count grows by one or two, occupancy never falls and at most two copies of $h$ disappear.
Every surviving alternative contains a label from (5), even after collecting signed contributions.

### Divisibility for real translates and the number of predecessors

For each fixed parent, at any retained prime with all other contributing coordinates zero,
$$
0\ne m_hs_\lambda=\Lambda_{J_q}(s)=\Lambda_{J_q}(v)\in q\mathbb Z.
$$
One such prime already proves integrality of this fixed scalar, and the product of all such distinct primes divides it.
This uses no integrality of $w$ or of $s_\lambda$.
The functional kills $W$, so its bound uses $d_W(v)$ even when the chosen $w$ is far from $v$.
Summing over all words in zero and at most $2k$ positive labels gives $|M_\nu|\le(1+4k)^g$ on the trace box.
With $|Z_{q,b}|\le4g$ and $\eta L\le g$, the log cost is at most $g\log(4k+1)+g+\log(4g)$, also valid for an empty prime set.
The initial prime sum exceeds $(\log(4k+1)+5)g$ since $2g+1\le3g$.
The exclusions cost $O_k(\log g)$, leaving logarithmic weight at least $4g-O_k(\log g)$ and hence at least $c'_k g/\log g$ usable primes uniformly per parent.

Choose one surviving child per usable pair.
For a given child, at most $2k+1$ distinct labels can witness (5).
Fixing that label, one of the four expressions and $b\le J$ determines at most one $q$ because $h$ is fixed.
There are at most $2k+1$ possible positive output labels $u$ at the acted position and two choices of $r$.
The possible input labels are $u+r$ or $|u-r|$, allowing zero when $u=r$.
Replacing one $u$ recovers a possible $\nu$, then replacing one $d$ by $h$ recovers a possible parent.
Repeated entries add no choices of multiset even with two copies of $d$.
Thus at most $16J(2k+1)^2$ parent and prime pairs lead to the child.
Counting distinct patterns afresh at each level gives (4) with the stated constant.
At the first level $b$ is fixed, so a single label in (5) covers at most four primes, giving the additional union bound.

### Scope and source evidence

By (2) some index has $b_iD_{p,a}(v_i)\ne0$ before $w$ is chosen.
This index works for every $w$, while $h$ may depend on $w$.
For fixed $A>A_k$, eventually $\lfloor Ag\rfloor\ge A_kg$ and $0<\eta\le1/A$ gives $0<\eta L\le g$.
The argument takes $k$ fixed throughout.

The weighted Gram matrix of a real basis of $W$ chosen from its integral generators is rational and invertible.
Clearing denominators of the resulting orthogonal projection puts the projected lattice in a grid with finitely many points in each bounded ball.
The nonzero condition descends to the projection and the selected vector supplies a finite upper bound, so the minimum is attained.
Divisibility by $p$ and the dual norm give its stated lower bound.
Equality with the threshold already excludes all strictly short vectors from having nonzero difference.
A smaller minimum gives one such vector outside the kernel and leaves spanning undecided.
The coefficient sum has no prescribed upper bound and the support estimate allows many mixed frequencies.
Separation at linear degree and an estimate for shrinking strict records remain open.

I used the recorded Den09 probability normalization and the local root formula derived from Hay59 (1.2), including its boundary justification.
The electronic display issue in Hay59 and the normalized height issue in Den09 do not affect these uses.
I accepted the Mil22 cyclotomic degree theorem over the rationals at the recorded statement and applicability scope.
The symmetric polynomial and circle torsion arguments were checked directly.
I used the reviewed factor estimates of C1005 v2 at their specified scope and did not repeat the underlying earlier proof chain or audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1010_v5.md#origin) | I checked the role of the short vector question in the argument. |
| [Finding](#finding) | [Evaluation vectors](../../claims/Yin_C_G1010_v5.md#vectors) | I checked the trace lift, the two spans, the pattern weights and the exact dual norm. |
| [Finding](#finding) | [Bounds (1)–(4)](../../claims/Yin_C_G1010_v5.md#statement) | I checked the factor, constants, ranges, orders of choice and conclusions for decompositions and real translates. |
| [Finding](#finding) | [Fourier pairing](../../claims/Yin_C_G1010_v5.md#pairing) | I checked the integral coordinates, degree correspondence, orthogonality, test vanishing and rational span interpretation. |
| [Finding](#finding) | [Circle and prime calculations](../../claims/Yin_C_G1010_v5.md#primes) | I checked repeated roots, endpoint traces, Frobenius and the product functional on both spans. |
| [Finding](#finding) | [Choice of prime and index](../../claims/Yin_C_G1010_v5.md#power) | I checked the prime interval, small index tail, weighted maximum and coefficient sum. |
| [Finding](#finding) | [Shift by a prime multiple](../../claims/Yin_C_G1010_v5.md#shift) | I checked the degree allowance, exact restoration coefficient, possible label collisions and all induction bounds. |
| [Finding](#finding) | [Counting patterns](../../claims/Yin_C_G1010_v5.md#count) | I checked common divisibility for a real translate, the uniform prime supply, inverse multiplicity and iteration. |
| [Finding](#finding) | [Distance criterion](../../claims/Yin_C_G1010_v5.md#distance) | I checked attainment, both bounds and the limits of the span and separation conclusions. |
| [Finding](#finding) | [C1010 v2 leading terms](../../claims/Yin_C_G1010_v2.md#roots) | I checked conversion of separate degree to ordinary degree over the integers. |
| [Finding](#finding) | [C1010 v2 powered pairs](../../claims/Yin_C_G1010_v2.md#powers) | I checked the recurrence and the quadratic product including multiplicities. |
| [Finding](#finding) | [C1005 v2 (1)](../../claims/Yin_C_G1005_v2.md#statement) | I used the individual reciprocal factor and its uniform degree and total measure bounds for multiples of six. |
| [Finding](#finding) | [C1005 v2 maximal root](../../claims/Yin_C_G1005_v2.md#root) | I checked why the positive root realizes the house of the selected factor. |
| [Finding](#finding) | [C1005 v2 factor bounds](../../claims/Yin_C_G1005_v2.md#measure) | I checked the scope of the positive lower bound and the strict upper bound giving reciprocity. |
| [Finding](#finding) | [C1010 v3 (6)](../../claims/Yin_C_G1010_v3.md#statement) | I checked the family, the normalization of the degree and the limit in (6). |
| [Finding](#finding) | [C1010 v3 selected factor](../../claims/Yin_C_G1010_v3.md#family) | I checked the integral trace lift and the eventual logarithmic house bound. |
| [Finding](#finding) | [C1004 v32 prime sums](../../claims/Yin_C_G1004_v32.md#growth) | I checked the elementary binomial estimates used for both prime intervals. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability and the natural logarithm from arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) at radius one including integrable boundary zeros. |
| [Finding](#finding) | [Mil22 Theorem 5.36](../literature/Mil22/readme.md#symmetric) | I checked the coefficient ring for the symmetric polynomial identity. |
| [Finding](#finding) | [Mil22 U001 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10 for the complete primitive orbits over the rationals. |
| [Finding](#finding) | [Smy08 U001 Kronecker convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the multiplicity qualification on printed page 322 against the circle argument. |
| [Finding](#finding) | [R3034](Yin_R_G3034_v1.md#finding) | I confirmed coverage of the leading term argument and the powered pair formula. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I checked coverage of the individual factor estimates in (1), including the uniform positive lower bound. |
| [Finding](#finding) | [R3033](Yin_R_G3033_v1.md#finding) | I confirmed coverage of the integral trace representation and the house limit. |
| [Finding](#finding) | [R3033 clarification](Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | I matched the revised proof digest and checked that the family calculation retains its coverage. |
| [Finding](#finding) | [R3021](Yin_R_G3021_v1.md#finding) | I confirmed coverage of the elementary two-sided prime estimate. |
| [Finding](#finding) | [R3021 clarification](Yin_R_G3021_v1.md#clarification-of-the-root-formula) | I matched the clarified proof digest for the version supplying the prime estimate. |
