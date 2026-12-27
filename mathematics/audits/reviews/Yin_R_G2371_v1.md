---
author: Yin
---

# Independent review of the complementary measure in a rational pullback

## Finding

The proof of C345 v1008 has a gap in removing the degree cutoff.
The unrestricted $\log\log\lambda_*$ term remains unproved in the lower bound of (1) and the first line of (3).
The upper bound in (1), uniform divergence of $b$, all of (2), the degree inequality in (3), the height sum in each fibre and the exclusion of every conjugate target follow at the cited input scopes.

I completed this intermediate review at 2026-12-27T19:55 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0345_v1008.md` at SHA-256 `54D0FC30BE8934818212DB22B6E4E9AE66DD0B6D19E0CCCEAAD8A96951110165`.
I first read the fixed candidate and the relevant mathematical bodies with assessment histories withheld.
After forming my findings I compared the cited inputs with their selected decisions, source evidence and applicable reviews.
I received no proof development dialogue, author defense or prior verdict on this candidate.
This finding makes no Claim or Task decision.

### The relative bound

The height formula gives $m(P_i)=d_i i h_0$ even when powering identifies conjugates.
A single nonzero term cannot vanish at $\alpha\ne0$, so the minimum over nonempty lists agrees with the minimum in C345 v1006.
The list from $P_1$ ensures existence.
That input gives $D,\lambda_*\to\infty$ with $d_j\ge D$, hence both entries of the minimum in (4) diverge.
The ratio $e=d_q/d_j$ is eventually a positive integer, and $X=e qh_0>jh_0=Y$.

Failure of a uniform positive lower bound for $b/(1+X)$ at small $\mu$ gives a sequence with $\mu\to0$ and $b/(1+X)\to0$.
A bounded subsequence of $X$ would have $b\to0$ there, violating (4).
Thus $X\to\infty$ and $b=o(X)$, exactly the additional hypotheses of C345 v1007.
Clearing its equation on the original $\alpha$ gives coefficients $\sigma A,-\sigma B,B,-A$ at $0,K,N,N+K$ respectively.
All four are nonzero and the exponents are strictly increasing.
C901 v620 applies to this rational polynomial with unrestricted dilation and coefficient size, giving $\mu\ge\kappa_4$ on the tail.
This contradiction proves (5) uniformly without a power preservation assumption.
In particular $1+b+2X\ll b$, so (4) already proves uniform divergence of $b$.

### The logarithms in the length estimate

Write $d=d_j$ and $L=\log\log\lambda_*$ in this section.
Substitution of $z^j$ preserves the coefficient length and the distinctness of the nonzero terms of $P_j$.
Multiplying the bounds $1+|y|\le2\max(1,|y|)$ for its roots and including its leading coefficient gives $\lambda_*\le 2^d\exp(m(P_j))$.
Consequently the valid implication is
$$
\log\lambda_*\le d(\log 2+Y)\le d(1+X)
\quad\Longrightarrow\quad
L\le\log d+\log(1+X).
$$
The first proposed upper bound for $L$ in the next display of the candidate equals
$$
\log\log d+\log\left(1+\frac{\log(1+X)}{\log d}\right)
=\log\big(\log d+\log(1+X)\big).
$$
Taking this further logarithm bounds $\log L$.
The last comparison with $\log\log d+X$ is valid for $d\ge3$, but the first inequality lacks justification.

For a test of the numerical inference alone take $\lambda_*=2^d$, $X=1$ and $Y=1/2$ with $d\to\infty$.
These values satisfy the coefficient estimate, while $L=\log d+\log\log 2$ grows faster than any constant times $\log\log d+X$.
Even (4) and (5) allow $b$ of order $\log\log d$ in this test.
This test makes no assertion that such data come from algebraic returns.
It identifies the missing implication in the range $L>\log\log d$ and leaves the truth of the stronger bounds open.

### The inverse estimate and the second presentation

For small $\mu$, the source $P_j$ is monic irreducible with constant term one and degree tending uniformly to infinity by the unit and degree inputs in C345 v1007.
The rows meet the joint primitivity and coprimality hypotheses of C345 v1003.
Its measure parameter uses the pullback after division by content, so $M=b+X$ and its threshold parameter is $B=1+b+X+Y\ll b$ by (5).
Thus $M\le\mathcal H(R)+Y+\log 2$ gives the upper bound in (1) since $Y<X$.
If $B\le a\log\log d_j$, the inverse estimate gives $\mathcal H(R)\ll b$.
Otherwise $\log\log d_j<B/a\ll b$.
The bound $1+\mathcal H(R)\gg\log\log\lambda_*$ from v1006 gives no upper control of $\mathcal H(R)$ in this latter case.
Combining the nonnegative terms with a smaller absolute constant therefore gives the lower bound in (1) with $\log\log\lambda_*$ replaced by $\min\{\log\log d_j,\log\log\lambda_*\}$.

The second presentation in v1006 allows arbitrary complex scalars, Laurent shifts and common factors in the two nonzero rows from the same bounded list.
The minimal integer dependence uses both rows, and the cross multiplication identity survives simultaneous zeros after common multiplication.
The height bound $\mathcal H(R)\gg_{k,H}\log D$ therefore applies with precisely the stated fixed parameters.
Substitution in the minimum just obtained and (5) prove (2) independently of the disputed step.
On shrinking strict records $d_j=d_1$ and $\log D\sim\log d_1$, so $\log\log d_1$ is eventually the smaller term.

### One copy of the prescribed factor

The raw pullback is nonzero by nonconstancy, and division by its positive content preserves roots and multiplicities.
By primitivity of $T$ and $P_q$, Gauss's lemma gives a primitive integral quotient $Q=T/P_q$.
Thus $m(T)=m(P_q)+d_j b$, which gives the first line of (3) with the same minimum replacing the unrestricted length term.
A constant $Q$ would be $\pm1$, contrary to (5).
Consequently $d_j\deg R\ge\deg T>d_q$, and integrality of $e$ and $\deg R$ gives $\deg R\ge e+1$.

For each conjugate $y$ of $\alpha^j$, irrationality and the nonzero endpoint columns give $U-yV$ full degree and nonzero constant term.
Coprimality precludes a common zero of $U,V$, so these polynomials have disjoint root sets and $V$ is nonzero at every root of $T$.
For $x=\alpha^q$ the image $R(x)$ is a conjugate of $\alpha^j$ and $[\mathbb Q(x):\mathbb Q(R(x))]=d_q/d_j=e$.
Each embedding of the image field extends in exactly $e$ ways to $\mathbb Q(x)$, giving $e$ distinct selected roots above each $y$.
Removing one occurrence of each leaves conjugate multisets whose union counts all roots of $Q$ with multiplicities, including any additional copies of $P_q$.
Each primitive irreducible factor contributes its degree times the absolute height of any one root, including the finite places.
The $d_j$ equal sums therefore total $m(Q)$ and each equals $b$.
This calculation precedes any use of $b=o(X)$ in v1007.
A rational Möbius map taking $x$ to any such $y$ has a coprime jointly primitive integral presentation and a nonzero denominator at $x$.
Its pullback vanishes at $x$, so $P_q\mid T$ and the degree inequality rules it out regardless of the conjugate chosen.

### Source coverage and limits

I found the local source identifications adequate for the uses above.
I used Den09 v1, Section 1, pages 1–2, and Smy08 v2, pages 322–327, at the recorded normalization scope.
The reviewed hashes in R2367 and R2366 match the mathematical prefixes of C345 v1007 and C901 v620 respectively.
The current mathematical prefix of C345 v1006 differs from the digest in R2363.
Its decision records a clarification of the final strict record assertion, consistent with the distinction made in R2363.
I checked the current phase, threshold and presentation arguments against the conclusions used here.
I used the proved input Claims at their stated scopes without independently repeating their entire antecedent chains.

The Ope26u Jacobian input at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` has statement and applicability evidence.
The reported external comparison concerns the final theorem and supplies no separate challenge comparison for that declaration.
The two Witt steps at Ser26 revision `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` rely on the recorded transcription, release correspondence and reported external kernel checks.
The reference traversal supplies no type check.
I used the cited local evidence without compiling formal code or repeating external checks.
The deduction concerns removal of one prescribed copy and supplies no existence assertion for returns on arbitrary shrinking inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1008 context](../../claims/Yin_C_G0345_v1008.md#origin) | I checked that the two reductions concern the same original input. |
| [Finding](#finding) | [C345 v1008 statement](../../claims/Yin_C_G0345_v1008.md#statement) | I checked all three bounds, the quantifiers, the strict record case and both fibre consequences. |
| [Finding](#finding) | [Relative charge](../../claims/Yin_C_G0345_v1008.md#relative) | I checked the sequence argument for (5) with unrestricted degree loss and the four distinct exponents. |
| [Finding](#finding) | [Relation length](../../claims/Yin_C_G0345_v1008.md#length) | I checked the coefficient bound and identified the extra logarithm in removing the cutoff. |
| [Finding](#finding) | [Inverse estimate](../../claims/Yin_C_G0345_v1008.md#inverse) | I checked both threshold cases, the upper bound, the presentation hypotheses and (2). |
| [Finding](#finding) | [Single fibre](../../claims/Yin_C_G0345_v1008.md#fibres) | I checked both lines of (3), the primitive quotient, multiplicities and arbitrary conjugate targets. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1008.md#limits) | I checked the evidence limits and the restriction to removal of one copy. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked positive content, the two endpoint columns and multiplicities of finite inverse images. |
| [Finding](#finding) | [C345 v1006 bounds](../../claims/Yin_C_G0345_v1006.md#statement) | I checked the two minima, degree and length divergence, allowed presentations and the strict record comparison. |
| [Finding](#finding) | [C345 v1006 phase](../../claims/Yin_C_G0345_v1006.md#phase) | I checked the integral degree ratio, the disjoint residue classes and the threshold in (1). |
| [Finding](#finding) | [C345 v1006 blocks](../../claims/Yin_C_G0345_v1006.md#blocks) | I checked the common multiplier and the bound on the number of terms used for the two rows. |
| [Finding](#finding) | [C345 v1006 rotations](../../claims/Yin_C_G0345_v1006.md#rotations) | I checked why complex scalars permit the integral dependence and height estimate (6). |
| [Finding](#finding) | [C345 v1006 presentations](../../claims/Yin_C_G0345_v1006.md#returns) | I checked the cross identity at common zeros and the dependence on fixed list parameters in (2). |
| [Finding](#finding) | [C345 v1006 record scope](../../claims/Yin_C_G0345_v1006.md#limits) | I checked the current strict record qualification against R2363. |
| [Finding](#finding) | [C345 v1007 reduction](../../claims/Yin_C_G0345_v1007.md#statement) | I matched both asymptotic assumptions and the equation on the original root in (1) and (4). |
| [Finding](#finding) | [C345 v1007 fibres](../../claims/Yin_C_G0345_v1007.md#fibres) | I checked the unit and degree inputs and the independence of the height sum in (7) from the small relative cost assumption. |
| [Finding](#finding) | [C345 v1003 bounds](../../claims/Yin_C_G0345_v1003.md#statement) | I checked the primitive normalization, unconditional upper bound and conditional inverse bound in (1). |
| [Finding](#finding) | [C901 v620 gap](../../claims/Yin_C_G0901_v620.md#statement) | I checked the factor bound for the nonzero rational polynomial on four distinct exponents. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm and the leading coefficient in the root formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, powering, conjugacy and finite contributions to absolute height. |
| [Finding](#finding) | [R2363](Yin_R_G2363_v1.md#finding) | I compared the phase and presentation coverage and the strict record qualification with current v1006. |
| [Finding](#finding) | [R2367](Yin_R_G2367_v1.md#finding) | I checked coverage of the original root reduction and the fibre computation in v1007. |
| [Finding](#finding) | [R2366](Yin_R_G2366_v1.md#finding) | I checked the uniformity of the four-term factor result and its source qualifications. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the stated depth of the Jacobian evidence and the scope of the external comparison. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the Witt transcription, export traversal and reported kernel checks. |
