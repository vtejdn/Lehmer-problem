---
author: Yin
---

# Minimum relation length and sampled maxima for reciprocal sums of geometric progressions

## Finding

I found no gap in the statement or proof of (1)–(5) of C943 v2, including both sampling laws at their respective scopes.
The additional irreducibility conclusion follows at the stated scope of ND26.
The comparison with S35 needs the qualification below about the range of its proposed obstruction.
This is an intermediate proof review and makes no Task assessment.

I completed this review for Sheng Yin (Yin) at `2026-12-27T18:51` UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0943_v2.md` with SHA-256 `1727BFC0AD65CBC7E40674F7E96135A15ED7D37AE4830503DB430B215A33EB0E`.
I formed my initial findings from its mathematics, the relevant mathematical passages of the cited inputs and the stated comparison, with assessments and earlier project findings withheld.
For C262 v2 I isolated the cited proof after its intervening assessment history.
I then checked the applicable input decisions, source evidence and fixed findings at the interfaces below.
I used no development dialogue or author defense.
My source checks use the cited local inspections and fixed reviews, with no new reading of original editions, formal verification or repetition of external kernel checks.

### Minimum length in the exponent lattice

By minimality of $I$, setting any one remaining $Z_j$ to one annihilates $A_I$.
Evaluation has kernel $(Z_j-1)$ also for Laurent polynomials, so each nonzero coefficient in the $Y$ expansion is divisible by the product of the $v$ distinct primes.
Expanding in any one of these $Z_j$ leaves coefficients divisible by the other factors and summing to zero.
Two occupied powers are necessary, and iteration from integer length at least one gives $2^v$, including the empty product case.

For each vertex $\pm e_j$ we can perturb an exposing functional to expose a unique exponent of $A_I$ as well, since only finitely many tie hyperplanes must be avoided.
A second decomposition would have to attain both individual maxima for that same functional.
Thus the chosen sums for distinct vertices are distinct, and the lengths of those coefficient products add without cancellation.
For $v<t$ the smallest possible sum of the omitted lengths is $2^{t-v}-1+2(t-v)$.
Multiplying by $2^{v+1}$ gives the claimed bound because the successive ratios of $2^v(2(t-v)-1)$ are $2-4/(2(t-v)-1)$ and decrease.
The smaller endpoint is $2t-1$ for $t\ge4$.
For $v=t$ each of the $2t$ nonzero products retains the full divisibility, giving $2t\,2^t\ge2S_t$.
Specialization can only decrease length, proving (6) in the original ring.

### Power substitutions and arbitrary embeddings

Over the algebraic closure of the coefficient field excluding $Y_2$, the two discriminant factors differ by a nonzero constant.
After clearing $Y_2^{-q}$ each quadratic in $Y_2^q$ has nonzero constant term and discriminant with nonzero $Y_3^{2q}$ coefficient $A_3^2$.
The nonzero simple roots remain simple under the power map in characteristic zero and the two sets are disjoint.
These simple zeros preclude a square in $K$, giving degree two for $x$.

At $Z_1=\omega$ the zeros of $A_1,C_1$ are simple and $B$ is a unit for this valuation.
The recursion starts with linear coefficient $-C_1'(\omega)/B\ne0$ and has multiplier $B$ at every subsequent step.
Thus $K(x)$ lies in $E((u))$ and has orders in $q\mathbb Z$ after $u=v^q$.
The unit part of $x$ has a power series $q$th root over $\overline E$ by the nonzero derivative at its constant root.
The resulting $y$ has order one, so distinct nonzero summands in a relation among $1,y,\ldots,y^{q-1}$ over $K(x)$ have distinct valuations modulo $q$.
This proves the full degree $2q$, including $q=1$.
Every prime dividing $A_1$ in the Laurent coefficient ring is associated to a linear factor in $Z_1$ and misses $B$.
Primitivity in this unique factorization domain excludes a nonunit constant factor, and $C_1\ne0$ allows inversion of $Y_1$.

Dividing the extended rational basis by a common denominator embeds $\Gamma$ in a free lattice where the substitution is precisely the common power just checked.
The quotient by the resulting polynomial stays a domain upon adjoining extra Laurent variables.
Injectivity preserves the distinct terms of any nonunit factor, so irreducibility descends even with torsion in $\Gamma/L$.
If the rational quotient $U/W_t$ has least denominator $d>1$, put $V=dU/W_t$ and take a prime dividing $d$.
Modulo that prime the identity $W_tV=dU$ contradicts the domain property, since primitivity keeps $W_t$ nonzero and minimality of $d$ keeps $V$ nonzero.
Consequently the quotient is integral.
Multiplication by $W_t$ preserves each occupied coset of $L$, and (6) applies separately after translation to $L$.

### Every nontorsion root

At fixed $t$, failure of a common threshold would give a sequence of bad directions and one offending root and shorter relation for each direction.
The finite length bound fixes the coefficient list on a subsequence even with unbounded positive or negative exponents.
On the diagonal subsequence the quotient map $\mathbb Z^{2t+k}\to\Gamma$ kills exactly the eventual relations.
Saturation gives freeness, and finite generation of the kernel makes the evaluation functionals descend simultaneously on a tail.
The first $2t$ coordinates embed $L$ because $\rho(a^{(i)})\to\infty$.
Distinct last exponents stay distinct, so $0<\ell(U)<\Lambda_t$.
Every nonzero quotient vector has a lift whose pairing eventually stays nonzero, giving $\rho(v_i)\to\infty$ by finiteness of bounded boxes.

In that fixed basis the pair $W_t,U$ is fixed and integral.
Absolute irreducibility and the coset bound rule out a common factor over $\mathbb Q$ and hence a common geometric divisor, since a common normalized factor brings its conjugates.
Every component of a nonempty intersection therefore has codimension at least two.
The two evaluations vanish at the same $\alpha_i^{v_i}$, with $\alpha_i$ nonzero algebraic of infinite order.
I accept AAS25, arXiv 2502.10549v2, Théorème 1.2 on p. 2, at the recorded statement and applicability depth.
It bounds the Euclidean norm of a nonzero orthogonal integer vector by a constant for this system, taking the maximum over its possible codimensions.
This bounds the sup norm too and contradicts the preceding limit.
No uniformity over changing systems or irreducibility of the sections enters this argument.
Eventual separation of the finite support gives the matching upper bound.

### Torsion and irreducibility of the section

In (7) the difference $d$ involves the last pair, and the chosen unused pair $j$ contributes a nonzero component of $(d\cdot v)g-(g\cdot v)d$ away from $e_t$.
Here $d\cdot v\ne0$ follows from the unique value one.
Distinct powers of $N$ prevent polynomial cancellation in each determinant and in $h\cdot w(N)$ whenever $h$ has support away from $e_t$ in at least one coordinate.
Vectors supported only at $e_t$ pair with $a$ through $a_t=1$.
Thus the positive directions are primitive and escape every bounded set of relations.

I checked the rational relation bound in C262 v2.
A repeated prime in the relative order gives a degree $p$ extension and separates residue classes modulo $p$, forcing just the normalized zero class by minimality.
This contradicts the relative order.
For squarefree order the degree $p-1$ forces equal class sums, which cannot all vanish by the same minimality argument.
All $p$ classes occur, also for $p=2$.
The proof permits repeated root values, so both chosen partners in the indexed subsums give the required divisibilities with $Q_t$.
Eliminating $n$ gives $h\mid Q_t\Delta_{x,y}(N)$ and hence $h\mid n$ without cancelling any factor modulo $h$.
At $v$ the sum is at least $2S_t-12>0$.
Distinct symmetric exponents give degree $2d_t$, extreme coefficients one and no zero root after shifting.
The differences $2$ and odd $b_t$ give support gcd one.
All roots now fall under the preceding minimum, which also bounds every nonzero integral Laurent multiple.

Only the additional assertion uses ND26, Hexagon 2612.05226v1, Theorem A on p. 2, first assertion over $\mathbb Q$.
The fixed $W_t$ is absolutely irreducible with more than two terms, excluding any geometric torsion factor.
For every nonsingular integral $U$ the character map is $U^\top$, so the embedding result gives exactly one irreducible factor of $(W_t)_U$.
The theorem supplies $a=Ub$ for large $\rho(a)$ and gives one nonunit irreducible after evaluation at $b$ and subsequent torsion removal.
Evaluation composes to $a$ and (7) leaves nothing to remove.
The shift with constant term one admits no nonconstant monomial factor in the ordinary polynomial ring.
Monicity gives the minimal polynomial, and (2) already covers the empty and all nonempty cyclotomic products.

I accept this use at the scope of C345 v1004 (4).
The digests of Ser26 U001 and ND26 U001–U005 match the revisions identified in the fixed findings below.
R2341 checks the assembly given the earlier theorems.
R2337 and R2340 supply the height and orbit estimates, with R2336 covering the closed-disc step in C940 v1.
R2338 and R2339 cover the discriminant, degree and common plane inputs.
I checked this division of the evidence against R2347.
The two-step Witt input in R2334 retains the reported external kernel checks and correspondence of the export to the pinned Ser26 source.
The recorded reference traversal alone supplies no type check.

### Total measure and the choice of direction

With Haar probability the integrable majorant in (8) works for each fixed $0<q<1$.
Its logarithm before taking the power has integral $\log 2$, since $m(1-z)=0$.
The binomial quotient gives $m(D_l)=0$, so both logarithmic parts have integral at most $\log 2$.
On the interval in (9) the denominator is at most $\pi/(16A)<1/(4A)$.
For $l\ge32A$ complete periods occupy at least $1/(32A)$, and the numerator reaches $1/2$ or more on two thirds of each.
This gives strict exceedance of $A$ on measure at least $1/(48A)$.

Subadditivity followed by logarithmic concavity gives the upper bound $q^{-1}\log(2tI_q)$.
For almost every $Z$ the center value of $Y_jW_t$ in $Y_j$ is the conjugate of its nonzero leading coefficient on the circle.
The centered Jensen formula therefore gives the stated lower bound even with boundary zeros.
Logarithmic integrability permits integration in all the remaining phases.
The same conditional mean dominates each $\log|D_{M_j}(Z_j)|$ and hence their maximum.
The negative part of this maximum has integral at most $\log 2$ by comparison with $\log|D_3(Z_t)|$.
For fixed $0<\gamma<1$ the first $\lfloor t/2\rfloor$ lengths eventually exceed $32t^\gamma$ and independence bounds the miss probability by $\exp(-\lfloor t/2\rfloor/(48t^\gamma))=o(1)$.
Dividing by $\log t$ gives liminf at least $\gamma$ and limsup at most $1/q$ before either parameter tends to one.

I accept the full specialization theorem reported in Den09, arXiv 0905.0604v1, Theorem 14, including polynomials with torus zeros.
For fixed $t$ its relation parameter is exactly $\rho(a)$ and positivity allows taking logarithms.
The monomial shift preserves the total measure.
For the continuous tests in (10), extending a nonzero frequency by zeros on the $Y$ coordinates gives eventual vanishing of its specialized mean.
The product kernels have mass one and vanishing mass off every neighborhood of the identity, giving uniform approximation.
There are only $t^2+t$ tests at this $t$.
All their errors and the separate Lawton error can therefore be made at most $1/t$ along (7) together with the algebraic thresholds.
This proves $m(F_t)/\log t\to1$ and fixes the family before any choice of $p,H,\eta,s,r$.

### Windows and independent draws

For $1\le s\le t$ each term occurs at exactly $s$ starts and no term repeats within a window.
The two orientations contribute $2\max(M_j-s+1,0)$ interior starts per index and have the same modulus after removing a monomial.
The probability is at most $3\cdot2^{-j}$ since $S_t\ge2^t$ and $2^{t-j}\ge1$.
At most $s-1$ starts cross each of the $2t$ boundaries, including the wraparound.
Counting a window at several boundaries only enlarges the upper bound, and for $s=1$ the contribution vanishes.

For $q=\min(1,p)/2$ the powers $q$ and $q/p$ are both below one.
Haar preservation for every positive $b_j$ gives a convergent geometric series after raising (11) to $q/p$ and integrating.
The remaining term is at most $(2t^{p+2}/2^{t+1})^{q/p}$, bounded over $t$ for fixed $p$.
Pointwise concavity gives $\mathbb E P_{p,r}^q\le P_p^q$ for every $r\ge1$.
Using $\log^+ x\le x^q/q$ twice gives $C_p=2C_{p,q}/q$ with no uniformity in $p$ required.
For full blocks the combined weight is $M_j/S_t$ and the same proof uses (8) at $l=M_j$ with no crossings.
Each block has zero logarithmic measure, and $2t/\Lambda_t\to0$.

Put $A=\exp(2(H+2))$, choose an integer $J\ge48A\log 2$ and set $s_0=\lceil32A\rceil$.
For $t\ge J$ and $s\ge s_0$, independence gives $\Pr(\max_{j\le J}|D_s(Z_j)|>A)\ge1-\exp(-J/(48A))\ge1/2$.
The product mean is at least $H+2$, so the error in (10) leaves a strict margin above $H$.
Take $t_0\ge\max(J,s_0)$ large enough that $2^{t-J}\ge2t$ and $M_J\ge32A$ thereafter.
For all $s_0\le s\le t$ and $j\le J$ we have $M_j-s+1\ge2^{t-j-1}$ and $S_t\le2^{t+1}$, giving $\pi_j\ge2^{-j-2}$.
The same lower bound holds for the full-block index weight.
Independence of draws and a union bound give miss probability at most $J\exp(-r2^{-J-2})$, at most $\eta$ for $r\ge\lceil2^{J+2}\log(J/\eta)\rceil$.
Covering the indices once ensures pointwise domination at every angle by the same draws.
This proves (5) with thresholds independent of subsequent $t,s,r$, and with $g_{J,*}$ for the varying full lengths.
Only the cyclic law has the asserted fixed length and mean (3).
Markov's inequality and the union bound give the claimed simultaneous probability $1-2\eta$ as a lower bound.

### Scope of the comparison

The cited S35 passage starts with a shortest cyclotomic completion of a shrinking strict record and proposes a test about shortening most rows.
I read the all-laws statement in C943 as a hypothetical extension to every polynomial satisfying the binomial length inequalities.
S35 does not state that extension with the indicated uniform thresholds.
Indeed for a common binomial product $D$ and the prescribed mean one has $\mathbb E\ell(DB)\ge\ell(D\mathbb E B)=s\ell(DF_t)/\Lambda_t\ge s$.
Shortening most rows alone leaves the contribution of the remaining rows uncontrolled.
This qualification affects only the comparison.
The proof of (5) uses the specified windows through $s=t$, and the full-block calculation concerns a separate law.
The constant polynomial $2$ bounds the minimum positive measure among polynomials of degree at most $d$ by $\log 2$ for every $d$.
Since $m(F_t)\sim\log t$, these polynomials eventually exceed that ceiling.
The example supplies no estimate for the best law on shrinking records and no conclusion about the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0943_v2.md#origin) | I checked the division of the two algebraic inputs and the stated purpose of the example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0943_v2.md#statement) | I checked the full family, normalization, ranges, laws and quantifiers in (1)–(5). |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0943_v2.md#length) | I checked the minimal subset, exposed coefficients and both endpoint estimates in (6). |
| [Finding](#finding) | [Power substitutions](../../claims/Yin_C_G0943_v2.md#powers) | I checked the discriminant, the valuation argument for every positive power and primitivity. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0943_v2.md#lattice) | I checked irreducibility under embeddings and the integral decomposition by cosets. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0943_v2.md#transfer) | I checked the uniform threshold for all roots at fixed $t$ and the fixed pair used in AAS25. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0943_v2.md#torsion) | I checked the determinant product, subsums, support, shift and both gcd assertions. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0943_v2.md#factorization) | I checked the optional ND26 application, minimal polynomial and cyclotomic products. |
| [Finding](#finding) | [Measures](../../claims/Yin_C_G0943_v2.md#measures) | I checked (8), (9), the logarithmic parts, Jensen averaging and both limits. |
| [Finding](#finding) | [Choice](../../claims/Yin_C_G0943_v2.md#choice) | I checked Lawton convergence and simultaneous approximation for the entire finite list in (10). |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G0943_v2.md#windows) | I checked cyclic counts, (11), the empirical bound and the full-block weights. |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_G0943_v2.md#maximum) | I checked the constants, order of choices and simultaneous domination for all angles in (5). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0943_v2.md#limits) | I checked the probability intersection and the scope of both comparisons. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#statement) | I checked the first assertion for repeated root values and nonzero rational coefficients. |
| [Finding](#finding) | [C262 v2 order bound](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the cyclotomic degree argument and its use for each selected pair. |
| [Finding](#finding) | [C345 v999](../../claims/Yin_C_G0345_v999.md#cancellation) | I checked the diagonal construction and descent to a fixed free quotient. |
| [Finding](#finding) | [AAS25 fixed system](../literature/AAS25/Yin_U001.md#aas25-u001) | I checked the codimension, direction, infinite order and bounded character in Théorème 1.2. |
| [Finding](#finding) | [AAS25 pair](../literature/AAS25/Yin_U001.md#number-field) | I checked the coprime consequence over the rationals for the fixed pair. |
| [Finding](#finding) | [AAS25 scope](../literature/AAS25/Yin_U001.md#scope) | I used the qualitative statement at the recorded depth for a fixed system. |
| [Finding](#finding) | [Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked the content convention of Lemma III.6.11 for the Laurent coefficient domain. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar normalization, logarithmic integrability, monomial invariance and unit-circle zeros. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with nonzero center and possible boundary zeros. |
| [Finding](#finding) | [Lawton theorem](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I used Theorem 14 for a fixed Laurent polynomial including its possible zeros. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#source) | I checked (4) and its stated acceptance of the first assertion over the rationals. |
| [Finding](#finding) | [ND26 Theorem A](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the matrix convention, threshold, factor list and order of torsion removal. |
| [Finding](#finding) | [ND26 assembly](../literature/ND26/Yin_U005.md#nd26-u005) | I checked the edition and conditional scope of the inspection of §7. |
| [Finding](#finding) | [ND26 inputs](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I matched the earlier results required for the conditional assembly. |
| [Finding](#finding) | [Ser26 transcription](../literature/Ser26/Yin_U001.md#ser26-u001) | I matched the pinned release and the scope of the two-step input. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported external kernel evidence and the correspondence assumption. |
| [Finding](#finding) | [ND26 height](../literature/ND26/Yin_U001.md#nd26-u001) | I matched the field and parameter dependence of the §2 estimate to R2337. |
| [Finding](#finding) | [ND26 ramification](../literature/ND26/Yin_U002.md#nd26-u002) | I checked the stated single-orbit scope and reliance on the closed-disc step. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the application to (3.11) and the limiting radii including zero local error. |
| [Finding](#finding) | [ND26 covers](../literature/ND26/Yin_U003.md#nd26-u003) | I matched the two uses of §4 in §7 to the scope of R2338. |
| [Finding](#finding) | [ND26 geometry](../literature/ND26/Yin_U004.md#nd26-u004) | I matched the inspected unit for §§5–6 to R2339. |
| [Finding](#finding) | [ND26 geometry scope](../literature/ND26/Yin_U004.md#nd26-u004-scope) | I checked the simultaneous plane requirement and limits of the geometric inspection. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the scope of the two-step transcription and the evidence for its formal input. |
| [Finding](#finding) | [R2336 v1](Yin_R_G2336_v1.md#finding) | I checked coverage of the closed-disc replacement at the application in C940. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the scope of (2.1) given the two-step input. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked coverage of Theorem 3.1 with the replacement and its use in §7. |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I checked coverage of (4.4), Theorem 4.1 and the fixed-system input. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I checked coverage of Theorems 5.1 and 6.1 and the common plane application. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I checked the final factorization conclusion and the hypotheses left to the earlier sections. |
| [Finding](#finding) | [R2347 v1](Yin_R_G2347_v1.md#finding) | I checked the composition of the source evidence for C345 v1004 (4). |
| [Finding](#finding) | [R2342 v1](Yin_R_G2342_v1.md#finding) | I compared the prior coverage of the diagonal quotient and fixed-pair exclusion. |
| [Finding](#finding) | [R532 v1](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | I distinguished the earlier self-review of the order bound from my direct check. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the prior degree-record check at the constant competitor only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) and the ceiling from the constant polynomial two. |
| [Finding](#finding) | [S35 sampling](../../strategies/Yin_S_G0035.md#sampling) | I compared the proposed shrinking-record test with the hypothetical all-laws extension. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I identified the cited continuation solely as provenance. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total logarithmic normalization and unrestricted scope solely for comparison. |
