---
author: Yin
---

# Polynomial tests on the exterior inverse of B

## Finding

At 2027-01-01T06:15 UTC I independently reviewed the full statement and argument of [C1022 v6](../../claims/Yin_C_G1022_v6.md#statement) for Sheng Yin in a fresh, isolated Codex context.
The working file had SHA-256 `1F7B1616EA5C51877FD4308278753AB67920E2875554ED50A5B549FE3631F120`.
I had no role in developing the proof and verified the digest before reading the candidate.
I formed my initial finding from the proof and the mathematical content of the cited inputs before consulting the selected input decisions and source inspection records.
I used no earlier project review verdict to establish a step.

I found no mathematical gap in (1)–(9) or in the conclusion for finite linear combinations.
The common power follows for every stated $d\ge b$ under the strict bound on $\tau$.
The resulting area inequalities allow the limit $\tau=0$ and leave the existence of arbitrarily small positive measures in this family unresolved.
This finding covers an intermediate Claim only.

### Critical values and inverse branches

Scaling each monic rational factor $G,S$ to a primitive integral polynomial with positive leading coefficient uses a positive integer multiplier, namely that leading coefficient.
The primitive product lemma over $\mathbb Z$ forces the product of those integers to be one since $B$ is monic.
Thus $G,S$ are integral, $B'/b=GU$ is integral by hypothesis and $\deg U=\deg S-1$ with leading coefficient one.
For $A=B^2+1$ we have $\deg A=2b$, $A(r)=1$ at every root of $B$ and $\operatorname{Res}(B,A)=1$.
The critical numerator after division by $G$ is $b(B^2-1)U$.
Its content is $b$ and its primitive factor has absolute resultant one with $B$.
In the determinant calculation of C1022 v3, the primitive factor stays monic modulo every prime and cannot share a root with $A-YB$ over the rational function field since $A=B^2+1$ and $Y$ is transcendental.
The determinant is therefore primitive and the leading coefficient formula with degree difference and content both equal to $b$ gives leading coefficient one for the full lift.
At a root of $B$ the pole order is its multiplicity, and the pole order at infinity is $b$.

The factors $B-1$ and $B+1$ each contribute $b$ critical values counted with multiplicity, lifting to double roots at $1$ and $-1$ respectively.
A zero $\xi$ of $U$ contributes the pair $B(\xi),B(\xi)^{-1}$ with its own multiplicity even at a shared zero of $B^2-1$.
The monic resultant for $Q$ is integral by the multiplication determinant modulo $U$, and its constant term has absolute value one by the unit resultant hypothesis.
Thus the signed logarithms of the moduli of its roots sum to zero.
Their absolute values sum to twice the sum of their positive parts, giving $\mu=2\tau$ and bounding every finite critical level by $2\tau$.
For $U=1$ the empty product gives $Q=1$ and both measures vanish.

I checked the continuation in C1022 v3 with $t=1/w$.
At infinity the equation at zero has simple root $V=1$ in $V^{2b}-V^b$, with derivative $b$ there.
At $r$ the equation is $1-V^{m_r}B_r(r)=0$ at zero, where $B_r=B/(X-r)^{m_r}$ and $B_r(r)\ne0$.
Every initial choice is simple.
For $0<|t|<\exp(-2\tau/e_p)$ the transformed equation has degree $2b$ and a repeated root would give a critical level $e_p\log(1/|t|)>2\tau$.
On a small circle isolating a simple root the change of the polynomial is uniformly smaller than its original minimum modulus for nearby parameters.
The disk comparison preserves a single enclosed root and the contour integral of $V\partial_V F/F$ divided by $2\pi i$ gives that root holomorphically for the local equation $F=0$.
A finite chain of these neighborhoods along each radial segment still matches for nearby endpoints, so the continuation is holomorphic on the disk.

For a common multiple $N$ of the pole orders, the rotations of the branches at $u^{N/e_p}$ give $\sum_p e_p=2b$ roots over $u^N+u^{-N}$.
Their leading terms separate them near infinity and simplicity precludes any later coincidence on the connected exterior domain.
This exhausts the fiber and the uniqueness of the exterior quadratic root gives injectivity and disjoint branch images.
The two choices $w^{e_p}$ and $w^{-e_p}$ remain distinct even when $\tau=0$ because the domain is open and $|w|>1$.
Growth at infinity and vanishing at $r$ therefore give exactly (2).

### Laurent coefficients and divisibility

The identity $W(\psi(w))=w$ holds near infinity because its quotient by $w$ is a $b$-th root of unity tending to one.
The simple pole with leading coefficient one gives the local inverse in the other direction as well.
Substitution yields a bounded Laurent difference $W^d-H$, whose derivative starts at order $X^{-2}$ since the constant drops out.
Dividing by $d$ and using $W'/W=U/S$ gives (5).
Multiplication by $S/U$ raises the error order to $O(X^{-1})$ and its Laurent coefficients are integral by monicity of $U$.
In particular the constant coefficient of $W^d$ is integral even though the hypothesis on $H'$ leaves $H(0)$ free.

In the variable $X^{-1}$ both normalized series in the Bézout identity are units with integral truncations modulo $X^{-b-1}$ since $d\ge b$.
The constant coefficient one permits inversion in this truncated ring, so signed exponents preserve all indices needed in (6).
Taking polynomial parts of $Z'/h=ZU/S$ discards only negative powers from the tail and gives $D'/h\in\mathbb Z[X]$.
If the displayed tail vanishes, multiplication of $Z-D=O(X^{h-b-1})$ by the divided difference of the $q$-th powers gives $O(X^{-1})$ since $(q-1)h=b-h$.
The polynomial difference vanishes, including for $q=1$, which covers $b=1$ and $d=b$.

Otherwise the first term $aX^{-j}$ of $Z-D$ gives leading coefficient $qa$ at degree $t=b-h-j$ in $B-D^q$ and coefficient $-a$ at $w^{-j}$ in $D(\psi(w))$.
The latter follows from $\psi(w)/w=1+O(w^{-1})$.
Integrality of $B'/b$ and $(D^q)'/b=D^{q-1}D'/h$ gives $b\mid tqa$ if $t>0$.
For $t=0$ this divisibility is automatic.
In either case $b=qh$ and $t=(q-1)h-j$ imply $h\mid ja$.

### Area and exclusion of the first discrepancy

The reciprocal pair for $f(X)$ identifies the level with $\lvert\log|B(X)|\rvert$ away from the poles.
For $s>2\tau$ the two sides of each circle of radius $\exp(s/e_p)$ map locally to opposite sides of the level, with the smaller radii inside $\Omega_s$.
The branch derivatives are nonzero by differentiating the inverse equation.
Fiber exhaustion accounts for the entire boundary and holomorphic orientation places $\Omega_s$ on the left, including the clockwise inner curves.
The closure is bounded and avoids the poles.
For every polynomial $F$, the identity $d\overline F\wedge dF=2i|F'|^2\,dA_X$ gives the normalization in (8) on this domain.
The Laurent series and differentiated series converge absolutely and uniformly on each circle inside the branch domain.
Pairing equal indices in the boundary integral gives $l|c_{p,l}|^2 e^{2sl/e_p}$ with its signed index, even if $F$ takes the same value at several points.

All finite branches give only nonpositive terms and the sole positive term for $D$ is $h e^{2sh/b}$.
Keeping the indicated negative terms at infinity and dividing by this positive term gives weights $e^{-2s(h+k)/b}\ge e^{-2s}$ for $k\le b-h$.
The coefficients are independent of $s$, so the finite sum is bounded by $e^{4\tau}<2$ by taking the infimum over $s>2\tau$.
This uses no convergence on the limiting curves.
The first summand $ja^2/h$ is a positive integer divisible by $|a|$ because $h\mid ja$.
It must be one, forcing $|a|=1$, $j=h$ and $q\ge2$.

With $\varepsilon=-a$, subtraction of $\varepsilon Z^{-1}$ from $D-Z$ cancels the term at $X^{-h}$.
The coefficient of $X^{-k}$ in $Z^{-1}$ needs only index $k-h\le b-2h$ of the inverse normalized series, which is integral by (6).
Since $Z(\psi(w))=w^h$ exactly, the first remaining nonzero coefficient $c$ through $k=b-h$ survives unchanged at $w^{-k}$ alongside $\varepsilon w^{-h}$.
The two contributions then sum to $1+(k/h)|c|^2>2$.
This proves the stated error $O(X^{h-b-1})$, including the empty remaining range for $q=2$.

For $z\ne0$ the two numbers $z,\varepsilon/z$ have product $\varepsilon$, so their power sums satisfy the displayed recurrence with initial values $2,z+\varepsilon/z$ for either sign.
This use of (13) requires no small-measure or parity assumption from C1022 v1.
The divided difference for the monic degree $q$ polynomial $T_q$ grows at most as $X^{(q-1)h}$, leaving error $O(X^{-1})$.
The term $\varepsilon^q/B$ has zero polynomial part, giving $B=T_q(D)$.
For a nontrivial $q$-th root of unity $\zeta$, the choice $z^2=\varepsilon\zeta$ makes the two $q$-th powers equal and $1-\varepsilon/z^2=1-\zeta^{-1}\ne0$.
Differentiation therefore produces a critical value $2z^q$ of modulus two, also for $q=2$.
Since $\deg D=h\ge1$, the critical point has a preimage $\xi$ under $D$.
There $B'=0$ and $B\ne0$, so $G(\xi)\ne0$ and $U(\xi)=0$.
The monic $Q$ would give $\tau\ge\log 2$, contradicting (1).
This excludes every first discrepancy, and the leading coefficient selects $Z=D$ from $Z^q=D^q$.
The polynomial $H-D^{d/h}$ is bounded at infinity and hence constant.

### Contributions and scope

The factorization forces $q\mid m_r$ at every finite pole.
The holomorphic function $D(x_r(w))w^{m_r/q}$ takes values in the finite set of $q$-th roots of unity on a connected domain and is constant there.
Raising it to $d/h$ gives a unit phase and the positive integer exponent $dm_r/b$ in the denominator of the nonconstant term.
The infinity branch gives $w^d+C$ by the leading coefficient choice.
Thus the finite contributions sum to $-d e^{-2sd/b}$ since $\sum_r m_r=b$, while infinity gives $d e^{2sd/b}$.
For fixed $B$, two tests of equal degree differ by a bounded polynomial at infinity and hence by a constant.
After grouping such terms, distinct degrees give distinct indices on each branch and orthogonality leaves precisely the squared moduli of the grouped coefficients.
For $B=X^b$ one has $U=1$ and $H=X^d$ is admissible, so equality in the limit $s\downarrow0$ is genuine.
Equation (4) alone imposes no positive lower bound on $\tau$.

### Source evidence

I found adequate attribution and support for the invoked source statements in the linked local records.
I checked the applications against the recorded editions and passages and did not independently inspect the original publications or re-audit their proofs.
JT26 supplies the resultant convention made explicit in its source unit.
Den09 supplies the normalized integral, and the one-variable formula is the local deduction from the centered Jensen formula in Hay59.
Removing any factor at zero preserves the circle modulus and permits the nonzero center hypothesis.
At radius one the interior corrections cancel the negative logarithms in the center value, retaining $\log|a|$ for leading coefficient $a$ and counting roots with multiplicity.
Boundary zeros have integrable logarithms and zero correction.
The recorded display issue in Hay59 leaves the centered formula (1.2) and its boundary argument available for this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v6 statement](../../claims/Yin_C_G1022_v6.md#statement) | I checked the hypotheses, full lift, branch identities, common power assertion and area inequality (1)–(4). |
| [Finding](#finding) | [C1022 v6 series](../../claims/Yin_C_G1022_v6.md#series) | I checked inversion, integral truncation, signed powers, normalized derivatives and the first coefficient in (5)–(7). |
| [Finding](#finding) | [C1022 v6 area](../../claims/Yin_C_G1022_v6.md#area) | I checked (8)–(9), the strict threshold, both tail exclusions, the recurrence and the critical value contradiction proving (3). |
| [Finding](#finding) | [C1022 v6 equality](../../claims/Yin_C_G1022_v6.md#equality) | I checked all phases, exponents, pole weights, finite combinations and the limiting example for (4). |
| [Finding](#finding) | [C1022 v5 statement](../../claims/Yin_C_G1022_v5.md#statement) | I checked the hypotheses and converse of (3) for the exceptional composition. |
| [Finding](#finding) | [C1022 v5 exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked the primitive critical numerator, unit constant term and doubling of the logarithmic measure. |
| [Finding](#finding) | [C1022 v5 checks](../../claims/Yin_C_G1022_v5.md#checks) | I checked the root choice at each pole and the limiting case of the test with B. |
| [Finding](#finding) | [C1022 v5 area](../../claims/Yin_C_G1022_v5.md#area) | I checked (6) for arbitrary polynomial weights on the common domain and its normalization. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the definitions of the full lift and the critical levels in (1). |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked removal of the pole factors, multiplicities and the leading coefficient formula used by v5. |
| [Finding](#finding) | [C1022 v3 exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked the lifted quadratic factors including shared critical roots and the empty product. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked simple root continuation, exhaustion, injectivity and regularity for the pole orders in v6. |
| [Finding](#finding) | [C1022 v3 area](../../claims/Yin_C_G1022_v3.md#area) | I checked the boundary description and orientation for levels strictly above the lifted measure. |
| [Finding](#finding) | [C1022 v1 recurrence](../../claims/Yin_C_G1022_v1.md#even) | I checked the power sum identity (13) for both signs directly from its recurrence. |
| [Finding](#finding) | [C1022 v1 area](../../claims/Yin_C_G1022_v1.md#area) | I checked the polynomial weight calculation in (8) used on each boundary component in v5. |
| [Finding](#finding) | [C1020 v4 contour calculation](../../claims/Yin_C_G1020_v4.md#motion) | I checked only the local integral for one separated simple root used in v3. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for the scaled factors over the integers. |
| [Finding](#finding) | [JT26 resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the arXiv v1 Section 2 convention for monic first arguments, multiplicities and reversal in absolute value. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1 Section 1 on pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with the leading coefficient and all roots included. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the application of Part I Section 1.2, pages 3–4, formula (1.2) in the TIFR electronic edition, including circle zeros. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle inequality and multiplicity convention of Corollary 7.44 on pages 83–84 of the May 2023 notes for v3. |
