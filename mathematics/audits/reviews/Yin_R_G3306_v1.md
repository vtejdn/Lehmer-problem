---
author: Yin
---

# Independent review of differential numerators and the estimate at zero

## Finding

At 2027-01-01T12:25 UTC I found **no mathematical gap** in the full statement and argument of [C1029 v2](../../claims/Yin_C_G1029_v2.md#statement), including (4)–(7) with their stated restrictions.
I reviewed the entire working file with SHA-256 `4EE8BB8DBF56DC63C6F9B88E4C25CC030A2CF3C75A29FD5A609DC5E8E025C758`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, questions to check, Task context and startup facts.
I formed my initial findings from the candidate and the mathematical content of the cited inputs with assessment histories and prior findings withheld.
I then checked the relevant decisions, source evidence, R2875 and the cited context.
I used no development dialogue or author defenses.
This finding concerns the intermediate Claim alone.

### Poles and common factors

Differentiating $G_j$ gives $G_{j+1}=\theta G_j+nG_1G_j$.
The two terms involving $\theta A/A$ cancel, leaving (8) with coefficient $-(n+j)$ on $(\theta P)F_j$ and $-m_0$ on $PF_j$.
The hypothesis on $\theta A$ gives integrality at the first step, and (8) preserves it.
At a root $\alpha$ of $P$, simplicity, $\alpha\ne0$ and $A(\alpha)\ne0$ give a nonzero first value and nonzero successive multipliers $-(n+j)\theta P(\alpha)$.
Only the last summand can have order $r$ as a pole, and it has that order precisely when $B_r(\alpha)\ne0$.
Once the other finite nonzero poles have disappeared, multiplication by $P^r$ leaves a rational function over $K$ whose reduced denominator can only be a monomial.
This proves the regularity criterion for arbitrary Laurent shifts.

At every zero of $A$, squarefreeness and coprimality give $P\theta A/n\ne0$.
Thus $F_1$ is coprime to $PA$ over $\mathbb Q$, including when $A=1$.
Its constant term excludes zero as a root.
At a root $\beta$ of $Q_i$, if the leading local term is $a(X-\beta)^s$ with $s>0$, then $P\theta F_j$ starts with $as\beta P(\beta)(X-\beta)^{s-1}$.
Its coefficient is nonzero and the other term in (8) has order at least $s$, so the order falls by exactly one.
The minimum through row $r$ is therefore $\max(a_i-r+1,0)$ even if a later row vanishes there again.
The first row exhausts the possible factors and the last excludes $P$.

Every row is divisible by $c$ by (8), and the monic factor $P^{r-1}$ leaves the first content exactly $c$.
Gauss's content formula over $\mathbb Z$ ensures that the primitive common factors divide the rows after removal of $c$ in $\mathbb Z[X]$.
This proves the integer gcd in (2), also for $r=1$ and the empty product.
The first divided row is primitive.

### Both inclusions over every number field

In (10) a common power of $X$ clears negative exponents from the given Laurent polynomials.
Division by monic $A$ has integral quotient whenever exact over $K$, by uniqueness of the remainder.
This gives integrality of $Y$.
Since $\gcd(A,\Delta_r)=1$ over $\mathbb Q$, the same Bézout identity over $K$ makes $H=Y/\Delta_r$ Laurent over $K$.
Now $AH$ is integral by the divided rows, and shifted monic division gives $H\in\mathcal R_K$.
This step retains even the nonunit content without requiring $\Delta_r$ to be monic or $\mathcal O_K$ to have unique factorization.

The divided rows have polynomial gcd one over $\mathbb Q$, so clearing a rational Bézout identity puts a positive integer $D_0$ in the Laurent ideal.
For each prime divisor $p$ the primitive first row survives reduction.
After a shift, its lowest and highest coefficients are units over $\mathbb F_p$.
Its relation eliminates negative powers and reduces high powers, giving a finite quotient, including the zero ring for a single term.
For $d_i=p_1\cdots p_i$ and $d_0=1$, multiplication by $d_{i-1}$ maps $S/p_iS$ onto $d_{i-1}S/d_iS$.
This proves finiteness with repeated primes, and $D_0=1$ gives $S=0$ directly.
Since $X$ is invertible, a repetition of powers gives a positive exponent $T$ over the original integer ring.

If $L_j$ are the Laurent coefficients of this binomial identity, taking $B_j=AH L_j$ gives (10) with $Y=(X^T-1)\Delta_r H$ for every $H\in\mathcal R_K$.
The same $T$ works for all $K$.
A torsion root would force the irreducible monic $P$ to divide a binomial $X^k-1$ and hence have measure zero.
Thus the multiplier and $\Delta_r$ both preserve nonvanishing at every prescribed root.

### Costs and infima

The finite maximum for $(Y,P^r)$ is one at each prime by integrality and monicity.
In an extension every embedding occurs with the same multiplicity on restriction, giving the same average with both complex embeddings counted.
The logarithm of the maximum is bounded above on the circle and bounded below almost everywhere by the integrable $r\log|P|$.
C904 v313 states its pair convention for two nonzero entries.
The explicit integral here also gives $H_r(0)=r\,m(P)$, which suffices for zero output.

The choice $H=1$ supplies admissible numerators for both sets.
For nonzero $H$ its leading coefficient $a$ after a shift satisfies $\mathbb E_\sigma\log|\sigma a|=\log|\mathrm N_{K/\mathbb Q}a|/[K:\mathbb Q]\ge0$.
Adding the nonnegative root terms gives the lower bound $m(\Delta_r)$ for the mean measure of $\Delta_r H$.
The other lower bound comes from $P^r$ pointwise.
The right inclusion gives $a_r(K)\le b_r(K)$, and each admissible multiple for $a_r(K)$ transfers to the other set with pointwise maximum increased by a factor at most two.
Taking infima first within each field and then over fields preserves the comparisons because the additive loss is constant.
No minimum or common field of definition is needed.
A simultaneous monomial shift of $Y$ and the $B_j$ preserves (10), the cost and nonvanishing at the roots of $P$.
For the other set $\Delta_r(0)\ne0$ makes the lowest exponent of a nonzero multiple equal to that of its multiplier.
This proves the unrestricted ordinary polynomial versions as well.

### First change at zero

The series $A/P^n$ starts with one and cannot be constant by coprimality and positive degree of $P$.
Logarithmic differentiation gives the nonzero coefficient $v$ at $u$, and $F_1/(PA)$ is integral as a series since $P(0)A(0)=1$.
Thus $v$ is an integer.
In $G_2=\theta G_1+nG_1^2$ the constant and degree $u$ coefficients are $m_0h$ and $(u-2m_0)v$.
Shifting the pair to combined lowest exponent zero preserves both coefficient maxima and gives an output regular at zero.

At the first mismatch below $u$, multiplication by $P^2$ preserves the leading term $h(m_0b_i-c_i)X^i$.
The constant coefficient bound after removing $X^i$ and the nonzero integral norm of the mismatch give $\log h$ on averaging.
If all these differences vanish, $c_0=m_0b_0$ forces $b_0\ne0$ by the choice of shift.
The correction at $u$ is then $((u-2m_0)b_0+c_0)v=(u-m_0)vb_0$.
All lower terms vanish, so the coefficient $a_u$ in the proof is unchanged by multiplication by $P^2$.
The triangle inequality bounds $|u-m_0|\,|v|\,|\sigma b_0|$ by $|\sigma a_u|+h(m_0M_{B,\sigma}+M_{C,\sigma})$, hence by the displayed product in the candidate.
The integral dominates $\log\max(1,|\sigma a_u|)$ by the constant coefficient bound when $a_u\ne0$ and by $2m(P)\ge0$ in every case.
For $u\ne m_0$, averaging logarithms and using the norm of $b_0$ proves (6), including $Y=0$.
The exclusion of $u=m_0$ is needed for this logarithm.

In (7) the linear coefficient forces $u=1$ and $|v|\ge N^4$.
The Euclidean norms dominate the maxima in every degree, and $h\le N/n$ gives $h(m_0M_{B,\sigma}+M_{C,\sigma})=O(N^{7/2})$ uniformly.
Since $m_0-1\ge N/2-1$, the second entry of (6) is at least $\tfrac32\log N-O(1)$, eventually above $\log h\le\log N$.
For fixed $P,n$ the residue map $w\mapsto 2w/n-[X]P$ is bijective because $p$ is odd and $p\nmid n$.
The integers of modulus below $N^4$ represent at most $2\lfloor N^4\rfloor+1$ residues.
Outside their preimage every admissible lift satisfies the inequality, with no assertion of existence of lifts.

### Source evidence and scope

I found the recorded source evidence sufficient for the uses above.
Den09, arXiv 0905.0604v1, Section 1, pp. 1–2, supplies the measure convention.
The root sum follows after removing powers of $X$ and applying Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2), at radius one.
The shifted polynomial is nonzero at the center.
The interior corrections cancel the negative root logarithms, and boundary zeros have integrable logarithms and zero correction.
The centered formula and boundary argument avoid the defective general display identified in the audit.
Hun74, Lemma III.6.11, pp. 162–163, applies to the nonzero integer factors here.
I used the recorded source inspections without a new review of the original publications.
I checked the C904 v313 decision and the height evidence in R2875 only for the pair convention and its use here.

In the second order expression of S95, $B=A$ and $C=0$ already remove the auxiliary poles and retain order two when the degree is free.
This observation gives no cost control.
For primitive squarefree $F_1$, (2) gives $\Delta_r=1$ for $r\ge2$.
The comparison then leaves the bounded joint height problem for integral numerators, with no bound on $T$ or on the representing coefficients.
The estimate at zero constrains the specified coefficient regime and leaves smaller Taylor changes open.
The argument supplies no uniform upper bound along shrinking records and makes no decision on the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v2 statement](../../claims/Yin_C_G1029_v2.md#statement) | I checked the hypotheses, the pole criterion, both inclusions in (4) and all versions of (5). |
| [Finding](#finding) | [Second order statement](../../claims/Yin_C_G1029_v2.md#endpoint) | I checked (6), the scope of (7) and the quantifiers for lifts of residue classes. |
| [Finding](#finding) | [Differentiated rows](../../claims/Yin_C_G1029_v2.md#recursion) | I checked the recurrence, the exact orders and the integer gcd including content. |
| [Finding](#finding) | [Integral division](../../claims/Yin_C_G1029_v2.md#necessity) | I checked both monic divisions with Laurent shifts over each $\mathcal O_K$. |
| [Finding](#finding) | [Finite quotient](../../claims/Yin_C_G1029_v2.md#finite) | I checked the annihilating integer, repeated prime factors, invertibility and the common exponent in (4). |
| [Finding](#finding) | [Infima](../../claims/Yin_C_G1029_v2.md#height) | I checked the two lower bounds, the loss of at most $\log 2$, field infima and ordinary representatives. |
| [Finding](#finding) | [Lowest coefficients](../../claims/Yin_C_G1029_v2.md#change) | I checked both cancellation cases, zero output, the growth estimates and the exceptional residues. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1029_v2.md#limits) | I checked which cost and degree restrictions the conclusions leave open. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1029_v2.md#origin) | I checked the stated relation to the two derivatives and the role of unrestricted degrees. |
| [Finding](#finding) | [C904 v313 formula (1)](../../claims/Yin_C_G0904_v313.md#statement) | I checked the given pair, the normalization by field degree and the domain of the formula. |
| [Finding](#finding) | [C904 v313 local heights](../../claims/Yin_C_G0904_v313.md#places) | I checked field extension, the integral norm convention and monomial shifts at the required scope. |
| [Finding](#finding) | [C904 v313 decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I checked the selection of the local height argument and its review. |
| [Finding](#finding) | [R2875 v1 finding](Yin_R_G2875_v1.md#finding) | I checked the relationship and bindings for the height argument in C904 v313. |
| [Finding](#finding) | [R2875 v1 height checks](Yin_R_G2875_v1.md#records-and-heights) | I compared the evidence for embedding weights, integrability and shifts with the uses here. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen’s formula with the leading coefficient and multiplicities retained. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and the treatment of boundary zeros in Part I, Section 1.2, formula (1.2). |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for nonzero factors over the integers and its use after removing the content. |
| [Finding](#finding) | [S95 construction](../../strategies/Yin_S_G0095.md#mechanism) | I compared the specified second order expression and the requirements at the poles. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the individual scope cited for the investigation. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted measure and objective with this intermediate result. |
