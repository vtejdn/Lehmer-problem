---
author: Yin
---

# Independent review of the two lower bounds for close initial indices in odd degree

## Finding

I found no mathematical gap in either bound in (1) of [C1022 v2](../../claims/Yin_C_G1022_v2.md#statement).
For the stated centered monic integral polynomials of odd degree, one absolute cutoff on $t$ gives both a positive constant lower bound and a positive constant times $(n/m)t^2$ for the total logarithmic measure of the full reciprocal lift.
This includes the exclusion of zero measure in that range and requires no condition on common divisors.
The proof gives no estimate for a selected factor, general even degree or separated initial indices.
This is an intermediate proof review and makes no Task decision.

I completed this review for Sheng Yin at 2027-01-01T03:51 UTC as an isolated agent in a fresh context with no role in proof development.
The SHA-256 of the entire working file `Yin_C_G1022_v2.md` was `EF2B8A9138B1F97AB70D89FA1B890F75978627521E62E2DB7523E7F40744EEE5`.
I checked the statement and all arguments through the scope paragraph following the sign calculation.
I formed my first findings from the candidate and the mathematical bodies of its inputs with assessment histories withheld, without development dialogue or author defenses.
I computed the finite test before inspecting J224.
I then checked the relevant v1 decision, earlier findings and local source evidence at the interfaces below.
The earlier findings concern v1 only.
After its decision appeared, I verified that the v1 text before the assessment history with one final line feed still had the original SHA-256 `85D8BEBE01FD08AD1C18738F324DD03F168F44C4ADDD442034DB4D852426655C`.
The earlier obstruction at $2d+e$ uses $\gcd(n,2d+e)=o(d)$ to make any nonzero $dL_{2d+e}$ unbounded in modulus.
I used this only to check the description of the earlier argument.

### The output and analytic inputs

I accept the natural logarithm and Haar probability convention of Den09, arXiv 0905.0604v1, §1, pp. 1–2, and the centered Jensen formula in Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), on the cited source evidence.
The root sum is the deduction in the Den09 unit.
Each reciprocal quadratic has center value one and is analytic across the closed disk.
The interior root contributes the logarithm of the outer modulus by reciprocity, and boundary zeros have integrable logarithms and zero correction even at a repeated root.
The leading multiplier contributes its full logarithm.

In v1, multiplication by $F'/b$ modulo the monic $F-Y$ remains invertible over $\mathbb F_p(Y)$ for each prime $p$.
Indeed the reduced multiplier is nonzero even on a degree drop and any of its roots is algebraic over the prime field, incompatible with $F(X)=Y$.
Thus its determinant is primitive even if the reduced fiber is inseparable.
Over characteristic zero the generic fiber is simple, so evaluation gives the product with leading multiplier $(n/b)^n$ after the sign choice.
Restoring $b$ scales the determinant by $b^n$.
The lift counts every critical root with multiplicity even when values coincide.

In the parameter disk of v1, a root collision away from zero would give a single summand $n\log(1/|s|)>\mu(F)$ for $s=1/w$.
At zero all roots are simple, and the finite chain of local simple roots along a radius persists for nearby endpoints.
Centering gives the stated expansion.
The rotated branches stay distinct by local uniqueness and exhaust each fiber.
The unique outer quadratic root determines $w^n$, proving injectivity, and the derivative of $w^n+w^{-n}$ is nonzero throughout the exterior.

For $r>R$, exhaustion identifies the entire boundary of the bounded sublevel set with the regular image of the circle, with the smaller values on the left.
Integration of $\overline B\,dB/(2i)$ gives the area integral of the Jacobian $|B'|^2$ for any polynomial weight $B$, including a many-to-one weight.
The analytic boundary has only finitely many exceptional slice levels.
Absolute convergence of the Laurent series and its derivative on that circle gives the signed weights $\pi l r^{2l}$ by orthogonality.
The annular calculation of Hay59, Part III, §3.1, pp. 74–77, and the exterior formula of McM25, Theorem 4.14, p. 114, supply comparisons for univalent maps.
The local boundary calculation supplies the weighted identity independently of those comparisons and of the display issues recorded for Hay59.
I checked the cited local source records and the applications here without reopening the original PDFs or independently auditing the external proofs.

### Matrix and first coefficients

Either proposed failing sequence has $\mu m/n\to0$, $d\to\infty$ and $R^j=1+o(1)$ uniformly for $j=O(m)$.
Since $b\mid n$, any $b<n$ costs at least $n\log 2$, so eventually $F'/n$ is integral.
This gives $n\mid jA_j$ even at $j=n$, and monic series division in $XF'/(nF)$ gives $jL_j\in\mathbb Z$ at every index.

The omitted part of $\phi^h$ decays at infinity, so the positive part after composition with $\psi$ consists of $w^h$ alone.
Using polynomial coefficients $x_h/(\sqrt h R^h)$ on the $T_h$ in the area identity bounds the squared norm of the transpose in (2) on every complex vector $x$.
One can retain finite negative sums before decreasing $r$ to $R$ and then enlarge the cutoff, also for $R=1$.
Transposition preserves the Euclidean operator norm.

The coefficient of $w^{-1}$ in $w^k\,d(T_h\circ\psi)/dw$ is $-k c_{hk}$.
Substitution preserves it since exact Laurent differentials have zero residue and the logarithmic differential has residue one.
The coefficient of $X^{r-1}$ in $T_h'$ is $r A(h,h-r)$ and pairing it with $\phi^k$ requires loss $k+r$.
Both losses precede $2n$ under the strict cutoff in (3).
For $h\le d$ only $r=h$ remains, including when $T_d$ has a constant term.

At the first row used in (2), $d,e$ are below $2d$ and at most $n$, so (4) applies before any growth claim on $n/m$.
A sum of integer squares at least five would cost at least $5/4-o(1)$.
Thus $d,e$ divide $n$ and are odd, and $n\ge de/g$ with $g=\gcd(d,e)\le e-d=o(d)$ gives $n/m\to\infty$.
This validates all later fixed multiples of $m$ in (3).

Oddness permits cancellation of two in the divisibilities at $2d$ and $2m$.
The repeated pair subtracts $n/(2d)$ from $dA_{2d}/n$, a half-integral shift since $n/d$ is odd.
The mixed pair subtracts $mn/(de)$ after sign normalization, an integer since $g\mid m$ and $de/g\mid n$.
These are the only nonlinear decompositions there.
The row prefactors bound $l,B$ before taking limits.
Distances $1/4,1/2$ from the two limiting centers give $47/64$, while increasing the first distance to $3/4$ already gives $71/64$ and the next mixed distance costs more.
For $e<j<2d$ the weight $(h/j)(1-h/j)$ is at least $3/16-o(1)$ uniformly.
The remaining $17/64+o(1)$ admits at most one such index, and a square of at least four would alone exceed that remainder.

### Simultaneous consecutive rows

For a group of diameter $\Delta=o(M)$ the translated row intervals have $M-\Delta$ common columns.
Each other sum sampled on such a column lies within $M+\Delta$ of the group center, so the isolation hypothesis removes every unlisted entry.
The two groups when present use disjoint columns by the $3M$ separation.
The same unit vector $M^{-1/2}\xi^h$ acts on both groups through the transpose.
On each common column the factor $\xi^{-k}$ has modulus one and the bounded number of entry errors gives $o(1)/\sqrt M$ uniformly in $\xi$.
Squaring and summing proves (5) for every use here.

If $f/d\to1$, take $M$ of order $\sqrt{d(f-d)}$.
The signed three-term polynomial before division by two has second moment three and fourth moment $9+6=15$ for unequal gaps, since its six nonzero directed differences are distinct.
Its squared maximum is at least five.
Equal gaps give $1+z\pm z^2$ up to phases, with modulus at least $\sqrt5$ available at $1$ or $i$.
For $f/d\to s\in(1,2)$, one can take $M$ of order $\sqrt{d(e-d)}$.
The isolated entry has limiting modulus $\sqrt{(s-1/2)/2}/s>0$ while $\xi^{e-d}=\alpha\beta$ gives limiting modulus one for the first group.
Both alternatives violate (5).

For sums $2d+o(d)$ every nonlinear term must use two indices of ratio tending to one relative to $d$.
The exclusions just proved leave only $d,e$ for those indices.
Consequently $eL_{2e}$ has the same half-integral restriction as $dL_{2d}$.
Its next possible cost $27/64$ exceeds $17/64$, so it equals $-1/2$ and costs $3/64+o(1)$.
Only $14/64+o(1)$ remains, against $(12/64+o(1))|jL_j|^2$ for each additional nonzero coefficient at that scale.

After taking limits of the two nearest extra distances divided by $d$, the second must therefore have positive limit, possibly infinite.
Take $M$ of order $\sqrt{dD}$ where $D$ is the maximum of $e-d$ and any included distance of order $o(d)$.
Then $D=o(M)$ and every excluded distance exceeds $2M$ eventually.
This covers an extra index approaching $2d$ from either side at any rate.
Formula (4) makes the entries uniform across these rows since $h/d\to1/2$ uniformly and the scaled coefficients are bounded.
At the aligning phase the first group exhausts (5), and the second after normalization has base sum $1/4+B+3/2+1/4=B+2$.
The two outer phases agree and the middle phase cancels the mixed sign.
An extra term of limiting modulus $1/2$ leaves distance at least $1/2-o(1)$ from zero for either possible base sum.
Thus no such subsequence survives, $B=-2$ eventually and (6) exhausts all indices through $2e$.

### Precision and agreement with the comparison series

The coefficient at $2m$ and the integrality of $n^2/(de)$ give $m\mid 2n$.
The coprime odd numbers $d/g,e/g$ are each coprime to their half sum $m/g$.
Their threefold product divides $2n/g$, so $m/n\le 2g^2/(de)\le 8t^2/(1-t^2)$.
Thus even the alternative $\mu\to0$ implies $\mu m/n=o(t^2)$, proving (7) for both sequences.

In row $d$, (4) gives $c_{de}=\alpha\beta(1-2t)$, with cost $(e/d)(1-2t)^2R^{-4m}\to1$.
For $2e<J\le6m+2a$ the weights stay bounded below and $(J-d)/d$ stays bounded above.
Hence both $c_{d,J-d}$ and the corresponding exponential coefficient are uniformly $o(1)$.

For (8), $7d>6m+2a$ eventually and $re<(r+1)d$ for $1\le r\le6$ on a tail.
Within one degree the step between successive losses is $e-d>0$.
There are only finitely many possible pairs, so termwise limits for each pair give uniformity, with all unrepresented coefficients zero.
The constant term of the formal logarithm in $z$ produces the two binomial factors by matching powers of $z$.
In the factorization using $C$ the two remaining logarithms have strictly opposite one-sided supports and each has zero constant term.
Thus the limiting coefficient after sign removal belongs to $C^{r-1}$.
For $W=XC(x/X,y/X)$ the change $X=W+x+y+xy/W$ gives residue zero because the exponents $r-1$ and $r-3$ are nonnegative for $r\ge3$.
This proves (9), starting strictly after the double indices.
At a first discrepancy the exponential difference is exactly $(J-d)(L_J-L_J^*)$.
The quantity $JL_J^*$ is integral by the signed binomial squares, and $JL_J$ is integral by monic division.
The difference therefore has modulus at least $(J-d)/J>1/2$, contradicting uniform smallness.
This argument uses no divisibility of $n$ by the later indices.

### The ten powers and the direction of (10)

The labels give distinct positive integers for small positive $t$, including $2a,4a$ in the first two positions.
The largest sum is $6m+2a<2n$ eventually.
In each term of (3) the losses add to $h+k$, so at most six copies of $d,e$ enter.
Equality of the bounded exponent pairs forces $I+J=j+l$ and $J-I=p+q$ since distinct affine functions in this finite set cannot coincide arbitrarily close to zero on the positive side.
With the indicated complex square roots, the two diagonal multipliers therefore have product $\alpha^I\beta^J$ on that entry.
They transform the positive-sign matrix to the actual matrix and preserve its operator norm on both sides, even for negative powers of the square roots.

Write $N$ for the positive-sign matrix in (2) and take $x_H=\sqrt H R^h y_H$ real.
The inequality $x^T N x\le\|x\|^2$ and $\sqrt{HK}\sqrt{k/h}=k/m$ give
$$
0\le \|x\|^2-x^T N x
=\sum_H H R^{2h}y_H^2+
\sum_{H,K}y_Hy_K\sum_{r=1}^h\frac rm A(h,h-r)A(k,k+r).
$$
This reproduces (10) with its plus sign.
The two losses give exponents $r/m$ and $-r/m$ after rescaling, with the factor $m$ in $h=mH$ absorbed by the denominators of (8).
Each positive exponent pairs once with its negative using the ordered row and column sums.
Zero contributes nothing, and exponents of constant part zero and positive slope must be kept.
The total loss bound gives $0\le b\le3$ for the positive exponent $b+ct$ and $|c|\le10$, so lexicographic comparison is exact on a tail.

### Independent rational evaluation

I recomputed the table by expanding around the algebraic series $C$.
Encode a loss $(b,c)$ by $x^{(b-c)/2}y^{(b+c)/2}$ and put $w=\binom b{(b-c)/2}^2$ for the allowed pairs.
I formed $C$ through degree six by $C^2=(1-x-y)C-xy$ starting at one.
For each label the constant term of $H\mathcal L$ in $t$ is $j\log C$, and the linear and quadratic series $U,V$ have coefficients
$$
U_{b,c}=w(jc-bp)/b^2,\qquad V_{b,c}=-cU_{b,c}/b.
$$
I used ordinary polynomial multiplication through degree six to form
$$
(v+ut)C^j\left(1+tU+t^2(V+U^2/2)\right)\pmod {t^3}.
$$
With $D=3600$, the arrays $DU$ and $2D^2V$ are integral since every $b$ divides $60$.
I used integer arithmetic with scales $1,D,2D^2$ for the three orders, shifting each loss $(B,C')$ to the exponent $(j-B,p-C')$ before summing.
For two scaled triples $(x_0,x_1,x_2)$ and $(z_0,z_1,z_2)$ the scaled quadratic product is $x_0z_2+2x_1z_1+x_2z_0$.
Pairing opposite exponents and multiplying by $b+ct$ gave the following rational coefficients.

| Term | Constant | Linear | Quadratic |
| --- | --- | --- | --- |
| Diagonal at $R=1$ | $80$ | $302$ | $1158$ |
| $b=0$ | $0$ | $0$ | $1384/3$ |
| $b=1$ | $-56$ | $-808$ | $-2518$ |
| $b=2$ | $-6$ | $1130$ | $11050/3$ |
| $b=3$ | $-18$ | $-624$ | $-41776/15$ |

For $b=0$ the two nonzero quadratic contributions are $1328/3$ at $c=2$ and $56/3$ at $c=4$.
The constant and linear sums vanish, and the quadratic numerator over $15$ is $17370+6920-37770+55250-41776=-6$.
I also checked the candidate recurrence by differentiating in the variable for total loss degree, which multiplies the output by $B$ and the differentiated logarithmic term by $b$.
In [J224's program](../../computations/programs/Yin_J_G0224/verify.py) the ten tuples agree, the reciprocal expansion uses $c=b-2i$, and division at step $r+1$ gives the next factorial denominator.
The cutoff is valid because every loss has positive first coordinate.
The exact rational convolution and positive-pair test retain the zero-constant block.
I ran the inspected program with Python in isolated mode and reproduced every row and the total $(0,0,-2/5)$.

All denominators used in the coefficient functions have positive constant part.
Since $h\le 3m+a$ and (7) holds, the ten factors $R^{2h}$ differ from one by $o(t^2)$ uniformly.
The bounded diagonal coefficients therefore change the sum by $o(t^2)$.
The resulting $-2t^2/5+o(t^2)$ contradicts (10) for positive $t$ tending to zero.
Failure of either uniform bound would yield one of the tested sequences by taking its constant and cutoff to zero together.
Taking the smaller of the two resulting cutoffs proves the joint assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the extension](../../claims/Yin_C_G1022_v2.md#origin) | I checked which old common divisor hypothesis the new argument dispenses with. |
| [Finding](#finding) | [C1022 v2 statement](../../claims/Yin_C_G1022_v2.md#statement) | I checked the full output, both uniform bounds, their joint cutoff and the two contradiction sequences. |
| [Finding](#finding) | [Simultaneous powers](../../claims/Yin_C_G1022_v2.md#operator) | I checked logarithmic integrality, the matrix contraction, the coefficient extraction and the strict cutoff in (2)–(4). |
| [Finding](#finding) | [Four contributions](../../claims/Yin_C_G1022_v2.md#first) | I checked the order of the divisibility deductions, the two discrete sets and the uniform cost of extra indices. |
| [Finding](#finding) | [Consecutive powers](../../claims/Yin_C_G1022_v2.md#windows) | I checked (5) with simultaneous groups, arbitrary varying phases and every scale of an intervening index through (6). |
| [Finding](#finding) | [Degree and precision](../../claims/Yin_C_G1022_v2.md#scale) | I checked the three coprime divisors and the attenuation estimate (7) for both sequences. |
| [Finding](#finding) | [Comparison series](../../claims/Yin_C_G1022_v2.md#forcing) | I checked the saturated row, the formal residue calculation in (9) and exact agreement with (8) through the required index. |
| [Finding](#finding) | [Finite quadratic form](../../claims/Yin_C_G1022_v2.md#form) | I checked the ten labels, unitary factors, weights and conversion of (10) to opposite exponent pairs. |
| [Finding](#finding) | [Second order sign](../../claims/Yin_C_G1022_v2.md#sign) | I checked the recurrence, reproduced the rational table independently and checked the final asymptotic contradiction. |
| [Finding](#finding) | [C1022 v1 output](../../claims/Yin_C_G1022_v1.md#statement) | I checked the primitive reciprocal lift and formula (1) with all multiplicities. |
| [Finding](#finding) | [Content and divisibility](../../claims/Yin_C_G1022_v1.md#content) | I checked determinant primitivity, the positive leading coefficient and (5) for the centered input. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_G1022_v1.md#branch) | I checked simplicity, holomorphic selection, exhaustion and univalence including the case of zero measure. |
| [Finding](#finding) | [Weighted area](../../claims/Yin_C_G1022_v1.md#area) | I checked the boundary orientation, Jacobian and full identity (8) used for a sum of polynomial weights. |
| [Finding](#finding) | [Laurent substitution](../../claims/Yin_C_G1022_v1.md#change) | I checked the exact differential argument and the relative error starting at index twice the degree. |
| [Finding](#finding) | [Nearby indices](../../claims/Yin_C_G1022_v1.md#nearby) | I compared (17)–(20) and checked the new integrality argument when the two indices share factors. |
| [Finding](#finding) | [Earlier mixed index](../../claims/Yin_C_G1022_v1.md#mixed) | I checked the use of the small common divisor in (21)–(22) as context for v2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability normalization in the cited preprint convention. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, reciprocal pair and boundary zeros in the deduction from Jensen’s formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered corollary (1.2), its signs, hypotheses and boundary treatment as recorded in the source unit. |
| [Finding](#finding) | [Hay59 area note](../literature/Hay59/readme.md#area) | I checked the recorded annular weights, display qualifications and univalence restriction. |
| [Finding](#finding) | [McM25 area note](../literature/McM25/readme.md#area) | I checked the scope of the unweighted exterior comparison cited in v1. |
| [Finding](#finding) | [C901 v553](../../claims/Yin_C_G0901_v553.md#norms) | I checked the exact differential precedent cited in v1 solely for residue invariance. |
| [Finding](#finding) | [J224 expression](../../computations/programs/Yin_J_G0224/readme.md#statement) | I checked the precise finite expression, allowed losses and exponent ordering against (10). |
| [Finding](#finding) | [J224 calculation](../../computations/programs/Yin_J_G0224/readme.md#reproduction) | I inspected and ran the linked program and compared each block with my rational calculation. |
| [Finding](#finding) | [C1022 v1 decision](../../claims/Yin_C_G1022_v1.md#decision-critical-values) | I checked the selected support for the reused v1 interfaces after forming my initial findings. |
| [Finding](#finding) | [R3152 v1](Yin_R_G3152_v1.md#finding) | I checked the applicable v1 coverage of elimination, inversion, area, substitution, nearby indices and sources. |
| [Finding](#finding) | [R3153 v1](Yin_R_G3153_v1.md#finding) | I checked the same v1 interfaces and the recorded scope of the external comparisons. |
