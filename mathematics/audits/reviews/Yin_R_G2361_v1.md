---
author: Yin
---

# Independent review of the local different bound and the discriminant sum

## Finding

I found no mathematical gap in (1) or (2) under the stated hypotheses.
The coefficient of the normalized different in (1) is one, and the loss in (2) is additive and uniform under the stated uniform hypotheses.

I performed this initial independent review for Sheng Yin at `2026-12-27T18:58` UTC as an isolated AI reviewer with no role in developing the proof.
I checked the entire working version [Yin_C_G0901_v618](../../claims/Yin_C_G0901_v618.md#statement) with file SHA-256 `2AF270DF40BF0B74BC556E8C27FEC7662C7C5A0C8F8BCAB201182331B7921D67`.
I formed my first findings from the candidate and the mathematical content of the four cited source passages before examining the inspection evidence in those units.
I used no prior project verdict, proposer discussion or defense.
The earlier coefficient and determinant analyses in the question motivate the problem and supply no premise of the proof.

### Trace dual and differentiation

The residue generator is separable, so its linear factor over the residue field lifts by Hensel's lemma.
The lift has degree at most the residue degree by the lifted polynomial and at least that degree by its residue.
The degree formula gives an unramified field $F_0$ with this residue field and $[F:F_0]=e$.
Successive reduction modulo $p$ gives the integral power basis of $F_0$, whose trace matrix reduces to the nonsingular residue trace matrix.

For $0\le i<e$ the nonzero terms $a_i\pi^i$ with $a_i\in F_0$ have distinct valuations modulo one.
Their minimum is nonnegative exactly when all the coefficients are integral.
This proves the integral basis assertion.
The conjugate valuations $1/e$ give positive integral valuations for nonzero lower coefficients of the minimal polynomial $f$ and valuation one for its constant term.
Taking the leading coefficient in Lagrange interpolation gives the traces of $\pi^i/f'(\pi)$ for $i<e$, and monic reduction gives integrality for larger $i$.
The pairing matrix after column reversal is triangular with diagonal one.
For absolute trace integrality one can test every element of $\mathcal O_F$ also after multiplying it by every element of $\mathcal O_{F_0}$.
Self-duality of $\mathcal O_{F_0}$ therefore gives the same dual $f'(\pi)^{-1}\mathcal O_F$.
In $f'(\pi)$ the leading term has valuation $v(e)+(e-1)/e$ and every other nonzero term has valuation at least one.
This proves (3), including $e=1$.

Differentiation of each nonconstant term in the reduced representative of $b$ loses at most $1/e$ in valuation relative to that term.
The minimum argument gives the claimed bound for $b\ne0$, and the reduced zero representative has zero derivative.
For another representative over $\mathcal O_{F_0}$ the difference is $fH$ with integral $H$, so the derivative changes by $f'(\pi)H(\pi)$.

### The extra contribution from a power

Put $D=(p-1)p^{j-1}$.
Reduction of the geometric product gives $g(T)\equiv T^D\bmod p$.
At its root $w$ the constant and leading terms must tie at valuation one, since $w$ reduces to zero and the intermediate terms have larger valuation.
Thus $1/e\le v(w)=1/D$.
Differentiating the product at $w$ gives $g'(w)(\xi^{p^{j-1}}-1)=p^j\xi^{p^j-1}$, so $v(g'(w))=j-1/(p-1)$ by the order-$p$ case.

For $D\ge2$ the constant coefficient of the reduced representative $B$ of $w$ lies in $p\mathcal O_{F_0}$.
Every nonconstant term of $g$ evaluated there has valuation at least two.
Consequently $g(B(0))/f(0)$ is a unit, and so is $Q(\pi)$ for $Q=g(B)/f$.
The identity $g'(w)B'(\pi)=f'(\pi)Q(\pi)$ forces $B'(\pi)\ne0$ and gives (4).
For $p=2,j=1$ only $\partial_F\ge0$ is needed.

For odd $p$ take reduced representatives $A,E$ of $X,\xi(y-1)$.
Then $P=A^p-1-E$ represents $w$ because $X^p=\xi y$.
The terms of $P'(\pi)=pX^{p-1}A'(\pi)-E'(\pi)$ have valuations at least $1$ and $1-c-1/e$, respectively, including $E=0$.
Cancellation can only improve this lower bound.
Since $v(B'(\pi))=\partial_F-j+1/(p-1)<\partial_F$, the derivative congruence forces $v(P'(\pi))=v(B'(\pi))$.
Using $1/e\le1/(p-1)$ gives precisely (5).

### Extraction and counting the levels

For one extraction the constant term of the iteration has valuation at least $b$.
The intermediate terms have valuation at least $2b$ and the last has valuation at least $pb-1>b$.
Factoring a difference gives a gain of at least $\min(b,(p-1)b-1)>0$ on this complete closed ball, also when the intermediate range is empty.
Iteration gives a root in $F$, and successive thresholds $r-1+b,\ldots,b$ give the claimed root for $r>0$.
For $r=0$ take $y=Y$.
Above $1/(p-1)$ each powering by $p$ raises the valuation of the difference from one by at least one.
At the threshold the binomial lower bound still holds in the presence of cancellation.
A difference equal to zero contributes one after truncation.

For odd $p$ the discarded count $t=m-M=\min(m,\lfloor a+1/2\rfloor)$ is zero for $a<1/2$ and is at most $2a$ otherwise.
This settles $M=0$.
For $M>0$ the remainder $c=\max(0,a-t)$ is strictly below $1/2$, with $c=0$ at the rounding ties.
Thus $v(Y-1)\ge M-c$ permits $M-1$ extractions with $b=1-c>1/(p-1)$ even for $p=3$.
The quotient $X^p/y$ raised to $p^{M-1}$ is one.

If $j\ge1$, the indices through $M-1-j$ kill this quotient and leave at least one powering of $y$.
Each contributes one, and (5) brings the total including $\partial_F$ to at least $M-c-2/(p-1)$ even when $j=M-1$.
If $j=0$, the first $M-1$ indices contribute at least $M-1-c$, with the empty sum valid for $M=1$.
Since $X^p=y$ reduces to one, $X$ reduces to one and the term at $h=M$ contributes at least $1/e$ even for $X=1$.
Together with (3) this gives at least $M-c$.
The inequality $t+c\le3a$ suffices in both cases.

At two, $m-M\le a+3$ settles $M=0$.
For $M>0$, $m-a\ge M+2$ permits $M$ extractions with $b=2$.
For $h\le M-j$ the power $2^{M-h}$ kills $X/y$ and the corresponding power of $y$ is congruent to one at valuation at least two.
The $M-j$ contributions and $\partial_F\ge j-1$ give at least $M-1$, including $j=0,1,M$.
The deficit is at most $a+4\le3a+5$ as required by (1).

### Summation and normalization

The divisibility condition makes $2n_p/p^{m_p}$ integral and the chosen local unit has the required $p^{m_p}$-th power.
At each place the $ef$ embeddings each contribute the integer different exponent divided by $e$.
Completion decomposes the trace pairing over the local factors, so the resulting weight $f$ agrees with the discriminant valuation even in a non-Galois field.
Averaging and weighting by $\log p$ gives $\log C$ on the left of (1) and a total error from $3a$ of $o(L)$.

For $k$ distinct prime divisors, $k!\le C$ gives $k=O(L/\log L)$ by the stated factorial bound when $k\ge\sqrt L$, and smaller $k$ already satisfy this estimate.
The constant terms cost $O(k+1)$.
For $Y=L/\sqrt{\log L}$ the floor differences in the central binomial coefficient are nonnegative and equal one for $A<p^h\le2A$.
Summing the logarithmic bounds over dyadic intervals through the first endpoint at least $Y$ gives $O(Y)$ including the cutoff itself.

For each prime with a remaining level, all $r_h$ are finite and nonnegative by nontorsion and integrality.
The binomial inequality $r_{h-1}\ge\min(1+r_h,pr_h)$ holds also at equality of the two arguments and at $r_h=0$.
Hence the terms with $h>h_0$ sum to at most $r_{h_0}-r_{m_p}$.
Adding the first term gives the bound $2r_{h_0}$ even for $h_0=m_p$.
The sum of $r_{h_0}$ over embeddings is the $p$-valuation of the nonzero integer norm of $\beta^{b_p}-1$.
The archimedean product bounds the weighted average cost by $2\log 2+2b_p h(\beta)$, with $b_p h(\beta)\le2n_p h(\beta)/Y$.
Thus the total loss beyond the averaged congruence errors is $O(Y+(1+L/Y)L/\log L)=o(L)$ independently of $d$.
For $C=1$ both prime sums are empty.

For the primitive minimal polynomial $P_\beta$ the total natural logarithmic measure is $[\mathbb Q(\beta):\mathbb Q]h(\beta)$.
Each conjugate occurs $[K:\mathbb Q(\beta)]$ times in the archimedean product, explaining the average by $d$.
The conclusion controls only primes dividing $C$ under the stated assumptions.
Any combined discriminant estimate must account for overlap there.
This intermediate review makes no decision on the absolute gap for all nonzero integer polynomials of unrestricted degree.

### Source evidence and limits

I accept the stated inputs at the scopes below on the recorded source inspections and the hypothesis checks above.
I did not re-audit the original source proofs.
The ND26 unit records the Stacks Project passages for local fields and cites Conrad's notes for the trace convention.
The unverified Serre attribution there and the resultant issue elsewhere in Smy08 play no role here.
The cited passages give no exact references for the classical power-basis formula for the different or for Chebyshev's bound on the weighted prime-power sum.
The candidate proves both directly.
Exact references for these two results remain an attribution follow-up for the main agent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0901_v618.md#origin) | I distinguished the motivating examples from the premises used in the proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0901_v618.md#statement) | I checked the quantifiers, valuations, constants, uniform errors and both conclusions. |
| [Finding](#finding) | [Local coordinates](../../claims/Yin_C_G0901_v618.md#basis) | I checked the integral bases, trace dual, (3) and derivative congruence over the unramified subfield. |
| [Finding](#finding) | [Cyclotomic derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the unit quotient, exceptional linear case and strict valuation comparison in (4) and (5). |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0901_v618.md#lifting) | I checked contraction, rounding and all ranges of surviving powers at every prime in (1). |
| [Finding](#finding) | [Norm sum](../../claims/Yin_C_G0901_v618.md#sum) | I checked the embedding weights, cutoff, telescoping and uniform norm estimate in (2). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v618.md#limits) | I checked the restriction on the discriminant sum and its relation to the original measure. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used the normalization in equations (3)–(5) of math/0701397v2 and checked extension of the height average to the given field. |
| [Finding](#finding) | [ND26 local fields](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I used The26b tags 04GM, 04GG part (4), 09E8 and 09E9 as inspected on 27 December 2026 for simple-root lifting and the local degree formula. |
| [Finding](#finding) | [ND26 trace convention](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace-dual convention in Con26g Definitions 3.2 and 4.1 and its use in the local calculation. |
| [Finding](#finding) | [Con26g discriminant](../literature/Con26g/Yin_U001.md#con26g-u001) | I used Theorem 4.8 on page 11 of the author edition for the field discriminant and checked the local residue-degree weights. |
