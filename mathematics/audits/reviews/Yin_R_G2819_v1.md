---
author: Yin
---

# Exact balance and congruence counts for C990 v12

## Finding

At 2026-12-30T06:17 UTC I independently reviewed the entire working [C990 v12](../../claims/Yin_C_G0990_v12.md#statement) for Sheng Yin.
The file had SHA-256 `F753ABB8D178D8437A9B514F89AB3719B452FD74BC63BFC8BB9A94B5C199E2A2`.
I worked in a separate context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical texts of its inputs before consulting the decision and review for v11 or the cited source inspection.
I received no proposer discussion or defense.

I found no mathematical gap in (1)–(7) or in the stated comparison.
At a common admissible number of holes, even a single support supplies enough balanced polynomials for the lower bound in v11 when divisibility is tested modulo each permitted modulus separately.
This rules out a uniform upper bound contradicting that existential count from these tests alone.

### Integral coordinates and parity

The monic polynomial \(W\) gives unique integral remainders of degree below \(D\), and its unit constant term makes multiplication by \(x^a\) invertible over \(\mathbb Z\).
In the resulting basis of consecutive powers, subtracting the first power from every other one gives a basis on which evaluation at one takes the first coordinate.
The \(d\) differences therefore span \(L\) integrally and independently, even if \(P\) has a factor \(X-1\).
This also gives the basis modulo two used to choose the holes.

Reduction of any signed sum modulo \(2A\) gives the unsigned sum, proving necessity of (1).
If the unsigned sum is \(2v\), evaluation gives \(k=2\ell(v)\).
The test \(F(1)=0\) then requires exactly \(k/2\) negative signs.
With their indicators \(b_j\), the class of \(F\) is \(2(v-\sum b_jx^j)\).
Freeness allows cancellation of two from membership in \(2MA\) to give \(v-\sum b_jx^j\in MA\).
Under exact balance this difference lies in \(L\), and \(MA\cap L=ML\) by the splitting with first vector \(1\).
This proves both directions of (6) for every \(M\), including even \(M\).

### Character sum and block estimate

The circle integral detects equality of the integer counts.
In each of the \(d\) remaining coordinates the complete character sum is \(M\) on multiples of \(M\) and zero elsewhere, also for composite \(M\).
The resulting unnormalized expression is \(M^dN(E,M)/2^k\).
The zero character contributes \(\binom{k}{k/2}/2^k\).
For a bit with phase \(s\) the modulus of its average is \(\lvert1+e^{2\pi i s}\rvert/2=f(s)\), so independence gives the stated product bound.

Removing factors outside the disjoint blocks gives an upper bound because every factor lies in \([0,1]\).
Pointwise the product of the \(B\) block values is bounded by the mean of their \(B\)-th powers, as follows by summing the stated logarithm inequality after normalization whenever all values are positive.
For each block the translation of \(u\) preserves arclength for each character.
The differences form a basis, so their character values run through every residue tuple once, with precisely the zero tuple excluded.
Thus the integral of each block power over the characters and the circle equals \(\int_0^1 a_0(S^d-a_0^d)\,du\), proving (7) as an error bound without any independence assumption on the blocks.

For distance \(t\le1/2\), the chord bound \(\sin(\pi t/2)\ge t\) gives \(f\le e^{-2t^2}\).
Two grid points cannot both lie strictly within \(1/(2M)\) of zero on the circle, and equality already gives \(a_r\le\eta\).
If \(a_0\le\eta\) the leading factor supplies the loss.
Otherwise \(S-a_0\le M\eta\), and \(S^d-a_0^d\le d(S-a_0)S^{d-1}\).
Since \(BD\le n\) and \(B\ge100M^2\log(2n)\), we have \(d,M\le n\).
Both bounds are at most \(n^2\eta\exp(n^2\eta)\le 2n^2(2n)^{-50}\le(2n)^{-5}\), proving (2).
For \(M=1\) the nonzero character sum is empty.

### Choices common to the moduli

The correction block represents the entire initially retained sum uniquely modulo two, so deleting its representing subset enforces (1) and \(h\equiv n\bmod 2\).
The untouched suffix has length \(\lceil n/2\rceil\) and supplies at least \(\lfloor n/(2D)\rfloor\) blocks.
The first \(m_0=\lfloor n/2\rfloor-D\) positions recover the original \(t\) holes, giving distinct supports even at the endpoints \(t=0,m_0\).
Choosing the most frequent \(h\) among at most \(D+1\) sizes retains at least \(\binom{m_0}{t}/(D+1)\) of them.
Each contributes at least \(2^{n-h}/(2(n+1)M^d)\) by (2), since the largest binomial probability is at least \(1/(k+1)\) and the error is at most \(1/(2(n+1))\).
This proves (3) with the choice of supports and size independent of \(M\).
For simultaneous tests the unique integral remainder must vanish coefficientwise modulo every modulus, equivalently modulo their least common multiple.
The stated bound applies when that least common multiple is \(2M\) in range.

### The asymptotic comparison

Write \(H=\log(1/\mu)\).
Since \(D\le2d\), the hypothesis gives \(D\log(2n)=o(n\rho^2)\), so \(n\rho^2\to\infty\), \(D=o(n\rho)\) and \(n\ge8D\) eventually.
For each fixed \(C>0\), \(n/(2D)\) divided by \(100C^2\rho^{-2}\log(2n)\) tends to infinity, absorbing the floor uniformly.
Thus \(M\le n\) throughout the range and the losses \(d\log M+D+\log(2(n+1)(D+1))\) are \(o(n\mu)\).
The support at \(t=0\) gives (4).
For fixed \(c>0\), \(t=\lfloor cn\rho\rfloor\) tends to infinity and is \(o(m_0)\), while \(h=t+O(D)=(c+o(1))n\rho=o(n\mu)\).
Each factor in the binomial product is at least \(m_0/t\), and \(\log(m_0/t)=H+\log H-\log(2c)+o(1)\).
This gives a gain of at least \((c-o(1))n\mu\) before the lower order losses in (3), proving (5).

For v11, monicity and the unique exterior root give \(\lambda=\mu\) and \(\nu=0\) with the full logarithmic measure.
Irreducibility and the exterior root imply \(P(1)\ne0\), so an integral multiple \(F=PQ\) with \(F(1)=0\) has \(Q(1)=0\) and is divisible by \(W\).
The positive and negative supports specify the ordered pair uniquely, and summing the local counts over supports counts each polynomial once.
At the size from (4), \(h\le D=o(n\rho)\) and \(hH=o(n\mu)\).
The local lower bound thus exceeds the required \(n\log 2-n\mu+(h/2)H-o(n\mu)\) by \(n\mu+o(n\mu)\).
One such size suffices for the comparison, and v11 leaves its own choice of size unspecified.
The argument leaves open a prescribed support or size, larger joint moduli, additional archimedean constraints and lifting to exact divisibility.
It makes no determination of the unrestricted Lehmer problem.

### Input evidence and limits

I checked the statement and the passage to the existential size in v11 against its selected decision and the independent finding R2815.
The v11 text through the proof with its final newline matches the SHA-256 recorded in R2815 before the assessment was appended.
I used that finding for the underlying v11 proof and its inputs without a new audit of its transitive sources.
The cited MNSZ25 inspection identifies the equal-exponent Hölder product estimate in the second arXiv version, Section 2.4, page 5.
The local inequality above supplies the full step in v12.
I checked the attribution against that inspection without reopening the paper or using its sampling estimates.
I found no unresolved source requirement for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C990 v12 introduction](../../claims/Yin_C_G0990_v12.md#origin) | I checked how exact balance and divisibility in v11 lead to the local tests. |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0990_v12.md#statement) | I checked all hypotheses, parity, (1)–(3), common choices and the least common multiple condition. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0990_v12.md#salem) | I checked (4)–(5) and the scope of the existential comparison. |
| [Finding](#finding) | [Integral bases](../../claims/Yin_C_G0990_v12.md#basis) | I checked the splitting, necessity of parity and equivalence (6) for arbitrary positive moduli. |
| [Finding](#finding) | [Character estimate](../../claims/Yin_C_G0990_v12.md#transform) | I checked the normalization, (7), the grid bounds and the uniform error in (2). |
| [Finding](#finding) | [Unused positions](../../claims/Yin_C_G0990_v12.md#masks) | I checked the correction, injectivity, block supply, common size and count in (3). |
| [Finding](#finding) | [Large lengths](../../claims/Yin_C_G0990_v12.md#limit) | I checked the floors, uniform losses, binomial gain and comparison at the size from (4). |
| [Finding](#finding) | [C990 v11 statement](../../claims/Yin_C_G0990_v11.md#statement) | I checked the ordered count, exact divisibility, specialization and simultaneous inequalities at one size. |
| [Finding](#finding) | [C990 v11 scale](../../claims/Yin_C_G0990_v11.md#scale) | I checked the selection of a summand and the dependence of the lower bound on its hole count. |
| [Finding](#finding) | [C990 v11 decision](../../claims/Yin_C_G0990_v11.md#decision-signs) | I verified the selection of the existential result and its review evidence. |
| [Finding](#finding) | [R2815](Yin_R_G2815_v1.md#finding) | I checked the reviewed v11 text, independent relationship and coverage of the count used for comparison. |
| [Finding](#finding) | [MNSZ25 product estimate](../literature/MNSZ25/Yin_U001.md#iteration) | I checked the recorded use of Hölder on the product of ratios as attribution for the equal-exponent step. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the natural logarithm, leading coefficient, multiplicities and unrestricted scope of the question. |
