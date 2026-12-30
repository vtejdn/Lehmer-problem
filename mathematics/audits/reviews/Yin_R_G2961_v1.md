---
author: Yin
---

# Independent review of integral Taylor completions and joint height in C904 v343

## Finding

I found no gap in the finite comparison, the two completion criteria or the signed period estimates of C904 v343.
The record equivalence leaves the existence of completions of bounded normalized cost open.
This finding covers the entire intermediate Claim and gives no Task verdict.

I completed this review for Sheng Yin at 2026-12-30T21:18 UTC as a separately delegated agent in a fresh context with no role in proof development.
I checked the working file [Yin_C_G0904_v343.md](../../claims/Yin_C_G0904_v343.md#statement) with SHA-256 `8C6EDFDB574FAD61B8245C48F648ACEFABD3695641E69CC8689D7FD3B6540DFC`.
The assignment supplied the research scope and the status of earlier batches.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and retained source evidence at the interfaces below.
I used the accepted project estimates at their fixed scopes without repeating their full upstream proofs.

### Normalizations and the upper bound

Monicity makes the finite maximum of the integral pair one at every prime.
Both complex embeddings in each conjugate pair count, and each embedding occurs with equal multiplicity on extension.
The mean of \(\log|D^\sigma(0)|\) is zero by the unit norm, even though its individual terms can have either sign.
The resultant is a nonzero algebraic integer, so \(\rho\) is its log absolute norm divided by the field degree and is nonnegative.
Factoring out \(D^\sigma\) almost everywhere gives (1), including logarithmically integrable singularities at circle roots.
The ratio of the Euclidean norm to the maximum norm lies in \([1,\sqrt 2]\).

At one embedding triangular multiplication is multiplication in \(\mathbb C[X]/(X^N)\).
The determinant of \(L_N(D)\) is \(D(0)^N\), giving (11) even if \(A\) is singular.
Factoring out the initial power \(X^v\) gives rank \((N-v)_+\), including \(v\ge N\).
Each chosen set of identity rows in the graph leaves its complementary columns for a minor of \(A\).
Conjugating the first factor in the Gram product gives each squared modulus once in (12), including the empty minor.
Restriction discards terms and ordinary transpose permutes them.

For the normalization in C904 v338 the continuous positive boundary norm gives a zero-free exponential with value \(e^{h_2}\) at zero.
On radii tending to one the ratio \((|D|^2+|Y|^2)/|O|^2\) converges uniformly to one.
The integrated squared output is a sum of squared Taylor coefficients weighted by \(r^{2j}\) at index \(j\) on radius \(r\), so the radial Cauchy–Schwarz bound passes to the whole coefficient norm.
On the first \(N\) indices the triangular quotient is exact even when \(Y(0)=0\).
The row contraction therefore gives \(q(A)+N\log|D(0)|\le Nh_2\), with the constant term removed only upon averaging.

### The complementary rows and the lengths

For \(p=N-n-\ell\ge0\), the first \(p\) columns have last possible indices \(p+n-1\) and \(p+\ell-1\) in the two parts.
Thus the last \(\ell\) rows of the first part and last \(n\) of the second vanish on those columns.
They are distinct rows even when their numerical indices within the parts agree.
In the remaining columns \(p+c\), reversing both orders gives the rows \(Y_{c-j}\) for \(0\le j<n\) followed by \(D_{c-i}\) for \(0\le i<\ell\).
The two reversal signs multiply to one.
After transposition the monic output basis has determinant one and the \(D\) columns give the last coordinate vectors.
The upper left block acts by multiplication by \(Y\) on \(\mathbb C[X]/(D)\), whose eigenvalues are exactly the \(Y(\alpha)\).
This gives the signed determinant in the order \(\operatorname{Res}(D,Y)\), allowing \(\deg Y<\ell\) and also \(\ell=0\).

For any set \(I\) of \(p\) further rows disjoint from the fixed rows, the resulting maximal minor has modulus \(|\det E|\,|\det W_I|\), where \(W_I\) uses the first \(p\) columns on \(I\).
If \(I\) meets a fixed row, then \(\det W_I=0\).
Consequently (13) keeps the entire Gram determinant of the first \(p\) columns with no double counting, also for the empty choice at \(p=0\).
These columns contain full shifts, so subtracting earlier columns varies exactly the lower coefficients of a monic polynomial \(B\).
Orthogonality of monomials and concavity of the logarithm give squared distance at least \(e^{2m(B)+2h_2}\ge e^{2h_2}\).
Combining with (11) gives the lower bound in (2).
For \(N=2\ell+n\) the surviving length is \(p=\ell\) and \(N/\ell\le3\) when \(\ell\ge n\).
This gives (3) with the full \(\rho\) subtraction.
For fixed data the two bounds divided by \(N\) tend to \(H_2\).

### Integral diagonals and centering

The constant unit makes the coefficients of \(R/D\) integral by recursion.
Monic division allows exactly one independent addition at each index from zero through \(\ell-n\) when \(\ell\ge n\), including choices invisible at short lengths.
Below degree \(n\) only the admissible remainder itself can occur.
Expanding the proper fractions gives the minus sign and exponent \(-j-1\) in (4).
The rectangle starts at coefficient index \(t-h+1\ge\ell-n+1\) and ends at most at \(N-1\).
In (14) the right evaluation is surjective, the middle diagonal invertible and the left transpose injective.
Individual zero entries do not decrease this rank.
For \(t=2\ell,\ r=n,\ h=\ell+n\) both endpoint constraints are equalities.
With the excluded choice \(Y=D=X^2-4X+1\) the tail vanishes and \(Q_6/2=3\log 2/2<\log(2+\sqrt 3)\), confirming the cancellation test.

The inverse of \(X\) modulo \(P\) is integral since \(P(0)=1\).
Every monomial remainder gives resultant of modulus one and \(F=X^{-s}Y=1+PJ\) integral Laurent.
Clearing negative powers of any such \(F\) gives the converse with an allowed degree bound.
A shift preserves all local height terms.
A positive shift \(v<N\) leaves the matrix of length \(N-v\) after deleting the initial zero rows and final zero columns.
Thus (3) on the actual shifted polynomial gives (6) by infima.

For \(L=X^gJ\) the quotient \(U=(L-XL^\iota)/(1-X)\) is integral by division after clearing powers and satisfies \(U^\iota=U\).
Choose \(u\ge0\) so that \(U\) has support in \([-u,u]\).
The actual numerator is \(Y_c=X^{g+u}V=X^{g+u}+PX^uU\).
It has degree at most \(2(g+u)\), and \(X^uU\) supplies the symmetric additions even when some end coefficients vanish.
The Taylor diagonals include the shifted coefficients of \(1/P\), so symmetry is required only of the additions.
At every embedding inversion preserves arclength and \(|P|\) on the circle.
The factor \(2/|1-X|\) in the estimate for \(V/P\) is at least one with mean logarithm \(\log2\).
Consequently \(T(Y_c,P)=T(V,P)\le2T(F,P)-\mu+\log2\).
Using (3) at \(\ell=2(g+u)\) bounds the restricted infimum above by \(3(2B(P)-\mu+\tfrac32\log2)\) and inclusion bounds it below by \(C(P)\).
This proves the family assertion without attainment of either infimum or a choice varying by embedding.

### The record quantifiers

At every embedding the monomial values persist on the complete rational orbit, and irreducibility with \(\mu>0\) rules out torsion.
In C904 v309 (7) the positive pole class is \(P_1=P\) with exponent one and height ceiling \(A=Q_{2\ell+d}/\ell\).
Taking logarithms gives \(36A\ge\log(1/\mu)+3\log(1+A)-O(1)\).
Dropping the nonnegative term first and reinserting the resulting bound gives (16) uniformly in the field, shift and length.

In (13) the first \(d\) full \(P\) shifts fit in length \(2d\).
Keeping just the first \(2d\) rows of the \(P\) part in their Gram expansion and then bounding each remaining squared distance by \(e^{2\mu}\) from below gives
\[
 Q_{2\ell+d}\ge\tfrac12\log D_{2d}(P)+(\ell-d)\mu
             =\ell\mu+\tfrac d2G .
\]
This matches C933 v226 (3), where \(G\gg k\) and \(k\sim(2/\mu)^{1/3}\), and gives the stated necessary length for bounded \(A\).

The coefficient bound at total multiplicative measure at most two gives attainment through every degree, including the constant competitor two.
Failure of the unrestricted gap forces infinitely many strict decreases to zero.
At a strict decrease below \(\log2\), removing a zero root would contradict minimality through the preceding degree.
The absolute leading and constant coefficients are then positive integers bounded by the multiplicative measure, hence both equal one.
A proper factorization would give a lower-degree integer factor of positive measure at most \(\mu\) by additivity.
After monic normalization Smyth's threshold gives reciprocity eventually, and inverse pairing gives even degree and constant term one.
For any positive integer power, equal moduli over each embedding of the power field make the relative norm a unit of positive total measure at most \(\mu\).
A proper degree drop would therefore violate strictness even at equality.
These facts justify the record hypotheses in (17).
On a shrinking sequence (16) rules out a bounded choice on every infinite subsequence, even with a sequence-dependent bound.
A positive gap makes both subsequence assertions vacuous, and (7) is a subfamily of (5).
This verifies both directions of the equivalence.

### All fixed signs and the trial polynomial

The finite unit groups give a common period modulo \(a\).
The evaluation \(Y(\beta)=\beta^s\epsilon_\beta(\beta^M-1)P'(\beta)/a\) never vanishes.
The product of the divided binomials is a nonzero rational algebraic integer and \(\prod_\beta|P'(\beta)|=|\operatorname{disc}P|\).
The shift and signs contribute modulus one to the product at every embedding.
This proves the exact \(\rho\) and its lower bound for arbitrary sign assignments.
At \(s=0\) division by the binomial gives residues \(\epsilon_\beta/a\).
Both the binomial and its reciprocal have integrated positive logarithm at most \(\log 2\) since the binomial has measure zero and modulus at most two.
The comparison after (10) survives any cancellations at roots of unity.

For each indicated square the two evaluation determinants together contribute \(|\operatorname{disc}P|\), giving \(\log|\det B_t|=\rho\).
Ordinary transposition reverses \(j-i\), and relabeling by inversion replaces \(w_\beta\) by \(w_{\beta^{-1}}\) with the signs transported by the embedding.
The binomial contributes \(-\beta^{-M}\) to the ratio and the shifts contribute \(\beta^{2t+2-2s}\).
The determinant polynomial in \(z\) has nonzero constant term.
Repeated factors, zeros on the circle and exponent zero all allow Jensen's formula.
Inversion of the orbit gives the mean \(\rho+|2t+2-2s-M|\mu\) for either sign of the exponent.
The two Gram volumes in the product bound are each \(e^{q(B_t)}\) on the circle.
The endpoint exponents are \(3\ell+2-2s-M\) plus or minus \(\ell\).
Taking the maximum of the separate bounds requires no disjointness of minors or independence of signs.
This gives (9), and the endpoint \(t=\ell\) gives (19) at \(s=0\).
With bounded original height, (2) and \(N\le3\ell\) then give \(M\mu=O(\ell)\) on shrinking records.
Clearing a Laurent correction retains the shift in (9).

In (20) the coefficient at index \(i<M\) changes by \((t_{M-1-i}-e_{M-1-i})/a\), integral in one common field.
The degree bound \(d+M-1\) includes \(M=1\).
The singleton scale \(d/a\) gives weight \(1/d\) per root in C904 v331 (4) at each embedding.
The circle bound costs \(\tfrac{17}2\log2+\tfrac12\) beyond \(\log^+(d/a)\).
The binomial, addition and Euclidean comparison contribute another \((1+1+\tfrac12)\log2\), yielding (21).
Concavity applied to \(1+|E^\sigma|^2\) and orthogonality give exactly the stated sum of squared representatives.
For all positive signs the power sums and the integral remainder are rational by symmetry, and the representatives give the bound \(M/4\) on that sum after division by \(a^2\).
For \(a=2\) changing signs preserves the congruences, with the mixed numerator allowed over the number field.
General mixed signs retain the simultaneous congruence cost.
The prescribed values in this test contain the derivative and the period, so the construction supplies no bounded monomial completion.

### Source scope

I found adequate identification and support for the invoked source statements and conventions in the retained inspections.
I used Den09 for total measure, excluding its disputed normalized height sentence, and Hay59 (1.2) after removing any power at zero.
I used the monic product convention of JT26, the difference product of Smy08 and the transpose convention of Kni14 with the conjugation in the Gram expansion.
I also checked the strict Smy71 threshold used through C933 v35.
I did not reinspect original source proofs or conduct a full-chain completion audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v343 statement](../../claims/Yin_C_G0904_v343.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1) through (10). |
| [Finding](#finding) | [Graph volumes](../../claims/Yin_C_G0904_v343.md#graph) | I checked triangular rank, the constant term and the complex minors in (11) and (12). |
| [Finding](#finding) | [Initial sections](../../claims/Yin_C_G0904_v343.md#upper) | I checked the analytic contraction and determinant for every positive length. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0904_v343.md#complement) | I checked the row ranges, determinant sign, zeros, Gram expansion and distance bound in (13). |
| [Finding](#finding) | [Prescribed entries](../../claims/Yin_C_G0904_v343.md#tail) | I checked the integral bijection, (14), the endpoints and cancellation example. |
| [Finding](#finding) | [Centered choices](../../claims/Yin_C_G0904_v343.md#shift) | I checked both shift directions, the symmetric additions and (15) for the actual completion. |
| [Finding](#finding) | [Record test](../../claims/Yin_C_G0904_v343.md#records) | I checked (16), (17), the necessary lengths and all three assertions with the stated subsequence quantifiers. |
| [Finding](#finding) | [Fixed signs](../../claims/Yin_C_G0904_v343.md#signs) | I checked the period, residues, heights, transposition, zero factors and both endpoints in (18) and (19). |
| [Finding](#finding) | [Trial polynomial](../../claims/Yin_C_G0904_v343.md#trial) | I checked (20), (21), the constants and all representative choices. |
| [Finding](#finding) | [Remaining bound](../../claims/Yin_C_G0904_v343.md#limits) | I checked the distinction between the two prescriptions and the scope of the open upper bound. |
| [Finding](#finding) | [C904 v343 context](../../claims/Yin_C_G0904_v343.md#origin) | I identified the motivating signed sums and the scope of the intermediate comparison. |
| [Finding](#finding) | [C904 v313 heights](../../claims/Yin_C_G0904_v313.md#places) | I checked the field convention and (7) for a monic integral denominator. |
| [Finding](#finding) | [C939 v3 graphs](../../claims/Yin_C_G0939_v3.md#graphs) | I checked (4) for complex rectangular matrices including the empty minor. |
| [Finding](#finding) | [C904 v338 compression](../../claims/Yin_C_G0904_v338.md#compression) | I used the normalization at scale one on a consecutive initial section. |
| [Finding](#finding) | [C904 v338 coefficients](../../claims/Yin_C_G0904_v338.md#first) | I checked the simple fraction expansion in (5) for the proper remainder. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I matched the pair height and the nonnegative ceiling in one variable. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I applied (7) with the full simple pole class and exponent one. |
| [Finding](#finding) | [C904 v309 orbit](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the absolute constant and (10) with cyclotomic cofactor one. |
| [Finding](#finding) | [C933 v226 data](../../claims/Yin_C_G0933_v226.md#statement) | I matched the monic irreducible polynomial and the total logarithmic measure. |
| [Finding](#finding) | [C933 v226 records](../../claims/Yin_C_G0933_v226.md#records) | I used only the lower bound for the normalized determinant in (3). |
| [Finding](#finding) | [C933 v226 lengths](../../claims/Yin_C_G0933_v226.md#lengths) | I located the use of the bound for \(G\) at length twice the degree. |
| [Finding](#finding) | [C933 v35 reduction](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decrease, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C904 v312 lift](../../claims/Yin_C_G0904_v312.md#statement) | I matched (4) and (5) at zero translations. |
| [Finding](#finding) | [C904 v312 period](../../claims/Yin_C_G0904_v312.md#period) | I checked the lift with modulus \(a\) and the omission of the auxiliary factor of measure zero. |
| [Finding](#finding) | [C904 v331 evaluation](../../claims/Yin_C_G0904_v331.md#hankel) | I checked the square Vandermonde specialization of (9). |
| [Finding](#finding) | [C904 v331 groups](../../claims/Yin_C_G0904_v331.md#statement) | I checked the scale and total weight for (4) and (5). |
| [Finding](#finding) | [C904 v331 circle](../../claims/Yin_C_G0904_v331.md#circle) | I checked the singleton estimate including poles on the boundary. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv 0905.0604v1 for the Laurent integral and total root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) in the TIFR electronic edition, Part I, Section 1.2, for a nonzero center value and possible boundary zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the Section 2 convention of arXiv 2610.33631v1 for a monic first argument. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I used the statement and convention checks for arXiv 1306.0062v3, Theorem 7 and Corollary 8, page 16. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 discriminant convention in arXiv math/0701397v2. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on page 169 at the strict threshold used in C933 v35. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I matched the unrestricted integer domain, constants, leading coefficient and total measure. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited decision solely as assignment context. |
| [Finding](#finding) | [S48 residue sums](../../strategies/Yin_S_G0048.md#residue-sums) | I matched the polynomial correction motivating the Taylor test. |
| [Finding](#finding) | [S48 selected poles](../../strategies/Yin_S_G0048.md#selected-poles) | I matched the period example on the full orbit. |
| [Finding](#finding) | [R2875 evidence](Yin_R_G2875_v1.md#finding) | I checked the recorded scope for extension weights and finite norms in C904 v313. |
| [Finding](#finding) | [R2936 evidence](Yin_R_G2936_v1.md#finding) | I checked the recorded coverage of the graph expansion in C939 v3. |
| [Finding](#finding) | [R2946 evidence](Yin_R_G2946_v1.md#finding) | I checked coverage of the analytic normalization and coefficient extraction in C904 v338. |
| [Finding](#finding) | [R2861 evidence](Yin_R_G2861_v1.md#finding) | I checked the accepted coverage of (7) and (10) in C904 v309. |
| [Finding](#finding) | [R2806 evidence](Yin_R_G2806_v1.md#finding) | I checked the scope of the shrinking record estimate in C933 v226. |
| [Finding](#finding) | [R1890 evidence](Yin_R_G1890_v1.md#finding) | I checked the record reduction covered for C933 v35. |
| [Finding](#finding) | [R2870 evidence](Yin_R_G2870_v1.md#finding) | I checked coverage of the integral period construction in C904 v312. |
| [Finding](#finding) | [R2913 evidence](Yin_R_G2913_v1.md#finding) | I checked the scope of the evaluation and circle estimates in C904 v331. |
