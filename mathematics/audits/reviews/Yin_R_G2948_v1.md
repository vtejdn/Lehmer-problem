---
author: Yin
---

# Independent review of the last prediction polynomial and finite determinants in C933 v251

## Finding

I found no mathematical gap in (1)–(7) or in the final asymptotic for $V/n\to1$ and $m=O(n)$ in the stated interval.
The finite identities allow every monic complex polynomial of positive degree.
The subset conclusions retain the shrinking record, block and variance hypotheses of C904 v336.
They impose no integrality on the minimizing predictions and make no determination of the Task.

I completed this review at 2026-12-30T19:13 UTC for Sheng Yin, the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, review questions, research context and earlier adoption notices.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, selected review passages and bindings, source inspections and context locators.
I used no development dialogue or author defense.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v251.md` at SHA-256 `12C8C9B0193095F87FABFC6E48FEECBB771886E5867901C73CD7F38291773250`.
This digest identifies the reviewed bytes before any later edit or assessment.

### Reversal, norms and (4)–(5)

The weight $|Q|^2$ is positive almost everywhere, so each finite weighted Gram form is positive definite.
The affine minimum exists uniquely by orthogonal projection, and variation by complex multiples gives $B_j\perp z,\ldots,z^j$.
Reversal at the prescribed degree $j$ sends $\sum_{r=0}^j c_r z^r$ to $\sum_{r=0}^j\bar c_r z^{j-r}$, including all zero coefficients.
On the circle this is the conjugate-linear isometry $f\mapsto z^j\bar f$ for the same weight.
It sends the positive powers through $j$ to the powers from zero through $j-1$.
Thus $A_j$ is monic of degree $j$, has squared norm $v_j$ and is orthogonal to lower degrees.
The unit triangular change to these polynomials and Parseval give (4) with exactly $m$ factors, consistent with the first-column residual in C933 v181.

Inside the span of $z,\ldots,z^j$ the orthogonal complement of the first $j-1$ powers is the line spanned by $zA_{j-1}$.
It contains $B_j-B_{j-1}$.
Reversal at $j$ sends $B_{j-1}$ to $zA_{j-1}$ and $\lambda_j zA_{j-1}$ to $\bar\lambda_j B_{j-1}$.
Orthogonality gives $v_{j-1}=v_j+|\lambda_j|^2v_{j-1}$, proving (5) and $|\lambda_j|<1$.
Inductively $zA_{j-1}/B_{j-1}$ is analytic on a neighborhood of the closed disk and has modulus one on its boundary.
The maximum modulus bound keeps $1+\lambda_j zA_{j-1}/B_{j-1}$ nonzero there.
Consequently $B_j$ has no closed-disk zero, and all roots of $A_j$ lie inside, including $j-\deg B_j$ zeros at the origin.

### Root products, energy and (1)

For $k>0$ the coefficient of $\log|B_j|$ is $-\sum_i\bar x_i^k/(2k)$ and the mean is zero.
The finitely many $|x_i|<1$ justify absolute summation.
Both frequency signs give $2E(\log|B_j|)=\sum_{k>0}|\sum_i x_i^k|^2/k$.
Expanding $-\sum_{i,l}\log|1-\bar x_i x_l|$ gives the same sum and equals $-\log b_j$, with every ordered pair counted, including the diagonal.
This proves (6) and gives continuity and finite energy of $H$.

At each root of $A_j$, equation (5) gives $B_j=(1-|\lambda_j|^2)B_{j-1}$.
For a factor $1-cz$ of $B_{j-1}$ with $c\ne0$, monicity and $B_{j-1}(1/c)=0$ give $c^jA_j(1/c)=c^{j-1}A_{j-1}(1/c)$.
This compares the complex products before taking absolute values, with repetitions allowed and $c=0$ contributing one.
There are $j$ evaluations, hence $b_j/b_{j-1}=(v_j/v_{j-1})^j$.
Summing the negative logarithms gives $\sum_{j=0}^{m-1}\log v_j-m\log v_{m-1}=2E(H)$.
At $m=1$ the root product is empty and $H$ is constant.

By normalization $\int s\,d\nu=1$.
The identity $|H-u|=H-u+2(u-H)_+$ and $2t_+\le e^{2t}$ give the first error bound in (1).
Monotonicity in (5) gives $\log v_{m-1}\le(\log D_{n+m}(Q))/m$ by (4), and monicity gives $\mu_Q\ge0$.
This proves the second bound.

### Contact, the squared energy and (2)–(3)

The argument of C904 v337 at (6)–(7) uses the sum of $n$ reflected root probabilities, allowing repeated roots and boundary atoms.
Each root at zero contributes uniform probability.
The polynomial gives $u\in L^2$ and a finite upper bound for truncation, and the multiplier bound $L_su\le1/2$ in C904 v337 applies to this root measure.
Thus the complex obstacle applies for every $R=m/n>0$ without symmetry or arithmetic assumptions.
With $g=H-h$ and $\mathcal D$ of symbol $|k|/n$, the nonconstant coefficients of $\kappa$ are $-1/(2|k|)$.
Since $p$ has mass one, $\mathcal D h=(1-p)/2$ including the constant mode.
Boundedness of $p$ justifies the cross term as an $L^2$ pairing.
Using (1) and the two means gives
$$
\gamma_{n+m}(Q)-2X_R(Q)
=\frac2n E(g)+4\langle\mathcal D h,g\rangle+2R\int g\,d\nu
=\frac2n E(g)+2R\int qg\,d\nu .
$$
The cap and mass of $p$ give $0\le q\le 1+1/R$ and $\int q\,d\nu=1$.
Saturation on strict separation gives $qg=q(H-u)$ almost everywhere.
Therefore $2R\int qg\,d\nu=-R\int q\log s\,d\nu=R(\mathcal K(q,s)-\mathcal K(q,1))$.
The isolated zeros of $Q$ cause only integrable logarithms, and $q\log q$ is bounded with the convention at zero.
This verifies the sign, the factors and finiteness in (2).

The finite estimate (13) of C933 v210 applies to continuous real $h$ of finite energy at each size $m\ge1$.
The term $4\sum_{k>0}k|\widehat h(k)|^2$ equals $2E(h)$.
Conjugating by the inverse square root of the smaller Gram matrix gives determinant monotonicity under $|Q|^2\le e^{2h}$ as in C904 v334.
Subtracting $2m\mu_Q$ and dividing by $n$ gives $\gamma_{n+m}(Q)\le2X_R(Q)$.
Nonnegativity of the two terms in (2) and $\mathcal K(q,1)\le\log(1+1/R)\le1/R$ now yield both upper bounds in (2) and the first comparison in (3).
For the comparison with C933 v230, its transport inequality allows $N=m$, $v=2u$ and the bounded density $q$.
Indeed $h-\int h\,d\nu=-m\kappa*q$ and contact gives $\int qu\,d\nu=\int h\,d\nu+2E(h)/m$.
The transport interaction is $-2E(h)$, recovering the same lower bound for $\gamma_{n+m}(Q)$.

On $A=\{q\ge s\}$ and its complement, convexity under the conditional probabilities of $s\,d\nu$ bounds the entropy below by the binary expression in the candidate.
For $0<b<1$ its minimum at $a=b$ and curvature at least four give $2(a-b)^2$ by integration, including endpoints by continuity.
For $b=0$ or $1$, positivity of $s$ almost everywhere and equality of the total masses force equality of the densities almost everywhere.
Hence $\|q-s\|_1=2(a-b)\le\sqrt{2\mathcal K(q,s)}$.
Equation (2) bounds $\mathcal K(q,s)$ by $\log(1+1/R)$, and $\|q-1\|_1=2\int(q-1)_+\,d\nu\le2/R$ completes (3).

### The full interval in (7)

I used the exact halves, parallel block action and uniform complex embeddings in C904 v336, including both members of each complex pair.
Here $V$ sums $w_\alpha(1-w_\alpha)$ over the full orbit with $w_\alpha$ the selected fraction of its half.
Put $L=\log V$.
At every integer $m\ge V/L^2$ with $\mathcal L_{n+m}(D)<VL$, equation (1) gives
$$
\mathbb E_\sigma\|H_\sigma-\log|D^\sigma|\|_1
\le \frac{\mathcal L_{n+m}(D)}{2m}+1
\le \frac{L^3}{2}+1\le L^3
$$
eventually, uniformly in $m$.
These continuous real trials meet the mean error condition with arbitrary dependence on the embedding.
C904 v336 gives the lower bound for twice the mean energy with no degree divisor.
Concavity gives $2\mu_Q-\log v_{m-1}=\int\log s\,d\nu\le0$ at each embedding.
Thus the term $m\log v_{m-1}$ in (1) is nonnegative.
The complementary case $\mathcal L_{n+m}(D)\ge VL$ is immediate.
This proves (7) even along $V/n\to0$, with no upper bound on $m$.

For the final upper estimate set $l=n+m$.
C904 v331 gives $\det(V_lV_l^*)=\Delta(Q)D_l(Q)$ for distinct roots at every $l\ge n$.
The mean of $\log\Delta(D^\sigma)$ is the normalized log absolute norm of the nonzero algebraic integer $\prod_{i<j}(x_i-x_j)^2$ for the original selected roots.
It is nonnegative.
Equal extension counts and transitivity give $\mathbb E_\sigma\mu_{D^\sigma}=n\mu/d$ independently of $l$.
The later full-orbit projection comparison requiring $l\ge d$ is unused.
The squared row norms are at most $l\max(1,|x|)^{2(l-1)}$, so the Gram bound gives $n\log l+2(l-1)n\mu/d$ after averaging.
For $m=O(n)$ this is at most $n\log n+O(n)$ since $n\le d$ and $\mu\to0$.
Under $V/n\to1$ the lower bound is $(1-o(1))n\log n$, proving the claimed equivalence.

### Input evidence and limits

I checked the selected decisions and the applicable passages and bindings of the seven input reviews listed below.
I used their coverage at the stated interfaces, without repeating the full upstream chains.
The individual continuation, common contract and S48 locate the application only.

I used Den09, arXiv 0905.0604v1, Section 1, for the total natural logarithm with Haar probability and the leading coefficient.
Hay59, TIFR electronic edition, Part I, Section 1.2, printed pages 1–4, supplies the centered formula (1.2) with integrable boundary zeros as clarified in the source audit.
A power of $X$ can be removed before applying the centered formula to $Q$ since its boundary modulus is one.
The predictions have constant term one.

The Sim05 inspection concerns the author's copy of the 2005 Bulletin article, printed pages 435–436.
It identifies prescribed reversal and the monic recursion in (2.14)–(2.17), the squared norm ratio and its short proof in (2.19), the projection formula in (2.24) and the reversed recursion in (2.27).
The local step from $j-1$ to $j$ has $\lambda_j=-\alpha_{j-1}$ in Simon's convention.
Dividing $|Q|^2d\nu$ by $v_0$ gives a probability of infinite support, preserves all minimizers and divides each squared norm by $v_0$.
I used this inspection for the recurrence and its normalization only.
The product, entropy and subset arguments are checked locally, and the finite strong Szegő estimate comes separately from C933 v210.
I relied on the cited local source evidence and did not independently inspect the original publications.

The binary calculation in (3) establishes the natural-log form of the bound commonly called Pinsker's inequality.
A separate bibliographic attribution for this bound remains unverified within the assigned citations.
Its proof here requires only the displayed convexity calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v251 context](../../claims/Yin_C_G0933_v251.md#origin) | I checked the comparison with transport and the purpose of the subset estimate. |
| [Finding](#finding) | [C933 v251 statement](../../claims/Yin_C_G0933_v251.md#statement) | I checked the complex data, normalization, all lengths and conclusions (1)–(3). |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0933_v251.md#recursion) | I checked (4)–(5), prescribed degrees, conjugations, squared norms and zero exclusion. |
| [Finding](#finding) | [Root products](../../claims/Yin_C_G0933_v251.md#product) | I checked (6), the multiplicities, telescoping and both bounds in (1). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v251.md#entropy) | I checked the energy difference, contact pairing, determinant bound and both conclusions in (3). |
| [Finding](#finding) | [Subset determinants](../../claims/Yin_C_G0933_v251.md#variance) | I checked (7) uniformly over the stated interval and the additional hypotheses for the asymptotic. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability length, natural logarithms and the one-variable root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula, its signs and the treatment of boundary roots. |
| [Finding](#finding) | [Sim05 edition](../literature/Sim05/readme.md#edition) | I identified the edition used by the recursion inspection. |
| [Finding](#finding) | [Sim05 recursion](../literature/Sim05/readme.md#recursion) | I checked the formulas recorded on printed pages 435–436 and their degree, sign and scale conventions. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#shifts) | I matched the squared prediction minimum to the consecutive determinant ratio. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#cap) | I checked the generality of (6)–(7), the energy divisor, the density cap and saturation. |
| [Finding](#finding) | [C933 v210](../../claims/Yin_C_G0933_v210.md#determinants) | I checked (13) for a continuous real function at fixed size with both frequency signs. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#energy) | I checked the shift Gram convention and positive definite comparison in (10). |
| [Finding](#finding) | [C933 v230](../../claims/Yin_C_G0933_v230.md#transport) | I checked the specialization of (7) for comparison with the entropy deficit. |
| [Finding](#finding) | [C904 v336 hypotheses](../../claims/Yin_C_G0904_v336.md#statement) | I checked the records, action, halves, subset, embedding average, variance and error threshold. |
| [Finding](#finding) | [C904 v336 bound](../../claims/Yin_C_G0904_v336.md#energy) | I checked the mean error interface and the factor two in the unnormalized energy bound. |
| [Finding](#finding) | [C904 v331 evaluation](../../claims/Yin_C_G0904_v331.md#hankel) | I checked the length range and squared Vandermonde factor in (9). |
| [Finding](#finding) | [C904 v331 embeddings](../../claims/Yin_C_G0904_v331.md#subset) | I checked transitivity and the mean total measure of the selected roots. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the reviewed prediction convention in C933 v181. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I checked coverage of the complex obstacle in C904 v337. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | I checked coverage of the analytic factor and finite estimate in C933 v210. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I checked coverage of the determinant comparison in C904 v334. |
| [Finding](#finding) | [R2811](Yin_R_G2811_v1.md#finding) | I checked coverage of transport for bounded densities that can vanish in C933 v230. |
| [Finding](#finding) | [R2943](Yin_R_G2943_v1.md#finding) | I checked coverage of C904 v336 for arbitrary embedding errors and vanishing variance fraction. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I checked coverage of the evaluation identity and uniform inclusion probabilities in C904 v331. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and total measure convention as context. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#residue-sums) | I identified the subset application without assuming an integral numerator. |
