---
author: Yin
---

# Independent review of the arithmetic of separated monomial shifts

## Finding

I found no mathematical gap in [C1007 v2](../../claims/Yin_C_G1007_v2.md#statement) at the source scope described below.
Linear separation suffices for the estimate on $m(D)$.
The uniform gap for individual primitive divisors uses quadratic separation with fixed $s,A$.
The stronger threshold for $D$ uses the gap at $A=1$.

I completed this review for Sheng Yin at 2026-12-30T23:45 UTC as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working candidate with SHA-256 `54DA7EB22BB077E19AE18448061D72C20152110D649C264EB2F4355139E6C7A4`.
The delegation supplied the fixed target, the mathematical questions, Task context and adoption information for earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then compared the selected decisions, earlier findings and local source evidence at the interfaces used here.
I used no development dialogue, author defense or prior verdict on this candidate.

### Descent, integrality and the two ends of the support

In lowest terms both degrees of each $A_i$ are at most $b$.
The product of the $s$ denominators and each numerator times the other $s-1$ denominators therefore have degrees at most $g=sb$.
For any two solutions of (6) the cross differences have degree at most $2g$.
Since $q\ge C_s b>2g$, their shifted supports are disjoint, including their endpoints, so every cross difference is zero.
A zero denominator in (6) forces every block to vanish by the same support argument.
The coefficient matrix over $\mathbb Q$ has the same rank over $\mathbb C$, so the original nonzero solution gives a nonzero rational solution with nonzero denominator.
Its ratios are the original $A_i$.

Removing the common polynomial gcd and scaling the entire tuple to make $D$ primitive integral with positive leading coefficient preserves (6) and the degree bounds.
For each prime power $f^a$ exactly dividing $D$, some $B_i$ is prime to $f$.
The identity $B_i D'=B'_i D$ then forces $f^a\mid D'$ in any other presentation.
Interchanging reduced presentations gives uniqueness by the scalar normalization.
Integrality of $DP$ now gives integrality of each $B_i$ by reading its separate block, including zero coefficients.

For $e=\operatorname{ord}_0 D$, the assumption $P(0)\ne0$ gives $\operatorname{ord}_0(DP)=e$.
Only the block at $n_1=0$ meets degree $e$ or any smaller degree, since $e\le g<q$.
Thus $\operatorname{ord}_0 B_1=e$, and all later shifts supply at least $e$ powers of $z$.
Consequently $D/z^e$ clears the shifted terms while the unshifted $A_i$ may have poles at zero.
At the other end $B_s\ne0$ gives $\deg P=n_s+\deg B_s-\deg D\ge q-g>g$ even when $B_s(0)=0$.

### The circle estimate and the sum over places

C1007 v1 (1) takes $F=P$ and $K=2b$ because the reduced numerator and denominator together have at most $2b$ distinct nonzero finite roots.
The induction permits $C_s>2s$ and has constants depending only on $s$.
This gives $I(A_i/P)\le c_s(1+2b^2/q)=U$ for each index.
Away from finitely many points the integrand in (7) equals $\log|DP|+\log^+|A_i/P|$.
The centered circle formula applies to linear factors with nonzero center value, including boundary roots, and powers of $z$ have modulus one.
Thus common zeros cause no integral error.
The integral dominates $m(B_i)$, and multiplying the linear factor lengths gives $\ell(B_i)\le 2^{\deg B_i}\exp m(B_i)$.
This proves (8) on the original blocks.

For each irreducible $f\mid D$ other than $z$, evaluation at any root $x$ has kernel $(f)$ over $\mathbb Q$.
The largest $i$ with $f\nmid B_i$ exists by the common gcd condition and is the same at every conjugate and place.
All later terms vanish, and $i=1$ would give $B_1(x)=0$.
Division by $x^{n_i}$ gives (9) with $B_i(x)\ne0$, so the product formula applies to this single element.

At a prime above $p$ with ramification index $u$ and residue degree $v$, multiplying the usual local logarithm by $uv$ gives $-\operatorname{ord}_{\mathfrak p}(y)\log\mathrm N\mathfrak p$.
Counting both embeddings of a complex pair gives the archimedean weights.
Thus the sum of $\log^+|x|$ is $d_f h(x)=m(f)$, including the logarithm of the positive leading coefficient from the finite places.
Put $L=\max_j\ell(B_j)$.
When $|x|_w\le1$, direct evaluation costs at most $L$ at infinity and one at finite primes.
When $|x|_w>1$, every earlier term in (9) has exponent loss at least $q$ and evaluation costs at most $g$ powers of $|x|_w$.
The remaining coefficient bound is $sL$ after summing at infinity and one by the ultrametric inequality at finite primes.
Summing gives $(q-g)m(f)\le d_f\log(sL)$.

Gauss's lemma and primitivity give the exact product for $D$ with no content term.
Summing (11) with multiplicities costs $\deg D-e$ on the right, since $m(z)=0$.
Replacing this by $\deg D$ and moving $\deg D\,m(D)$ to the left leaves $q-g-\deg D\ge(1-2s/C_s)q>0$ as coefficient.
The case $D=1$ gives zero on both sides of the first upper bound.
Using $U\le c_s b(1+2/C_s)$ and $\log s+1\le b(\log s+1)$ gives precisely $K_s b^2/q$.
This calculation uses only $q\ge C_s b$.

### Reduced denominators and multiplicities

Every finite coefficient maximum of the integral pair $(B_i,DP)$ is at most one.
The archimedean part of its joint height is (7), even before common division.
Using $b^2/q\le1/A$ in (2) and (7) gives $H_{s,A}$ in (3).
C904 v309 (1)–(3) applies in one variable over $\mathbb Q$ with the identity embedding and with its two embedding counts $a=b=1$ independently of the degree bound here.
The Laurent reduced denominator is associated to $E_i$, so each primitive divisor also satisfies its hypothesis.
If the integral Laurent multiple is $E_i J$, a common monomial shift makes both this multiple and $J$ ordinary polynomials without changing length.
This preserves divisibility even by the power of $z$ in $E_i$.
The bound in C904 v309 (2) depends only on $H_{s,A}$ at these counts.
Its (3) gives the required gap after taking the minimum with $\log 2$.

For every irreducible $f$, cancellation subtracts the smaller of $v_f(B_i)$ and $v_f(D)+v_f(P)$ from the latter, giving (12).
For $f\mid D$ a block with $v_f(B_i)=0$ preserves at least $v_f(D)$ copies in its $E_i$, including for $f=z$.
Shifting the numerator preserves the orders at all nonzero finite points.
For $0<m(P)<\delta_{s,A}$ each nontorsion $f\mid P$ has $0<m(f)\le m(P)$ by the measure-one criterion and the integral quotient.
Hence $f$ divides no $E_i$, forcing $v_f(B_i)\ge v_f(P)+v_f(D)$ for every $i$.
The product with the multiplicities from $P$ is primitive, so its rational divisibility of each integral block gives integral divisibility by Gauss's lemma.
Content of modulus at least two would already cost $\log 2$.
A primitive irreducible $P$ of positive measure in this range would therefore divide every nonzero $B_i$, contrary to the last block degree calculation.

Under (5), $b\ge1$ gives $q\ge C_s b$ and $q\ge b^2$.
The choice $A=1$ fixes $\delta_{s,1}$ before the comparison with $Q_s$.
A nontorsion factor of $D$ would survive in some $E_i$ and have measure at least $\delta_{s,1}$, whereas $m(D)\le K_s/Q_s\le\delta_{s,1}/2$.
The remaining normalized factors are $z$ and cyclotomic polynomials, with their multiplicities.
The comparison uses $m(P)\le1$ and needs no further smallness of $m(P)$.

### Boundary checks and the matrix criterion

For $0\le b<1$ the coefficients are constants read directly from $P$ and $D=1$.
Dilation multiplies the gaps by $r$ and preserves the circle average, so C1007 v1 with degree bound one and $K=0$ gives $I(A_i/P)\le c_s$.
The last nonzero exponent gives positive degree and the divisibility argument still applies.
After deleting zero summands the first exponent must remain because all later shifts exceed the pole orders at zero.
The proof uses the surviving term count when at least two remain.
A single term permits $A_1=P$.

For $1+z^{N-1}$ the unshifted blocks are $z,1$ with $D=z$, and the shifted second term loses its pole at zero.
For the nonintegral example, multiplying the displayed sum by $2z-1$ cancels every intermediate coefficient and leaves $2z^N-2^{1-N}$.
Removing the root $1/2$ leaves $N-1$ roots of modulus $1/2$ and leading coefficient one.
At $x=1/2$ the first cleared coefficient has $2$-adic modulus $2^{N-1}$, exceeding $|x|_2^2$ for $N>3$.
For the example with $R$, the hypothesis $R(1)\ne0$ preserves $D=z-1$ and both ratios reduce to $\pm1/(z^N-1)$.
The geometric sum contributes zero measure, so $R$ can cancel completely while its measure remains in $m(P)$.

For prescribed shifts under the separation hypothesis, row $t$ of the matrix applied to the coefficients of $D_0$ equals $[z^t](PD_0)$.
The range through $d+g$ contains the entire product, with integer indices giving the correct cutoffs even for nonintegral $g$.
Vanishing of the rows is equivalent to support in the union of blocks, and disjointness recovers each block uniquely, with zeros outside the product range.
A nonzero vector gives a nonzero denominator.
Checking nonvanishing of every block and both reduced degrees is sufficient by division in (6).
Cross multiplication as above identifies the ratios for all nonzero vectors, even when the kernel has dimension greater than one.
For example, with $s=2$, $b=1$ and shifts $0,N$ sufficiently separated, $1+z^{N-1}$ admits both $D_0=z$ and $D_0=z^2$ with the same ratios.
For $1+z^{N+2}$ the vector for $D_0=1$ passes the support test but the second ratio $z^2$ fails the degree test.

### Source evidence and scope

The mathematical bodies through their final prose newlines of C1007 v1, C904 v309, C147 v322, C345 v1004 and C933 v35 match the SHA-256 digests in R2983, R2861, R2860, R2347 and R1890 respectively.
I checked the corresponding selected decisions and used the findings only for the indicated interfaces.
The local Smy08, Hay59 and Hun74 passages support the height and measure conventions, the centered formula and primitive products.
I found no missing source input for these uses at the recorded depth.

C904 v309 obtains its individual divisor gap by removing torsion with multiplicities from a bounded length parent and the chosen primitive divisor and applying C345 v1004 (2) to the remainder.
A Laurent unit with primitive integral coefficients has measure zero.
The separate bounds on entire pole classes give no selection of an arbitrary factor within one class.
The gap inherits the first assertion of ND26, Hexagon 2612.05226v1, Theorem A over $\mathbb Q$, with torsion removed after specialization.
The Ser26 two-step input retains the reported external kernel checks and correspondence between the pinned source and the checked export.
The local traversal checks references only.
I used the cited local evidence without re-auditing the external proofs, compiling Lean or repeating any kernel check.

C933 v35 gives attainment at bounded degree by coefficient finiteness up to the ceiling $\log 2$, since each coefficient of index $j$ in degree $d$ is at most $2\binom dj$ in absolute value there.
Strict decreases below that ceiling force full degree, unit leading and constant coefficients up to sign, and irreducibility by additivity and minimality.
On a shrinking sequence the fixed positive $\delta_{s,A}$ excludes (1) on every infinite subsequence with the same $s,A$, even if $b$ varies.
Deriving such representations from the record hypotheses remains open.
This finding covers the intermediate claim only and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1007 v2 statement](../../claims/Yin_C_G1007_v2.md#statement) | I checked all hypotheses, constants, conclusions and separation thresholds in (1)–(5). |
| [Finding](#finding) | [C1007 v2 descent](../../claims/Yin_C_G1007_v2.md#descent) | I checked (6), the rational kernel, uniqueness, integrality and the order at zero. |
| [Finding](#finding) | [C1007 v2 length](../../claims/Yin_C_G1007_v2.md#length) | I checked the circle substitution and the bounds (7) and (8) before cancellation. |
| [Finding](#finding) | [C1007 v2 places](../../claims/Yin_C_G1007_v2.md#places) | I checked the index in (9), all local inequalities, the sums (10)–(11) and both bounds in (2). |
| [Finding](#finding) | [C1007 v2 poles](../../claims/Yin_C_G1007_v2.md#poles) | I checked the original pair height and the Laurent and ordinary divisibility arguments for (3) and (4). |
| [Finding](#finding) | [C1007 v2 factors](../../claims/Yin_C_G1007_v2.md#factors) | I checked (12), all multiplicities, the irreducible case and the threshold (5). |
| [Finding](#finding) | [C1007 v2 limits](../../claims/Yin_C_G1007_v2.md#limits) | I checked the boundary cases, examples, record implication and both directions of the matrix criterion. |
| [Finding](#finding) | [C1007 v2 motivation](../../claims/Yin_C_G1007_v2.md#origin) | I distinguished the origin of the evaluation step from its proof. |
| [Finding](#finding) | [C1007 v1 estimate](../../claims/Yin_C_G1007_v1.md#statement) | I used (1) for the original coefficients and for constants after dilation. |
| [Finding](#finding) | [C1007 v1 induction](../../claims/Yin_C_G1007_v1.md#elimination) | I checked the choice of separation constants and uniformity for fixed term count. |
| [Finding](#finding) | [C1007 v1 decision](../../claims/Yin_C_G1007_v1.md#decision-rational-shifts) | The selected estimate concerns the circle integral for each term. |
| [Finding](#finding) | [C147 v322 places](../../claims/Yin_C_G0147_v322.md#places) | I checked the product formula, local weights and the primitive polynomial case of (3). |
| [Finding](#finding) | [C147 v322 decision](../../claims/Yin_C_G0147_v322.md#decision-relative-pole-height) | I used the adopted normalization only. |
| [Finding](#finding) | [C904 v309 divisor theorem](../../claims/Yin_C_G0904_v309.md#statement) | I checked the original pair and the single identity embedding in (1)–(3). |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#sparse) | I checked divisibility of the sparse denominator after reduction. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked the integer multiple and the bounded length input for arbitrary primitive divisors. |
| [Finding](#finding) | [C904 v309 pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the restriction of the separate estimates to whole classes. |
| [Finding](#finding) | [C904 v309 decision](../../claims/Yin_C_G0904_v309.md#decision-rational-divisors) | I verified the adopted scope of (1)–(3) and the separate order estimates. |
| [Finding](#finding) | [C345 v1004 bounded length](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for the primitive remainder of a divisor after torsion removal. |
| [Finding](#finding) | [C345 v1004 source scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked the precise factorization premise and its verification limits. |
| [Finding](#finding) | [C345 v1004 decision](../../claims/Yin_C_G0345_v1004.md#decision-uniform-divisors-and-binomial-multiples) | I checked the source qualifications retained for the bounded length theorem. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the irreducible minimizers at strict decreases below the ceiling. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I verified the adoption of the strict record argument. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure, absolute height, the leading coefficient and the measure-one criterion. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability for linear factors. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for contents in the integer polynomial ring. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the first assertion of Theorem A over the rationals as used in C345 v1004. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the reported external evidence and the limits of local traversal. |
| [Finding](#finding) | [R2983](Yin_R_G2983_v1.md#finding) | I compared the circle estimate, the constant case and the elimination constants. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I compared the original pair, the integer multiple and the source scope of the individual divisor gap. |
| [Finding](#finding) | [R2860](Yin_R_G2860_v1.md#finding) | I compared the finite weights and the formula for a primitive polynomial. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I compared the positive gap and the assembled external evidence at their recorded scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the bounded degree minimum and the strict decrease argument. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective with the conditional exclusion. |
| [Finding](#finding) | [S71 mechanism](../../strategies/Yin_S_G0071.md#mechanism) | I checked the differential equation motivation only. |
