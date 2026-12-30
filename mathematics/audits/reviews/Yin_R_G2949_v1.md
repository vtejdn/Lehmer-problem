---
author: Yin
---

# Independent review of cancellation between occupied intervals in C904 v339

## Finding

I found no mathematical gap in (1)–(8) or the stated divisibility consequences under their respective hypotheses.
I completed this intermediate proof review at 2026-12-30T19:21 UTC for Sheng Yin.
I checked the entire working file [C904 v339](../../claims/Yin_C_G0904_v339.md#statement) at SHA-256 `BA44357CE3CB04F52C88F6BEE405852A3694178B31B90A8A5A0FCE0F3EE96488`.
The digest identifies the bytes before any subsequent assessment or edit.

I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment included the target, review questions, research context and notices of earlier adoptions.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant fixed decisions, review passages and bindings, local source inspections and context locators.
I used no development dialogue or author defense.

### Records and normalization

The minimum in C933 v35 includes all integer competitors through degree $d$ and the leading coefficient in the total measure.
The coefficient bound at measure at most $\log 2$ gives finiteness at each bounded degree, so $\mu\to0^+$ forces $d\to\infty$.
Strict decrease excludes a zero root and any factorization with a lower degree positive measure factor.
The nonzero constant coefficient has modulus one once $e^\mu<2$, and the roots are distinct nontorsion units.
Below the strict Smy71 threshold the polynomial is reciprocal with constant term one and inversion pairs its roots without fixed points.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^j)$, the extensions of any embedding of $L$ give equal moduli of $\alpha$.
Thus $\gamma=N_{K/L}\alpha$ satisfies $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease if $L$ is proper.
This verifies the power hypothesis for every $j\ge1$.

I used the halves of C904 v336 with the prescribed representatives and the pure alternating actions transporting inverses in parallel.
The block estimate in C995 v1 gives $b\ge d^{2/3}$ eventually since the number of blocks is $O(\mu^2\log^{36}(8d))$.
The variance is computed in these fixed halves before averaging.
Transitivity and equal extension counts give inclusion probability $n/d$ at each root and hence mean measure $n\mu/d$, even over a larger field containing the coefficients.
The average counts both complex embeddings of a conjugate pair.
A monomial shift preserves circle moduli, translates all intervals and multiplies each part by the same nonvanishing factor at each node.

### The finite inequality with common roots

For arbitrary distinct nonzero algebraic units as in C904 v338 I use $H=I+\mathbb E_\sigma m(D^\sigma)$ for the displayed denominator.
At fixed $t>0$ the regularized boundary logarithm is continuous and its analytic exponential $O_\epsilon$ is zero free in the disk.
As the radius tends to one, the limit of $(|D|^2+t^2|Y|^2)/|O_\epsilon|^2$ is uniform and at most one by the added $\epsilon$.
Cauchy–Schwarz and integration on these circles bound the squared Taylor norm of $(DA+tYZ)/O_\epsilon$ by $\|A\|_2^2+\|Z\|_2^2$ after passage to the limit.
Compression to any indicated row set preserves the contraction and the triangular diagonal $D(0)/O_\epsilon(0)$ stays nonzero.

Put $u=h+r-n\ge\max(h,r)$.
Each component $[a_i,b_i+u-1]$ contains the last $r$ rows starting at $l_i=b_i+h-n\ge a_i$.
The first nonzero part assigns every node to one group, including nodes where the sum vanishes.
If $\deg Z<h$ and $Z$ vanishes on all groups before $i$, then $D$ divides $Y_jZ$ for $j<i$ because $Y_j$ vanishes on each group with index at least $i$.
The quotient, when nonzero, has support in $[a_j,b_j+h-1-n]$ by $D(0)\ne0$ and degree.
Subtracting its full compressed image removes its contribution across every later gap.
Later parts start beyond the current component, and the series $Y_iZ/D$ vanishes before $a_i$.
Consecutive triangular inversion therefore gives its true coefficients throughout this component on the specified kernel.

The polynomial part has degree at most $l_i-1$ when nonzero.
For $l_i\le l<l_i+r$ the remaining coefficient is
$$
-\sum_{\alpha\in S_i}\frac{Y_i(\alpha)Z(\alpha)}{D'(\alpha)}\alpha^{-l-1}.
$$
The row difference vanishes on the earlier evaluation kernel, so only the strictly lower blocks require other coefficients.
The diagonal blocks are independent of $\epsilon$ and $t$.
Choosing $n_i$ final rows in each group and $n$ columns is possible since $r,h\ge n$.
The squared minors factor through the block triangular determinant, with an empty choice of value one for $n_i=0$.
The two Vandermonde volumes divided by the product of derivative moduli leave precisely the inverse of $\prod_{i<j}\prod_{\alpha\in S_i}|D_j(\alpha)|$.
Division of $Y_i$ by all later monic factors supplies this product and leaves the nonzero integral values $Z_i(\alpha)$ on its own group.
Assignments commute with embeddings, the unit powers and $D(0)$ have mean log modulus zero, and absolute norms give the remaining term $B\ge0$.

For fixed $t$, $\log|D|\le p_\epsilon\le p_1$ almost everywhere for $0<\epsilon\le1$.
At circle zeros the lower function has only integrable logarithmic singularities.
Dominated convergence applies to the upper estimate with the same lower product for every $\epsilon$.
The limit is at most $\log\max(|D|,|Y|)+\tfrac12\log(1+t^2)$ almost everywhere.
Factoring out $D$ almost everywhere shows that the first summand has integral mean $H$ after averaging.
The scale cost is $\tfrac M2\log(1+t^2)-n\log t$ with $M\ge u\ge n$.
For $M>n$, $t^2=n/(M-n)$ gives the entropy expression of v338 and $(M-n)\log(M/(M-n))\le n$.
For $M=n$ the cost tends to zero as $t\to\infty$.
This verifies the full finite extension and (3) after dropping $B$.

### Lengths, rounding and the sum over groups

For a nonempty $U$ write $s=|U|$, $v=V(U)$ and $Q$ for its monic polynomial.
At every length $j\ge s$, writing the remainder matrix as $[I_s\ F]$ gives the shift columns in blocks $-FA,A$ with $A$ unit triangular by monicity.
Their Gram determinant is $\det(I+F^*F)=\det(I+FF^*)$, including value one at $j=s$.
This matches C933 v251 for complex embeddings.

Let $q=\lfloor r/r_0\rfloor\ge1$ and let $C$ be multiplication by $X$ modulo $Q^\sigma$.
The $j$th complete block starting with $j=0$ is $C^{jr_0}R_{r_0}$.
Its Gram log determinant is $\log D_{r_0}(Q^\sigma)+2jr_0\log|\sigma Q(0)|$.
The first $s$ columns of $R_{r_0}$ ensure full row rank, and $C$ is invertible.
Concavity on the average of these $q$ positive definite matrices and rescaling give the additional $s\log q$.
The remaining columns add a positive semidefinite matrix, and the term involving the unit $Q(0)$ averages to zero.
This proves (5) for every admissible $r_0$.

For large $v$, $m=\lceil v/(\log v)^2\rceil$ is positive and at most $s$ since $v\le s$ and $s$ is integral.
Monotonicity above $e^2$ and $v\le n$ give $m\le\ell$, so $r_0=s+m\le\min(2s,n+\ell)$.
When $\mathcal L_{s+m}(Q)<v\log v$, the prediction formula in C933 v251 bounds the mean absolute error by $(\log v)^3/2+1\le(\log v)^3$ eventually.
For the prediction density $\rho$ of mean one, $\int\log\rho\,d\nu=2m(Q^\sigma)-\log v_{m-1}\le0$, so monicity gives $\log v_{m-1}\ge0$.
Thus the energy bound applies with both frequency signs and yields (7) of that input.
The complementary determinant range already suffices.

The constants are uniform on the record tail with $\mu\le1$ and the specified block action.
In particular for $L=\log v$ and $k\le J=\lfloor v/L^{40}\rfloor$, the phase estimate uses $k\mu/d\le L^{-40}$ and $\log(2d)/b\ll L^{-20}$ since $v\le d$.
The final pairing costs $O(JL^{33})$ and the harmonic sum is $L-40\log L+O(1)$.
These estimates permit one absolute large variance threshold independently of $s$, the embedding field and the number of groups.
For smaller $v$ take $r_0=s$ and absorb the positive part of $v\log v$ into a constant times $v$, with value zero at $v=0$.
In both ranges $q\ge r/(2r_0)\ge n/(4s)$ and $q\ge1$.
Hence $s\log q\ge v\log(n/s)-v\log4$, giving (4) even for a whole half.

With $h=r=n+\ell$ the dilation length is exactly $n+2\ell$.
For half counts $c_{Bi}=|B\cap S_i|$ one has
$$
v_*-V=\frac2b\sum_B\sum_{i<j}c_{Bi}c_{Bj}\ge0.
$$
Jensen's inequality for $x\log x$ at $x=v_i n/n_i$ with weights $n_i/n$ gives the claimed lower bound $v_*\log v_*$ including zero variances.
The total error is at most $C_0 v_*(1+\log\log(3+v_*))$ with no charge per part.
The derivative of the resulting lower bound at $x$ is
$$
\log x+1-C_0\left(1+\log\log(3+x)+\frac{x}{(3+x)\log(3+x)}\right),
$$
which is eventually positive.
This permits replacement of $v_*$ by $V\to\infty$ even when $v_*/V$ is unbounded.
Using (4) also at $s=n$ gives (1) with the two factors of one half in (3).

Under $V/n\to1$ in this growing regime, $V\log V\sim n\log n$ and the error is $o(n\log n)$.
If $n=o(b)$ and $n\to\infty$, then $n(1-n/b)\le V\le n$ gives both $V/n\to1$ and $V\to\infty$.
Each covering interval contributes at most $\lfloor Cn\rfloor+n+2\ell-1$ indices.
Since $H\ge0$ and $\ell/n\to0$, substitution gives (2) uniformly in $k$.
Bounded $I$ bounds $H$ and the logarithmic term is $O_C(k)$ for $k\ge1$, forcing $k\gg\log n$.
For bounded $k$ the logarithmic term is bounded and $n\mu/d\le\mu$, giving the stated logarithmic lower bound for $I$.

### Division and the full orbit

Put $F=P/D$ for $n>0$.
All original parts vanish on the complementary roots, so monic division gives integral quotients.
For an original part with extreme indices $a_i,b_i$ the quotient has extremes $a_i,b_i-(d-n)$ since $F(0)\ne0$.
Every new translate of length $2d$ therefore lies inside $[a_i,b_i+2d-1]$, including translates from filled interior positions.
Distinct original components remain separated and the new components partition the terms of each quotient even if it splits.
At every selected root $F$ is nonzero and some quotient part is nonzero, so at least one piece of that part remains nonzero.
This argument permits complete cancellation of the sum.

At $h=2d,r=n$ the new dilation has length $2d$ and its size lies between $2d$ and $M'$.
The quotient of the pair equals $Y/P$ almost everywhere, and $I'+n\mu/d\le I'+\mu$.
Both terms on the left of (3) increase weakly with row count.
At length $2d\ge d$, projecting onto the span of fewer preceding evaluation rows can only increase the residual distances.
The internal ordered discriminant sum per selected root loses exactly $X_S$ to the omitted roots.
Thus the comparison before (10) of C904 v331 gives $\mathcal L_{2d}(D)/n\ge d^{-1}\log D_{2d}(P)+X_S=G+2\mu+X_S$.
The complementary product is a nonzero algebraic integer, so $X_S\ge0$, with equality for $S=\Omega$.
Dropping the nonnegative group determinants proves (6) even for bounded $n$ and $V=0$.

The two complete blocks of length $d$ for $P$ already give $G\ge\log2-2\mu>0$ eventually by the calculation of (5).
This suffices for division by $G$.
Using $\log x\le x-1$ at $x=M'/n$ yields $n\log(eM'/n)\le M'$.
Consequently $nG\le3M'(1+I')$ once $\mu\le1$, proving (7).
For $n=d$ the comparison recovers the full orbit bound of v338.
For $n=0$ all original parts are divisible by $P$ directly, with no division by $n$ needed.

In a common normal closure the restriction of each automorphism to the coefficient field determines all conjugated parts and hence the conjugate of $S$.
There are at most $B$ such restrictions even for a nonnormal coefficient field.
For $n>0$ their union is the full orbit by transitivity, giving $d\le Bn$ and $n=d$ for rational coefficients.
Thus (8) excludes $n>0$ eventually in the rational case, and the version with factor $B$ does so even for varying field degrees.
When $Y=PJ$, the integral is that of $\log^+|J^\sigma|$ averaged over embeddings.
The conclusion concerns the individual parts and supplies no gaps in the support of a general multiple.

### Evidence and limits

I found the local source evidence adequate for these uses.
Den09 v1, Section 1, states integrability for nonzero Laurent polynomials, and a circle root of multiplicity $a$ contributes locally $a\log|\theta-\theta_0|+O(1)$.
I checked the additional source conventions below at the interfaces used by the fixed inputs.
I did not reaudit the original publications or the entire upstream chains.
The result is conditional on the specified record regime where invoked.
It gives no existence claim for shrinking records and no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v339 context](../../claims/Yin_C_G0904_v339.md#origin) | I checked the motivation for replacing span by the enlarged support. |
| [Finding](#finding) | [C904 v339 statement](../../claims/Yin_C_G0904_v339.md#statement) | I checked the record tail, nonvanishing hypothesis, averaging, variance range and conclusions (1) and (2). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0904_v339.md#cancellation) | I checked the regularization, preceding kernel, minors and scale in the finite extension and (3). |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0904_v339.md#lengths) | I checked all lengths, the unit average, floors, ceilings and the uniform error in (4) and (5). |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0904_v339.md#sum) | I checked the variance comparison, weighted convexity, eventual monotonicity and both covering consequences. |
| [Finding](#finding) | [Full orbit](../../claims/Yin_C_G0904_v339.md#whole) | I checked division, splitting, complete cancellation, (6)–(8) and the coefficient field argument. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum through each degree, unit and reciprocal properties and the norm descent for powers. |
| [Finding](#finding) | [Block action](../../claims/Yin_C_G0995_v1.md#actions) | I matched the eventual block size and the pure actions on the prescribed representatives and their inverses. |
| [Finding](#finding) | [C904 v336 hypotheses](../../claims/Yin_C_G0904_v336.md#statement) | I matched the halves, selection variance, field average and mean error threshold. |
| [Finding](#finding) | [Phase estimates](../../claims/Yin_C_G0904_v336.md#phases) | I checked the size bounds for the uniform cutoff in terms of the subset variance. |
| [Finding](#finding) | [Energy bound](../../claims/Yin_C_G0904_v336.md#energy) | I checked the pairing error, two frequency signs and absolute error scale on the record tail. |
| [Finding](#finding) | [C933 v251 predictions](../../claims/Yin_C_G0933_v251.md#statement) | I matched the finite complex shift determinant and the prediction error in (1). |
| [Finding](#finding) | [Prediction recursion](../../claims/Yin_C_G0933_v251.md#recursion) | I checked the weighted norm product and zero exclusion for the reversed polynomials. |
| [Finding](#finding) | [Prediction product](../../claims/Yin_C_G0933_v251.md#product) | I checked the energy identity and the mean absolute error used in (7) of that input. |
| [Finding](#finding) | [Short lengths](../../claims/Yin_C_G0933_v251.md#variance) | I checked (7) for every admissible integer length, including vanishing variance fraction. |
| [Finding](#finding) | [C904 v334 blocks](../../claims/Yin_C_G0904_v334.md#blocks) | I checked the log determinant comparison and its extension to blocks longer than the degree. |
| [Finding](#finding) | [C904 v331 conventions](../../claims/Yin_C_G0904_v331.md#statement) | I checked the ascending remainder basis and the normalization of the complementary product. |
| [Finding](#finding) | [Evaluation and shifts](../../claims/Yin_C_G0904_v331.md#hankel) | I checked (9) and the equality of complex shift and remainder determinants. |
| [Finding](#finding) | [Subset comparison](../../claims/Yin_C_G0904_v331.md#subset) | I checked inclusion probabilities, norm signs and the exact comparison before (10) at length twice the degree. |
| [Finding](#finding) | [Extension weights](../../claims/Yin_C_G0904_v313.md#places) | I checked preservation of the embedding average after adjoining coefficients or taking a normal closure. |
| [Finding](#finding) | [C904 v338 finite setting](../../claims/Yin_C_G0904_v338.md#statement) | I checked the original nonvanishing assumption, the grouping, empty groups, row sets and height. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0904_v338.md#compression) | I checked the analytic normalization and contraction after adding a positive constant under the logarithm. |
| [Finding](#finding) | [Final rows](../../claims/Yin_C_G0904_v338.md#first) | I checked triangular inversion on the earlier kernel and independence of the diagonal blocks from the normalization. |
| [Finding](#finding) | [Selected minors](../../claims/Yin_C_G0904_v338.md#minors) | I checked the row choices, Vandermonde factors, unit powers and the product from monic division. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0904_v338.md#scale) | I checked the order of limits and the scalar bound including equal row and node counts. |
| [Finding](#finding) | [Whole denominator](../../claims/Yin_C_G0904_v338.md#record) | I compared the full orbit specialization and the original scope after cancellation. |
| [Finding](#finding) | [C939 v3 volumes](../../claims/Yin_C_G0939_v3.md#graphs) | I checked the squared complex minors in (4) for the compressed matrix. |
| [Finding](#finding) | [C904 v337 comparison](../../claims/Yin_C_G0904_v337.md#statement) | I identified the earlier span and nonvanishing hypotheses as context only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability length, integrability and the root formula in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I matched circle zeros and the centered formula (1.2) in the TIFR electronic edition, pages 1–4. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope of the published 1971 edition, pages 169–175. |
| [Finding](#finding) | [Mil22 action](../literature/Mil22/readme.md#finite-splitting-field) | I checked the conjugate orbit statement in the 2022 book, Remark 3.14 on page 46. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the monic discriminant product in Section 9 with the separate empty product convention. |
| [Finding](#finding) | [Kni14 expansion](../literature/Kni14/readme.md#edition) | I checked the transpose convention with conjugation in the first factor in v3, Theorem 7 and Corollary 8, page 16. |
| [Finding](#finding) | [Sim05 recursion](../literature/Sim05/readme.md#recursion) | I matched degree reversal and the squared norm ratio in the 2005 Bulletin article, pages 435–436. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of strict records and power descent in C933 v35. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I confirmed coverage of the pure lifts in C995 v1. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I compared the shift convention and the exact subset projection and discriminant calculation. |
| [Finding](#finding) | [R2936](Yin_R_G2936_v1.md#finding) | I confirmed coverage of the complex expansion in C939 v3. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I matched the complete power blocks and unit average in C904 v334. |
| [Finding](#finding) | [R2943](Yin_R_G2943_v1.md#finding) | I compared the record tail, variance dependence and uniform constants in C904 v336. |
| [Finding](#finding) | [R2946](Yin_R_G2946_v1.md#finding) | I checked the earlier coverage of C904 v338 under its original nonvanishing assumption. |
| [Finding](#finding) | [R2948](Yin_R_G2948_v1.md#finding) | I confirmed coverage of the prediction identity and full lower bound range in C933 v251. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and the total measure convention to delimit the finding. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#residue-sums) | I identified the application at the original poles as context only. |
