---
author: Yin
---

# Coefficient minors, shift volumes and the positive-measure part of a denominator

## Finding

At 2026-12-31T02:38 UTC I found no mathematical gap in the entire [C1004 v27 candidate](../../claims/Yin_C_G1004_v27.md#statement) for its stated intermediate conclusions.
I checked the working file with SHA-256 `6695F890782BB8F5B956C3E62E6BA07002F4320615D4A9FAA4948A8C1A23AFAF`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed candidate, the research objective, the earlier adoption status and the points to check.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, checking the prime reciprocal argument directly in the candidate.
I then checked the relevant input decisions, the divergence proof following the assessment history in C220, the cited source records and the applicable findings in R3009 and R3001.
I received no development dialogue, defense or earlier review of v27.

### Rank and the two resultant quotients

The top term of $z^nB$ survives because $B\ne0$ and $q<n$, so $b=\deg B=d+e-n\ge0$.
The coefficients of $PD$ through degree $q$ give all of $A$, hence the content of $D$ divides the joint content and is one.
In particular $D/V$ is integral and $V(0)\ne0$.
The $d+e$ rows of $M_r(Y)$ include the $g$ rows from $q$ to $n-1$.
Reversing the row and column indices there gives the difference $(n-1-j)-(r-1-i)=q+w+i-j$ before transposition.
For column $k$ of $M_w(V)$ the full convolution at row $i$ of $H$ picks degree $q+w+i-k$ in $PD$.
These degrees range from $q+1$ to $n-1$, so every entry vanishes.

For $r>0$ the last $r$ columns of $H$ use the coefficients of $A/V$ at $q+i-j$ since $Y-A/V$ has order at least $n$ and $q+r-1<n$.
Negative indices on both sides contribute zero.
In the Sylvester map with $q$ shifts of $V$ and $r$ shifts of $A$, reconstruction from division by $V$ contributes $|a|^q$ from the highest $q$ coefficients.
On each root block of multiplicity $h$ the remainder map for multiplication by $A$ has diagonal $A(x)$ repeated $h$ times.
This gives the absolute resultant even for repeated roots.
Truncated multiplication by $1/V$ on the $q+r$ output coordinates contributes $|V(0)|^{-(q+r)}$ and leaves an identity block of size $q$ above zeros.
The remaining block is the indicated minor, in the order before the row reversal in v24 (8).
It is nonsingular by coprimality, including $q=0$ when the Sylvester determinant has modulus $|A|^r$.
The first $w$ rows of $M_w(V)$ have determinant $V(0)^w$, so the columns span the entire $w$-dimensional kernel over $\mathbb Q$.

In the form $[I_r\ U]$, selecting $s$ columns from $U$ omits $s$ identity columns.
The determinant reduces up to sign to the minor of $U$ on those omitted indices and selected columns.
The complementary rows of the kernel basis with blocks $-U,I_w$ give the same absolute determinant by expansion in the remaining identity rows.
Changing either basis multiplies its entire list by one absolute determinant, and undoing the coordinate permutation preserves complementation.
The last $r$ columns of $H$ and first $w$ rows of $M_w(V)$ therefore fix the ratio as $|\operatorname{Res}(V,A)|/|V(0)|^{q+r+w}$ with $q+r+w=n$.
For each prime the reduction of $V$ is nonzero, and its product with any nonzero polynomial of degree below $w$ is nonzero of degree below $g$.
Thus the matrix $M_w(V)$ has full column rank modulo every prime even after a degree drop.
The gcd of its maximal minors is one, forcing the rational ratio to have denominator one and to equal the positive gcd $R$ of the minors of $H$.

Each root of $V$ satisfies $A(x)=-x^nB(x)\ne0$.
Using $|\prod x|=|V(0)/a|$ with multiplicities gives
$$
\frac{|\operatorname{Res}(V,A)|}{|V(0)|^n}
=|a|^{q-n}\left|\prod B(x)\right|
=\frac{|\operatorname{Res}(V,B)|}{|a|^{g+b}},
\qquad g+b=d+e-q.
$$
This includes constant $B$ and accounts for the full power $|a|^g$ in v20 (20).
For $r=0$ primitivity gives $V=\pm1$, the kernel is the full space and the empty minor and both quotients equal one.

### Gram determinants and the shift length

Cauchy–Binet squares the absolute minor ratio, giving $\det(HH^*)=R^2 V_w(V)^2$.
The selected rows of $M_r(Y)$ restrict the sum to a subset of its squared minors, with all rows present for $q=0$ and $n=d+e$.
This proves both the upper bound and the stated equality case after taking positive square roots.
In the example multiplication cancels degrees one and two and gives $-8k-27kz^3$.
The row $k(9,-6,4)$ has gcd $|k|$ because $9$ and $4$ are coprime.
The two quotients give $8|k|/2^3=27|k|/3^3=|k|$.
The shift Gram determinant is $13^2-6^2=133$, and the squared row norm is $133k^2$.

Reverse orthogonalization in the common coefficient space gives residual lengths $s_0,\ldots,s_{j-1}$ since shifting preserves norms and inner products.
The spans increase with the index, so these distances decrease weakly.
Replacing each inside or boundary factor as in v22 preserves the circle modulus and therefore all shift inner products.
The new constant term has modulus $|a|\prod_{|x|>1}|x|=\exp m(V)$, and each later shift has constant term zero.
The residual lengths are consequently at least $\exp m(V)$, including at circle roots.
Thus the increments of $J_j$ are nonnegative and nonincreasing.
Partial sums for $d\le w$ and averages for $d>w$ give (8), and taking logarithms of (2) gives $J_w(V)\le E_V$.

I checked the use of v22 (5) with the original degree $d$, the same total measure and the half logarithm of the Gram determinant.
Here $A(0)=P(0)D(0)\ne0$, the integral agreement holds, and both coprimality and joint primitivity are available.
In v22 removing $G=\gcd(P,A)$ including content preserves $V$ in the divided product because $D$ is primitive and coprime to $A$ over $\mathbb Q$.
Since $G(0)\ne0$ and $G$ divides $z^nB$, its primitive part divides $B$ over $\mathbb Q$ and its content divides the content of $B$.
Gauss's lemma therefore gives $B/G\in\mathbb Z[z]$.
The divided product still has degree between $n$ and $2d$ because $B/G$ is nonzero and $\deg D\le d$.
The new gap is at least $n-q\ge\delta d/2$.
These bounds allow the same smoothing and $d$ shifts, with the input cost $m(P)$ retained on restoring the estimate.
The earlier v20 (3) assumes primitive irreducible $P$ with $m(P)\le1$.
In v22 the bound on $m(V)$ in (16) costs a multiple of $(t+r/d)T$ in the notation of v27, so choosing $t$ small and then the degree cutoff small absorbs that term uniformly in $V$.
I relied on the adopted v22 estimate and the recorded checks of its analytic inputs at this scope.
The bodies of v22 and v20 before their assessment histories, with LF endings and one final newline, reproduce the respective SHA-256 values in [R3009](Yin_R_G3009_v1.md#finding) and [R3001](Yin_R_G3001_v1.md#finding).

Taking $c_\delta$ to be the minimum of the cutoff in v22 and $\delta/4$ gives $w=n-q-r\ge\delta d/2>0$ for every factor, so (8) costs at most $2/\delta$ in (3).
Factoring $D$ over $\mathbb Q$ and taking primitive integral representatives leaves a scalar of modulus one by the content formula.
Additivity and nonnegativity on integral factors give $m(D/D^\circ)=0$ when all positive-measure factors retain their multiplicities.
Under (4) one has $0\le J_w(D^\circ)\le E_{D^\circ}=O(d)$, so bounded $m(P)$ gives bounded $T$.
On any sequence in the stated degree regime with $m(P)=O(1)$, $T\to\infty$ and $m(D/V)=o(T)$, the quotient $(1+m(P)+m(D/V))/T$ tends to zero.
Dividing (3) by $T$ leaves a positive lower bound depending only on $\delta$ for $J_w(V)/(dT)$ and hence for $E_V/(dT)$.

### Cyclotomic example and scope

For $N>1$, cyclotomic factorization gives $PD=1-z^N$, $d=\varphi(N)$ and $|P(0)|=|D(0)|=1$.
Multiplication of the second agreement by $D$ makes $\widetilde D-D\widetilde A$ divisible by $z^N$.
The strict degree bound forces equality to zero, coprimality forces $\widetilde A$ constant and joint primitivity gives simultaneous sign.
Thus the example uses the reduced pair.
Here $r=N-d$, $w=d$, $R=1$ and the full row interval gives $V_d(D)=V_{N-d}(P)$.

The geometric sum for two distinct primitive roots vanishes and each row has squared norm $N$, giving $\det(WW^*)=N^d$.
The first $d$ columns have squared determinant modulus $|\operatorname{disc}P|$ by the ordinary Vandermonde formula for the $d$ distinct roots of the monic polynomial.
The last $N-d$ rows of $M_{N-d}(P)$ have determinant one, and its columns vanish under evaluation and exhaust the kernel by dimension.
The complementary minor argument works over $\mathbb C$ with $N$ columns, including when $N\ne2d$.
Conjugation in the Gram product gives $N^d=|\operatorname{disc}P|V_{N-d}(P)^2$.
The discriminant formula cancels $N^d$, and $m(D)=0$ leaves the factor $1/2$ on passing from the squared volume to $J_d(D)$.

At $N=15$ I used ascending coefficients $(1,-1,0,1,-1,1,0,-1,1)$ for $P$ and $(1,1,1,0,0,-1,-1,-1)$ for $D$.
I verified their product and checked all $\binom{15}{7}=6435$ complementary pairs by exact integer elimination.
The absolute minors agreed in every pair, with gcd one, and each Gram determinant and the sum of squares gave $2025=3^4 5^2$.
I also checked all three pairs for the first example at $k=1$.
These finite computations check the arithmetic of the examples.

The finite Euler products dominate the corresponding harmonic sums, and $-\log(1-1/p)\le2/p$ proves divergence of the reciprocal prime sum.
Removing the finitely many primes through $x$ preserves divergence.
The final selected prime adds less than $1/x$, so the reciprocal sum tends to zero and the squarefree product $N>x$ has $d/N\to1$ by the totient product formula.
Consequently $(N-d)/d\to0$, while $\log p>\log x$ and $1/(p-1)\ge1/p$ give $J_d(D)/d\ge\sqrt{\log x}/2$.
This refutes the proposed linear bound for the entire denominator in the stated regime.
All roots here lie on the circle, so $T=1$, $D^\circ=1$ and $E_{D^\circ}=0$ by the empty determinant convention.
The bound (4) for the positive-measure part, boundedness of the general denominator measure and existence of suitable approximations on shrinking records remain open.
This finding makes no Task determination.

### Source evidence

I found the cited local evidence sufficient for the uses above.
Den09 and JT26 give the conventions with the leading coefficient and all multiplicities.
I accept Kni14 (1) with conjugation in the adjoint case, Hun74 Lemma III.6.11 over $\mathbb Z$ and Mat96 Lemma 4 with all multiplicities one.
I accept the cyclotomic statements in Bel17 at their recorded scope.
The integral power basis identifies the absolute field discriminant with the polynomial discriminant, and U001 records the corrected attribution for that basis.
I used the local inspections at statement and applicability depth, without a fresh inspection of the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v27 context](../../claims/Yin_C_G1004_v27.md#origin) | I distinguished the stated motivation and provenance from the mathematical inputs. |
| [Finding](#finding) | [v27 statement](../../claims/Yin_C_G1004_v27.md#statement) | I checked all hypotheses, (1) through (5), the factor quantifiers and the sequence conclusions. |
| [Finding](#finding) | [v27 coefficient interval](../../claims/Yin_C_G1004_v27.md#kernel) | I checked the reversed restriction, convolution indices, Sylvester corner and kernel dimension. |
| [Finding](#finding) | [v27 maximal minors](../../claims/Yin_C_G1004_v27.md#minors) | I checked complementary minors, reduction at every prime, both resultant powers, the Gram comparison and the example with arbitrary nonzero integral $k$. |
| [Finding](#finding) | [v27 shift lengths](../../claims/Yin_C_G1004_v27.md#lengths) | I checked reflection, residual lengths, (8), the uniform cutoff and the consequences for the selected factors. |
| [Finding](#finding) | [v27 primitive roots](../../claims/Yin_C_G1004_v27.md#orbit) | I checked reduced uniqueness, the evaluation kernel, the discriminant quotient and the arithmetic at order 15. |
| [Finding](#finding) | [v27 primes](../../claims/Yin_C_G1004_v27.md#primes) | I checked termination, overshoot, the relative degree and the lower bound per shift. |
| [Finding](#finding) | [v27 scope](../../claims/Yin_C_G1004_v27.md#scope) | I checked exactly which uniform estimate the zero-measure family contradicts. |
| [Finding](#finding) | [C1004 v24 Sylvester map](../../claims/Yin_C_G1004_v24.md#places) | I checked the leading coefficient in reconstruction and the multiplicities in the remainder determinant. |
| [Finding](#finding) | [C1004 v24 corner](../../claims/Yin_C_G1004_v24.md#corner) | I checked (8) with numerator $A$ and degrees $q$ and $r$ before reversing the rows. |
| [Finding](#finding) | [C345 v929 minors](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the full row rank argument and the common change of basis factors. |
| [Finding](#finding) | [C1004 v20 evaluation](../../claims/Yin_C_G1004_v20.md#places) | I compared the product in (20) with the exact gcd times the leading coefficient power. |
| [Finding](#finding) | [C1004 v20 hypotheses](../../claims/Yin_C_G1004_v20.md#statement) | I checked the restrictions in (3) and the separate initial block estimate used by v22. |
| [Finding](#finding) | [C1004 v22 reflection](../../claims/Yin_C_G1004_v22.md#tail) | I checked equality of shift Gram matrices and the constant term after reflection. |
| [Finding](#finding) | [C1004 v22 measure estimate](../../claims/Yin_C_G1004_v22.md#statement) | I checked every hypothesis and the measure cost in (5) for arbitrary integral input. |
| [Finding](#finding) | [C1004 v22 argument](../../claims/Yin_C_G1004_v22.md#volume) | I checked preservation of the divisor, the original degree parameter and uniform absorption in (15) and (16). |
| [Finding](#finding) | [C345 v983 volumes](../../claims/Yin_C_G0345_v983.md#statement) | I checked the ascending coefficient columns and the square root convention. |
| [Finding](#finding) | [C345 v983 evaluation](../../claims/Yin_C_G0345_v983.md#roots) | I checked the adaptation of the determinant argument in (9) to $N$ columns. |
| [Finding](#finding) | [C220 v1 divergence](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | I checked the elementary Euler product argument used to select the primes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, the scalar term and roots on the circle. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient exponent and the product over roots in Section 2. |
| [Finding](#finding) | [Kni14 v3](../literature/Kni14/readme.md#edition) | I checked identity (1) on page 1 with the transpose and adjoint conventions for the squared minors. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for primitive products over the integers. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization, degree, integrality, irreducibility and the integral power basis on pages 3 and 6–7. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I checked the absolute discriminant on pages 6–7 with the exponent for each distinct prime divisor. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the ordinary Vandermonde specialization of Lemma 4 on page 417. |
| [Finding](#finding) | [R3009 evidence](Yin_R_G3009_v1.md#finding) | I verified the v22 body digest and the coverage of (5) after removing the full gcd. |
| [Finding](#finding) | [R3001 evidence](Yin_R_G3001_v1.md#finding) | I verified the v20 body digest and the recorded coverage of the initial block, evaluations and transport used in v22. |
