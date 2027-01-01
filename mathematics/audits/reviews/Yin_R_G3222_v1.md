---
author: Yin
---

# Independent review of the minimum ideal norm at an integral critical point

## Finding

At 2027-01-01T08:09 UTC I found no mathematical gap in the full statement and argument of [C1022 v10](../../claims/Yin_C_G1022_v10.md#statement).
The ideal criterion holds over each prescribed field, and a finite extension attains the stated minimum with the same cubic degree bounds and nonsingular Hessian.
Equations (1) through (4) and (8) hold without the spectral height hypothesis.
Equation (7) and the resulting positive lower limit for traces remain conditional on the first inequality of Ope26w, Theorem 1.1.
This finding concerns an intermediate Claim and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a separately assigned Codex reviewer in a fresh isolated context with no role in developing the proof.
I received the fixed candidate, the objective, the requested checks and the limits on inputs.
The SHA-256 of the entire working candidate was `5BC363CC6636FB470471A3D34E02C4A898E3C3080C20444BC849AF405759DD4C`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the relevant decisions, source evidence and earlier findings on those inputs.
I received no development dialogue or author defense.

### Local differentials and the first-order ring

The completion and power basis arguments in C1022 v8 use only the number field and its completions at this step.
Reduction modulo $p^k$ splits by the Chinese remainder theorem, and the exponents $ke_w$ are cofinal at every prime above $p$.
The integral basis therefore identifies $O\otimes\mathbb Z_p$ with the product of the completed integer rings.
In $M=L_w$ the simple residue generator lifts to generate the unramified field $M_0$ of degree $f_w$.
Successive reduction gives an integral basis of $R=\mathcal O_{M_0}$ with nonsingular residue trace pairing.
The powers of a uniformizer $\pi$ up to degree $e_w-1$ have distinct valuations modulo the value group of $M_0$, so they form an integral basis over $R$.
For the Eisenstein polynomial $g$ of $\pi$, interpolation gives trace zero for $\pi^i/g'(\pi)$ when $0\le i<e_w-1$ and trace one for $i=e_w-1$ over $M_0$.
Reduction of higher powers gives integral traces, so reversing the scaled basis gives a triangular pairing with diagonal one.
Testing also against all $R$-multiples and using self-duality of $R$ yields the absolute different $(g'(\pi))$.

I checked the local proof in JT26b U001, including the comparison that identifies the two sides of (1).
The derivative of the defining relation for the unramified generator is a unit, so $dR=0$.
The relation $g'(\pi)d\pi=0$ is exhaustive because $q(\pi)\mapsto q'(\pi)\bmod g'(\pi)$ is a well-defined derivation sending $\pi$ to the class of one.
Consequently $a_w=(\delta_w-\operatorname{ord}_w q'(\pi))_+$ for any integral representative $t_w=q(\pi)$ over $R$.
This includes $q'(\pi)=0$ and the unramified case, both giving exponent zero.

At slot zero take $A=W(\mathcal O_{\mathbb C_p^\flat})$, $\xi=p-\langle p\rangle$ and $H=A[1/p]/(\xi^2)$.
The evaluation $\theta$ maps $A$ onto $\mathcal O_{\mathbb C_p}$ with kernel $\xi A$ and induces a map from $H$ onto $\mathbb C_p$ with square-zero kernel.
Regularity of $\xi$ before passage to $H$ makes division on this latter kernel unique modulo $\xi$.
For an element of $\overline{\mathbb Q}_p$, subtracting the value of its minimal polynomial at an arbitrary lift divided by the derivative there gives the unique root lifting that element in $H$.
The derivative has nonzero image in $\mathbb C_p$, so this gives the compatible algebraic splitting on finite extensions.
For integral $t$ the algebraic lift $\widetilde t$ and a Teichmüller representative $\langle t\rangle$ give $\partial t=\theta((\widetilde t-\langle t\rangle)/\xi)$.
Changing an integral representative by $\xi r$ with $r\in A$ changes the evaluated first coefficient by $-\theta(r)$, preserving the negative part of its valuation.

Let $Q$ be the residue cardinality and lift a multiplicative residue generator to $\zeta\in\mu_{Q-1}$.
Its powers span $R$ over $\mathbb Z_p$ by successive approximation.
Raising to $p$ permutes this group, giving compatible roots whose Teichmüller lift $s$ satisfies $s^{Q-1}=1$ and $\theta(s)=\zeta$.
In the monic integral factorization $X^{Q-1}-1=P(X)D(X)$ with $P$ minimal for $\zeta$, the identity $P'(\zeta)D(\zeta)=(Q-1)\zeta^{Q-2}$ makes $D(\zeta)$ a unit.
The evaluation test gives $D(s)\in A^\times$, hence $P(s)=0$.
This embeds $R=\mathbb Z_p[\zeta]$ in $A$ compatibly with the splitting in $H$, including $Q=2$.

With these coefficients $g(\langle\pi\rangle)=\xi U$ in $A$ since its evaluation vanishes.
In the tilt valuation ring $A/pA$ the numerator reduces to $\overline{\langle\pi\rangle}^{\,e_w}$ and $\xi$ reduces to $-\overline{\langle p\rangle}$.
Both are nonzero of valuation $\log p$ since $\nu(\pi)=(\log p)/e_w$.
Thus $\bar U$ has valuation zero, so $U$ is a unit by $p$-adic completeness and $\theta(U)$ is a unit.
Expanding $g(\widetilde\pi)=0$ gives $g'(\pi)\partial\pi=-\theta(U)$.
The integral representative $q(\langle\pi\rangle)$ now gives $\partial t_w\equiv q'(\pi)\partial\pi\bmod\mathcal O_{\mathbb C_p}$.
It follows that $(-\nu(\partial t_w))_+=a_w(\log p)/e_w$, including wild ramification.

Above a fixed place the chart is unchanged and the same embedding into $\mathbb C_p$ can be extended.
The comparison therefore makes $a_w$ scale by the relative ramification index.
This argument bypasses the transitivity reference in JT26b Lemma 3.2.
Only primes dividing the field discriminant can contribute to $\mathfrak a_L(y)$ by (8) of v8.
The local exponent of $\mathfrak b_L(y)$ is $(-\operatorname{ord}_w y)_+$ and that of $\mathcal F=O+yO$ is its negative.
Factorization gives $\mathcal F=\mathfrak b_L(y)^{-1}$ and extension of both integral ideals from $K$.
An ideal exponent $a_w$ contributes $f_w a_w\log p$ to the logarithmic index.
Dividing by $n$ gives exactly the local weight $[L_w:\mathbb Q_p]/n$ times the charge above.
The sum of local degrees above each place preserves the weighted sum in extensions, so a Galois overfield gives $J_0(y)$ for $y\ne0$.
For $y=0$ both ideals are $O$ and $J(0)=0$.

### The denominator criterion and the Hessian

Write $u=yb=A(c)$.
For integral $y$ at $w$, differentiating the values using (2) gives $b\,dy=du-y\,db=0$.
When $\operatorname{ord}_w y<0$, the integral identity $b=t_wu$ and the interchanged gradients give $u\,dt_w=db-t_w\,du=0$.
Thus $\operatorname{ord}_w b$ is at least $a_w$ in the first case and at least $a_w-\operatorname{ord}_w y$ in the second.
These conditions are necessary for arbitrary degrees and variable counts, and they imply the respective differential vanishings for any proposed $b$ satisfying (3).

For sufficiency, the relation for one expresses every constant as a linear form, and the multiplication table reduces each higher monomial by degree.
Independence of the integral basis then identifies the entire kernel of evaluation.
For a polynomial vanishing there the gradient is a sum of the $v_j$ with coefficients in $O$ by the product rule.
Conversely a choice of images for the basis vectors killing these columns gives a derivation on the quotient.
This proves the presentation of $\Omega^1_{O/\mathbb Z}$ and the same argument works over $\mathbb Z_p$.
Differentiating $E^2=E$ gives $(1-2E)dE=0$, so $(1-2E)^2=1$ forces $dE=0$ and the presentation splits into local differential modules even at $p=2$.

Separability kills each basis differential over $L$, so the columns span $L^n$.
The coefficient ideal $\mathcal F$ is a full lattice and the quotient in (5) is finite since the image has full rational rank.
Clearing a common denominator embeds this lattice via a full rank integer matrix that remains injective over $\mathbb Z_p$.
Right exactness of tensor product therefore gives the stated cokernel on each local coefficient ideal.
On an integral chart the class is $du-y\,db=b\,dy$.
On a nonintegral chart multiplication by $1/y$ identifies $y\mathcal O_{L_w}$ with $\mathcal O_{L_w}$ and carries the class to $t_w\,du-db=-u\,dt_w$.
Both vanish by (3), and each primary component survives tensoring with its own $\mathbb Z_p$.
Hence the original class is zero and each coefficient can be written $r_j-y s_j$ as in (6).

At $\omega$ the corrections in $A_0,B_0$ preserve both values and subtract exactly the gradient difference in (6).
When $y$ is globally integral, $\mathcal F=O$ permits $s_j=0$ and $B_0=\ell_b$ is linear since $b\ne0$.
For $b=1$ in this case the class of $\nabla\ell_1$ is zero, so the construction can begin with the constant denominator and zero gradient.
Each correction is a linear form times a relation of degree at most two.
The added $Z_iR_{j_i}$ have the same degree bound and zero first jet at $(\omega,0)$.
For a vector $(x,z)$ in the Hessian kernel the lower block gives $V^{\mathsf T}x=0$ and then the upper block gives $Vz=0$.
The chosen columns make both vectors zero.
The vanishing first jet of $A-yB$ leaves exactly the factor $1/b$ in the quotient Hessian.
This works for $n=1$ and for the value zero as well.

### The minimum and the polynomial case

The two values generate $b\mathcal F\subseteq\mathfrak a_L(y)$, so their index is at least $N_L(\mathfrak a_L(y))$.
Equality of indices forces equality of ideals, equivalent to $(b)=\mathfrak b_L(y)\mathfrak a_L(y)$ by invertibility.
This also explains why attainment over a prescribed field requires principality.

For the product ideal $I$ over $K$, write $M=N_K(I)$ and $d=[K:\mathbb Q]$.
The box has $(\lfloor M^{k/d}\rfloor+1)^d>M^k$ points even for $M=1$.
Two distinct points in one class modulo $I^k$ give a nonzero $a_k$ with $|N_{K/\mathbb Q}a_k|\le M^k\prod_\sigma\sum_i|\sigma\eta_i|$ by multiplication over all embeddings.
The multiplication determinant gives this absolute norm as the principal index.
The ideals $(a_k)I^{-k}$ are integral with bounded index, and each subgroup of index $m$ contains $m\mathcal O_K$.
There are therefore only finitely many possibilities.
Repeating an ideal gives $I^h=(a_{k+h}/a_k)$ with $h>0$.
Adjoining an $h$-th root $b$ gives a finite extension and equality of the $h$-th powers of $(b)$ and $IO$.
Unique factorization cancels $h$ in each prime exponent, giving $(b)=IO$ and $b\in O$.
Extension of both factors and the construction over this new field give (4) with $2[L:\mathbb Q]$ variables.

For integral $y$ the value ideal is $(b)$.
A polynomial presentation with $B=1$ forces $J(y)=0$ over any extension.
Conversely $J(y)=0$ makes $\mathfrak a_K(y)$ have index one, so the constant-denominator construction works over $K$ itself.

### Heights and traces

For nonrational $x$, the first inequality of Theorem 1.1 in the 14 December 2026 edition of Ope26w uses $c_v=|\nu_v(x)|$ and $d_v=\min(c_v,\nu_v(\partial t_v))$.
For $d_v<0$ the term $b_2(c_v,d_v)$ equals $-j_v(x)$.
For $0\le d_v\le c_v$ the penalty is at most $(\sqrt2-1)^2d_v$ and $j_v(x)=0$.
Thus the assumed strict upper bound on the weighted sum gives $-J_0(x)<2h_2(x)-0.8588$.
The Euclidean norm at infinity costs at most $\tfrac12\log 2$ in height and the finite terms agree, yielding (7) by (1).

For a quotient $G$ at an integral $t$ with unit denominator, the denominator at $\langle t\rangle$ is invertible in $A$.
Expansion in $\widetilde t-\langle t\rangle$ gives $\partial G(t)\equiv G'(t)\partial t\bmod\mathcal O_{\mathbb C_p}$.
For nonzero nontorsion $z$, both $z^2-1$ and $y=z+z^{-1}$ are nonzero.
At a unit place the derivative $1-z^{-2}$ has valuation $\nu_v(z^2-1)$, giving $j_v(y)=(j_v(z)-\nu_v(z^2-1))_+$.
At either kind of nonunit place the small coordinate $t$ gives $1/y=t/(1+t^2)$ with derivative $(1-t^2)/(1+t^2)^2$ a unit.
Thus the two charges agree there.
This argument permits positive charge at the trace.

The weighted loss lies between zero and $L_1(z^2)$ since $\log^+|z^2|_v-\log|z^2-1|_v$ vanishes off the unit places.
In C345 v730 the Vandermonde determinant on consecutive powers bounds $|A_N|$ on the unit circle by $N^{N/2}$ from the row norms.
The maximum principle for the polynomial and its reversal gives $|A_N(x)|\le N^{N/2}\max(1,|x|)^{N(N^2-1)/6}$ from the degree $\sum_{j=1}^{N-1}j(N-j)$.
At $z^2$ the polynomial is nonzero and the product formula counts all finite deficits with nonnegative terms.
Dividing by $N(N-1)/2$, the multiplicity of the first cyclotomic factor, gives $\log N/(N-1)+(N+1)h(z^2)/3$.
Since $h(z^2)=2h(z)$, this proves (8) for every $N\ge2$ in a common field regardless of the degree of $z^2$.

First taking the upper limit at fixed $N$ and then letting $N$ increase gives $J(z)-J(y)\to0$ as $h(z)\to0$.
Nonzero nontorsion rationals have height at least $\log 2$, so (7) applies eventually to $z$ under its hypothesis.
The lower limit for the trace minimum is consequently at least $0.8588-\log2$.
For strict positive records by degree below $\log2$, nonunit content is impossible and any proper positive-measure factor would contradict strictness by additivity.
Their roots are therefore nonzero and nontorsion, and the primitive minimal polynomial satisfies $m(P_z)=[\mathbb Q(z):\mathbb Q]h(z)$ including $\log a$ for leading coefficient $a>0$.
Shrinking records would supply the required small heights.

### Sources and limits

I used the cited local source inspections for the stated editions and conventions and checked the JT26b U001 argument directly against the first-order definitions.
The mathematical texts of C1022 v8 and v9 through their final newline before assessment history match the respective candidate digests in both selected reviews of each version.
The earlier v9 findings cover the spectral conventions and the conditional implication.
The identification with the Kähler differential in v10 requires the additional JT26b argument checked above.
I found adequate evidence for the inputs used here.
I did not reopen local original publications, reconstruct the foundations of the Witt ring or verify the global spectral inequality.
No numerical optimization or global height assertion of JT26b enters the proof.

One attribution remains to be supplied for the classical fact that a single ideal becomes principal in some finite extension.
The cited Sut21d passage supplies unique factorization, and the candidate proves the required principalization directly.
This source follow-up leaves the mathematical finding unchanged.
The construction gives no uniform upper estimate on the minimum for shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v10 context](../../claims/Yin_C_G1022_v10.md#origin) | I checked how the comparison with v9 uses the new differential input. |
| [Finding](#finding) | [C1022 v10 statement](../../claims/Yin_C_G1022_v10.md#statement) | I checked the quantifiers on fields and denominators, both minima and the polynomial equivalence. |
| [Finding](#finding) | [Local ideals](../../claims/Yin_C_G1022_v10.md#local) | I checked the annihilator, extension of both ideals and the normalized sum in (1). |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G1022_v10.md#necessary) | I checked differentiation of both value identities and the two valuation thresholds in (3). |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G1022_v10.md#relations) | I checked the presentation, completion, fractional coefficients and recovery of (6) from all local factors. |
| [Finding](#finding) | [Critical point](../../claims/Yin_C_G1022_v10.md#point) | I checked the gradients, both denominator choices, degrees, variable count and Hessian of the quotient. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G1022_v10.md#minimum) | I checked the index inequality, equality criterion, principalization in an extension and polynomial case over the original field. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G1022_v10.md#bounds) | I checked the hypothesis of (7), the unconditional estimate (8) and the limiting assertion for strict records. |
| [Finding](#finding) | [JT26b U001 local formula](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the differential presentation and valuation of its annihilator for the conventions of arXiv:2612.33963v1, page 7. |
| [Finding](#finding) | [JT26b U001 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the proof for Lemma 4.2 on page 9, including the unramified lift, unit calculation and extension invariance. |
| [Finding](#finding) | [JT26b U001 global sum](../literature/JT26b/Yin_U001.md#global) | I checked the charts and local degree weights in Section 3.2 on page 8. |
| [Finding](#finding) | [C1022 v8 local calculation](../../claims/Yin_C_G1022_v8.md#local) | I checked the general completion, integral power basis, different and discriminant identities in (7) and (8). |
| [Finding](#finding) | [Sut21d Corollary 3.13](../literature/Sut21d/readme.md#edition) | I checked the use of unique fractional ideal factorization in rings of integers for local exponents, inversion and cancellation. |
| [Finding](#finding) | [C1022 v9 hypothesis](../../claims/Yin_C_G1022_v9.md#statement) | I identified the first strict spectral inequality and its domain. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked the derivative, its integral ambiguity, normalized sum and conditional inequality (3). |
| [Finding](#finding) | [C1022 v9 chain rule](../../claims/Yin_C_G1022_v9.md#chain) | I checked the first-order expansion of a quotient with unit denominator in (4). |
| [Finding](#finding) | [C1022 v9 trace calculation](../../claims/Yin_C_G1022_v9.md#lift) | I checked the charts and the loss estimate from (5) and (6) allowing nonzero trace charge in v10. |
| [Finding](#finding) | [C1022 v9 strict records](../../claims/Yin_C_G1022_v9.md#scope) | I checked the strict record interpretation used for the last application. |
| [Finding](#finding) | [C345 v730 estimate](../../claims/Yin_C_G0345_v730.md#statement) | I checked the hypotheses and the first cyclotomic term in (1) at a nontorsion square. |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the determinant bound, degree, product formula and multiplicity of the first factor. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked local degrees, residue sizes and the absolute Weil height in the conventions of version 5, Section 2. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, leading coefficient, rational height and multiplicativity for the strict record argument. |
| [Finding](#finding) | [Ope26w U001 definitions](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the Witt ring, slot zero, local weights and Euclidean height conventions. |
| [Finding](#finding) | [Ope26w U001 first-order ring](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked evaluation, the unit test, the square-zero splitting and division by the kernel generator on pages 8 and 10. |
| [Finding](#finding) | [Ope26w U001 opening inequality](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the arguments and constant of the first inequality of Theorem 1.1 at parameter two. |
| [Finding](#finding) | [Ope26w U001 scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the boundary of the recorded conditional deduction. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for the degree sum over all primes in a finite separable extension. |
| [Finding](#finding) | [ND26 U002 lifting](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the use of complete valuation rings and simple residue roots in the local basis argument. |
| [Finding](#finding) | [C901 v618 local basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the interpolation proof of the different and the congruence of derivatives of representatives modulo the different. |
| [Finding](#finding) | [ND26 U002 trace convention](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace dual definition used in C901 v618. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace determinant and discriminant norm with residue degree weights in v8. |
| [Finding](#finding) | [Sut19 Proposition 12.23](../literature/Sut19/readme.md#power-basis) | I checked the attribution of the monogenic different formula under integral generation by the uniformizer. |
| [Finding](#finding) | [C1022 v8 decision](../../claims/Yin_C_G1022_v8.md#decision-critical-fibers-and-local-differents) | I checked the selection of the local basis argument and its reviews. |
| [Finding](#finding) | [C1022 v9 decision](../../claims/Yin_C_G1022_v9.md#decision-conditional-critical-heights) | I checked that the selected implication retains the spectral hypothesis. |
| [Finding](#finding) | [C345 v730 decision](../../claims/Yin_C_G0345_v730.md#decision-simultaneous-cyclotomic-norms-reviewed) | I checked the selected support for the finite-place estimate. |
| [Finding](#finding) | [C901 v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the resolution of the attribution question about the different. |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I compared the completion and trace calculations for v8. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I compared the local basis and discriminant calculation for v8. |
| [Finding](#finding) | [R3215](Yin_R_G3215_v1.md#finding) | I compared the first-order conventions, conditional estimate and strict record interpretation for v9. |
| [Finding](#finding) | [R3216](Yin_R_G3216_v1.md#finding) | I compared the algebraic lift, trace charts and spectral hypothesis for v9. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I compared the normalized consecutive powers estimate in C345 v730. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I compared the local trace proof and its attribution question in C901 v618. |
