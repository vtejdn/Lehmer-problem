---
author: Yin
---

# Independent review of differential numerators and their joint height in C1029 v2

## Finding

At 2027-01-01T12:27 UTC I found **no mathematical gap** in the full statement and proof of [C1029 v2](../../claims/Yin_C_G1029_v2.md#statement), including (4)–(7) and the restriction to ordinary polynomials in (5).
I inspected the entire working file with SHA-256 `4EE8BB8DBF56DC63C6F9B88E4C25CC030A2CF3C75A29FD5A609DC5E8E025C758`.
Sheng Yin is the human author of this record.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the review questions, the objective and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical inputs with assessment histories withheld.
I then checked the cited source inspections, the selected C904 v313 decision and the applicable part of R2875.
I used no development dialogue, author defenses or prior verdict on this candidate.

### Poles and the integer divisor

Logarithmic differentiation gives (1), and the term from differentiating $A^{-1}$ cancels the $P\theta A$ term of $nF_1$ in $\theta G_j+nG_1G_j$.
The remaining coefficients of $\theta P$ and $P$ in (8) are $-(n+j)$ and $-m_0$.
The divisibility $n\mid\theta A$ starts the integral recursion.
At each root $\alpha$ of $P$, simplicity and $\alpha A(\alpha)\ne0$ make $F_1(\alpha)$ and every successive multiplier $-(n+j)\theta P(\alpha)$ nonzero.
Only the last summand can have pole order $r$, and it has that order exactly when $B_r(\alpha)\ne0$.
Thus multiplying a sum regular off the allowed set by $P^r$ leaves possible poles only at zero and infinity.
Its reduced denominator over $K$ is a monomial up to a scalar, which proves the regularity criterion in both directions.

The value $P(\lambda)\theta A(\lambda)/n$ is nonzero at every root of $A$, with the condition vacuous for $A=1$.
Since $F_1(0)=-h$, a root $\beta$ of any $Q_i$ satisfies $\beta P(\beta)\ne0$.
At positive order $s$ the leading coefficient after one recursion is multiplied by $s\beta P(\beta)$ at order $s-1$.
Separability therefore gives the minimum order $\max(a_i-r+1,0)$, even if later rows vanish again at $\beta$.
The last row excludes $P$, and the first limits the other common factors to the $Q_i$.
The recursion preserves divisibility by $c$, and the first row has content exactly $c$ since $P$ is primitive.
Gauss's content formula makes the primitive part of the rational gcd divide every row divided by $c$ in $\mathbb Z[X]$, including for nonmonic $Q_i$.
This also covers constant $F_1$, and at $r=1$ the divided row is a unit.

In (10) monic division by $A$ after clearing Laurent shifts gives integral $Y$.
A rational Bézout identity for $A,\Delta_r$ persists over every $K$, so $AY=\Delta_r U$ implies $H=Y/\Delta_r\in K[X,X^{-1}]$.
Applying the same monic division to $AH=U$ gives integral $H$, including the full content restriction.
This works for arbitrary rings of integers without assuming unique factorization there.

### A single exponent for every field

The divided rows generate the unit ideal over $\mathbb Q[X]$, so clearing the coefficients of a Bézout identity gives $D_0$.
The first divided row is primitive and survives modulo each prime, even if its leading term disappears.
Shifting its reduction to a polynomial with nonzero constant term gives either a unit or a relation bounding both positive and negative powers in $S/pS$.
With $d_i=p_1\cdots p_i$ and $d_0=1$, multiplication by $d_{i-1}$ maps $S/p_iS$ onto $d_{i-1}S/d_iS$.
This accounts for all additive torsion, including repeated prime factors, since $D_0 S=0$.
In the finite quotient one can cancel the smaller power of the unit $X$ in a repetition.
The zero ring admits $T=1$.
If $L_j$ are the resulting integral Laurent coefficients of the binomial in the divided rows, then $B_j=AH L_j$ gives (10) with $Y=(X^T-1)\Delta_r H$ for every $K$.
A torsion root of $P$ would make the monic irreducible $P$ divide a polynomial $X^k-1$, forcing $m(P)=0$.
Thus the binomial and $\Delta_r$ preserve nonvanishing at every prescribed root.

### Pair height and the two infima

The finite coefficient maximum of the pair is one by integrality and the leading coefficient of $P^r$.
Each complex embedding counts once, and restriction from an extension repeats each embedding equally often.
On the circle the logarithm of the maximum is bounded above and dominates the integrable $r\log|P|$.
C904 v313 defines its pair for two nonzero entries.
The displayed integral in C1029 v2 directly extends the convention to $H_r(0)=r\,m(P)$, as needed for (6).

For a nonzero integral Laurent multiple, the mean logarithm of the absolute leading coefficient of $H$ is $\log|N_{K/\mathbb Q}(\operatorname{lc}H)|/[K:\mathbb Q]\ge0$.
Additivity then retains the entire $m(\Delta_r)$, including its leading coefficient, in the second lower bound.
Taking $H=1$ yields admissible examples.
The right inclusion gives $a_r(K)\le b_r(K)$, and applying the left inclusion to each admissible multiple multiplies the pointwise maximum by at most two.
The resulting additive constant survives the infimum over fields without any attainment assumption.
A common monomial clears Laurent powers while preserving height and all orders at roots of $P$.
For a multiple of $\Delta_r$ the same shift can clear the quotient since $\Delta_r(0)\ne0$.
This gives the ordinary polynomial version of (5) with unrestricted degrees.

### The first nonzero coefficient of positive degree

After the joint shift, at least one of $b_0,c_0$ is nonzero and both sides of (3) are regular at zero since $A(0)=P(0)=1$ in (8).
A constant series $V=A/P^n$ would give $A=P^n$, contrary to coprimality.
Since $V(0)=1$, the series $G_1+h=(\theta V)/(nV)$ starts with $vX^u$.
In particular $v$ is a nonzero rational integer since $F_1/(PA)$ has integral series.
The constant and degree $u$ coefficients of $\theta G_1+nG_1^2$ are $m_0h$ and $(u-2m_0)v$, respectively.
Multiplication by $P^2$ preserves the first nonzero coefficient.

A first mismatch below $u$ gives the coefficient $h(m_0 b_i-c_i)$.
Removing $X^i$ and applying the constant term bound at each embedding gives $H_2(Y)\ge\log h$ after averaging, since $m_0 b_i-c_i$ has nonzero integral norm.
Otherwise $c_0=m_0b_0$ forces $b_0\ne0$, and the correction in degree $u$ is $((u-2m_0)b_0+c_0)v=(u-m_0)vb_0$.
Writing $L_\sigma=h(m_0M_{B,\sigma}+M_{C,\sigma})$, the triangle inequality gives
$$
 |u-m_0|\,|v|\,|\sigma(b_0)|
 \le |\sigma(a_u)|+L_\sigma
 \le \max(1,|\sigma(a_u)|)(1+L_\sigma).
$$
The local integral is at least $2m(P)\ge0$ and, when $a_u\ne0$, at least $\log|\sigma(a_u)|$ by the shifted constant term bound.
Together these give the lower bound $\log\max(1,|\sigma(a_u)|)$.
This includes $a_u=0$ and identically zero output.
For $u\ne m_0$, averaging the logarithms gives the second bound in (6) by the norm of $b_0$.
The norm arguments allow roots of unity as coefficients and require no lower bound at an individual embedding.

Under (7), $u=1$, $|v|\ge N^4$ and $m_0-1\ge N/2-1$.
The coefficient maxima are bounded by the Euclidean norms, so $L_\sigma=O((N/n)nN^{5/2})=O(N^{7/2})$ uniformly.
Hence $D\le(7/2)\log N+O(1)$, and the second entry in (6) is at least $(3/2)\log N-O(1)>\log h$ eventually since $h\le N$.
For fixed $P,n$ the residue of the integral linear difference is $2[X]W/n-[X]P$, a bijective affine function of $[X]W$ for odd $p\nmid n$.
At most $2\lfloor N^4\rfloor+1$ residues admit an integer representative of modulus below $N^4$.
Outside their preimage every admissible lift meets the bound, with no assertion of lift existence.

### Source evidence and limits

I found the cited evidence sufficient for the uses made here.
I used the recorded source inspections without a new review of the original publications.
Section 1 of Den09, arXiv 0905.0604v1, pages 1–2, supplies the Haar probability convention.
The root sum is the deduction in Den09 U001 from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2).
Removing the monomial at zero allows the centered formula, whose interior corrections cancel the negative root logarithms and whose boundary zeros contribute integrable singularities with zero correction.
The electronic edition's defective general display plays no role in this deduction.
Hun74, Lemma III.6.11, pages 162–163, applies to nonzero polynomials over the unique factorization domain $\mathbb Z$.
I also checked the height normalization directly and matched the first 32,068 bytes of C904 v313 to the digest in R2875.

For primitive squarefree $F_1$, (2) gives $\Delta_r=1$ for $r\ge2$.
The comparison leaves the bounded joint height problem for integral numerators with all poles retained.
It gives no size bound on the representing coefficients or on $T$, and (6) excludes $u=m_0$.
This finding covers the intermediate claim only and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v2 origin](../../claims/Yin_C_G1029_v2.md#origin) | I checked how the stated question distinguishes unrestricted degrees from bounds on coefficient size. |
| [Finding](#finding) | [C1029 v2 statement](../../claims/Yin_C_G1029_v2.md#statement) | I checked the hypotheses, definitions, regularity, pole orders, both inclusions and all comparisons in (1)–(5). |
| [Finding](#finding) | [Second order statement](../../claims/Yin_C_G1029_v2.md#endpoint) | I checked the quantifiers, possible zero output, estimate (6), hypotheses (7) and the residue count for all admissible lifts. |
| [Finding](#finding) | [Differentiation and gcd](../../claims/Yin_C_G1029_v2.md#recursion) | I checked (8)–(9), the order drop, exact content and nonmonic factors. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G1029_v2.md#necessity) | I checked (10) and both applications of monic division over each ring of integers. |
| [Finding](#finding) | [Binomial](../../claims/Yin_C_G1029_v2.md#finite) | I checked finiteness with prime powers, the uniform exponent, the representing coefficients and preservation of poles. |
| [Finding](#finding) | [Infima](../../claims/Yin_C_G1029_v2.md#height) | I checked the norm bound, the pointwise cost, infima across fields and ordinary shifts. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G1029_v2.md#change) | I checked both Taylor cases, complete cancellation, the uniform exponents and the exceptional residues. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1029_v2.md#limits) | I checked the remaining joint height requirement and the scope of the coefficient restriction. |
| [Finding](#finding) | [C904 v313 definition](../../claims/Yin_C_G0904_v313.md#statement) | I checked (1) for the given pair with both entries nonzero and the counting of complex embeddings. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension invariance, the scalar norm convention and monomial shifts at the integral pair used here. |
| [Finding](#finding) | [C904 v313 decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I confirmed selection of the local height argument and its review at this version. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the earlier coverage of the embedding weights and norm formula for C904 v313. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and allowing circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula, boundary treatment and multiplicities used in the coefficient bounds. |
| [Finding](#finding) | [Hun74 content lemma](../literature/Hun74/readme.md#primitive-products) | I checked the inspected content identity over the integers for the first row and primitive products. |
