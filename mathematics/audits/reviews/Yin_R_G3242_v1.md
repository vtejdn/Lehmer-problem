---
author: Yin
---

# Independent review of the denominator bound for affine rules on trace polynomials

## Finding

I found no mathematical gap in the full statement and argument of [C904 v348](../../claims/Yin_C_G0904_v348.md#statement), including both sharpness examples and the limit on their use at strict records.
For each fixed $C>0$ the lower threshold on $g$ can be chosen independently of $D,h$ and all the coefficients.
When $C<1$ the result rules out every varying rule under the cap.
The examples at $D=g$ establish sharpness and meet the cap for $C\ge1$.

I conducted this review at 2027-01-01T09:11 UTC as a separate agent for Sheng Yin in a fresh context with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G0904_v348.md` with SHA-256 `FC4594CA8FE7B2A69FA90EF2CAB24AE839ACDF507507CC5053124A8C02403965`.
I formed my initial findings from the fixed candidate and the relevant mathematical bodies of its cited Claims with assessment histories withheld.
I then checked the applicable input decisions, earlier findings and local source evidence at the interfaces below.
I received no proof-development dialogue, author defense or earlier verdict on this candidate.

### Power sums and the maximum ratio

The substitution $e_s=(-1)^s c_s$ preserves the denominator grid, and the functions $1,e_1,\ldots,e_g$ restrict on the diagonal to nonzero multiples of distinct powers of $t$.
Thus variation is equivalent to a nonzero coefficient with $s>0$.
Factoring the monic output gives $A(Z)=\prod_l(1-\alpha_l Z)$ even with repeated or zero roots.
The formal logarithm gives real power sums bounded by $h$ on the cube for every positive order, including orders exceeding $h$.
At $t=2\cos(i\pi/s)$ for $0\le i\le s$, subtracting the leading multiple of the monic $C_s$ forces strict alternating signs if the leading coefficient exceeds $h/2$ in modulus.
The difference has degree at most $s-1$, which excludes the resulting $s$ distinct zeros.
Averaging against a product of $s$ independent signs requires odd exponent in every selected variable, so the degree bound leaves just their product with multiplier $2^s$.

For a logarithm term of index $q$, the deficiencies $\rho q_i-s_i$ of all factors are nonnegative and add to $\rho q-\sum_i s_i$.
Consequently the first maximizing index $q_0$ contributes alone in top degree, giving both inequalities in (4) since $|a_{q_0s_0}|\ge1/D$.
They imply $2^{s_0}\le2Cg^2$ and $\binom{g}{s_0}\le Cg^2$, which exclude $3\le s_0$ once $s_0\le g/2$ and $g$ is large.
For $s_0=2$ the only maximizing decompositions of $2q_0$ are the single index and the pair $q_0,q_0$.
The coefficient of $t^4$ is therefore $q_0(U^2-2V)$ even if $2q_0>h$ and $V=0$.
Since $(g-1)/(2C)\le |U|\le g$ and $|U^2-2V|\le g$, this forces a nonzero $V$ of size $O(g^2)$ below the grid minimum $\binom{g}{4}/(Cg)$.
Hence $\rho=1/j$ with $j=q_0$, every coefficient with $q<js$ vanishes and $j$ is the first varying index.

### Diagonal parameters and centered moments

On the diagonal only $F(tZ^j)$ contributes to degree $r$ at index $rj$ in the logarithm.
Its constant term is one, so factoring and padding with zero parameters gives (5) with multiplier $(-1)^r j$.
For each distinct nonzero parameter $b$ of multiplicity $m_b$, multiplication of the moment series by $\prod_b(1-bZ)$ gives a polynomial taking the value $m_b b\prod_{a\ne b}(1-a/b)$ at $1/b$, with the product over the other distinct nonzero parameters.
This value is nonzero, and convergence in the open disk would give zero there if $|b|>1$.
This also covers coincident parameters and cancellation among complex power sums.

The identity $\binom{g}{s}\binom{g-s}{r-s}=\binom{g}{r}\binom{r}{s}$ gives (6) for either nearest integer in a tie.
All $DN_r$ are integers, $S_1=g\beta$ is real and $|\xi_i|\le2$.
The case $\beta=0$ already satisfies the first estimate.
Along any sequence with $g|\beta|^2\to\infty$, the least $n$ in the proof satisfies $n\ge2$ and $n=O_C(\log g)$ by $D|\beta|\ge1$ and $|\beta|\le1/2$.
For $n\ge4$ minimality gives $|\beta|^3\ge|\beta|^{n-1}\ge1/(2Cg)$.
Together with the bounded cases $n=2,3$ this gives $n^2/(g|\beta|^2)\to0$.

For terms of total order $v$ supplied by moments of orders at least two, dividing by $S_1^n/n!$ costs at most $(n/|S_1|)^v$ before their exponential weights.
Summing those absolute contributions gives (7), whose exponent is bounded by $gx^2/(1-x)$ with $x=2n/(g|\beta|)$ and $gx^2\to0$.
The normalization factor $\prod_{i=0}^{n-1}(1-i/g)^{-1}$ tends to one since $n^2/g\to0$.
The resulting relative estimate ensures $0<D|N_n|<1$ even if $D|\beta|^n$ tends to zero.
This contradiction proves the uniform bound on $g|\beta|^2$.

In fixed orders through four, each moment of order $i$ is $O_C(g^{i/2})$, giving the same bounds for $E_i$ by expansion.
Nonzero values would require $|E_i|\ge\binom{g}{i}/(Cg)$ for $i=3,4$, which forces $E_3=E_4=0$ for large $g$.
Dividing the two resulting Newton identities by $g^{3/2}$ and $g^2$ sends their left sides to zero by $|S_i|\le g2^i$.
For any limit $(u,v)$ of $(S_1/\sqrt g,E_2/g)$, a nonzero $u$ forces $v=u^2/3$ and then $-u^4/9=0$.
With $u=0$ one has $2v^2=0$.
Compactness along arbitrary admissible sequences gives $E_2=o(g)$ uniformly, so the minimum $(g-1)/(2C)$ forces $E_2=0$.

### Vanishing through the last coefficient

For $3\le r\le n=\lfloor g/4\rfloor$ the induction leaves only $E_0,E_1$ on the right of the logarithmic derivative recurrence, giving $rE_r=(-1)^{r-1}(S_r-S_1S_{r-1})$.
Thus $|E_r|/2^r=O_C(g^{3/2})$, and a nonzero value requires at least $\binom{g}{3}/(8Cg)$ by the successive ratio $(g-r)/(2(r+1))$.
The comparison is uniform over this range.
The logarithm now agrees with $\log(1+S_1Z)$ through degree $n$, hence $S_n=S_1^n$ and $g|\beta|\le2g^{1/n}\le5/2$ eventually.

For a prescribed squarefree monomial of size $r$, the maximal ratio forces each factor to have index $js_i$ and its variables to be disjoint from all others.
There are $r!/\prod_i s_i!$ ordered choices for fixed ordered sizes, including repeated sizes, with logarithm weight $(-1)^{l-1}/l$ for $l$ factors.
This gives (10) through degree $g$ without dividing by any additional permutation count.
The shift multiplies the exponential generating function by $\exp(-kt)$ modulo $t^{g+1}$, leaving logarithmic coefficients of orders at least two unchanged.
With the preceding centered coefficients zero from order two onward, the order $r$ term adds exactly $N_r/r!$ to the corresponding coefficient of $\log(1+\beta t)$.
For $g/4<r\le g$ the two errors satisfy
$$
 D|L_r|\le 8Cg\,2^{-r},\qquad
 D(r-1)!|\beta|^r\le Cge\left(\frac{5r}{2eg}\right)^r .
$$
The first bound uses $j\ge1$ and the second uses $\sum_{i=1}^{r-1}\log i\le\int_1^r\log t\,dt$.
Both vanish uniformly since $5/(2e)<1$, so $D|N_r|<1$ at every induction step, including $r=g$.

### Equality, reconstruction and controls

The degree of the shifted product counts its nonzero parameters, hence at most one survives.
The remaining parameter in (11) is real and lies in $[-1,1]$.
For $k=0$ the nonzero integer $D\lambda/g$ gives $D\ge g$ and $|\lambda|=1$ at equality.
All $M_s$ with $s\ge2$ vanish, giving exactly the asserted restrictions on this branch.

For $k=\pm1$ the second moment gives $g-1+\lambda^2\le h/(2j)\le g-1$, forcing $\lambda=0$, $j=1$ and $h=2g-2$.
The coefficient $k(g-1)/g$ has reduced denominator $g$.
The slope of $p_1$ gives a difference of magnitude $2h$ between the endpoints, so its constant term vanishes and every root at each endpoint equals the corresponding sign.
Thus $p_2$ equals $h$ at both ends and has leading coefficient $g-1$, giving $p_2=(g-1)(t^2-2)$.
Writing $x_l=\Re\alpha_l$, the difference $p_2-(2p_1^2/h-h)$ equals $2\sum_l(x_l-p_1/h)^2+\sum_l(1-|\alpha_l|^2)$.
It vanishes, so all roots have modulus one and real part $-kt/2$.
Conjugate pairing in the interior and the repeated endpoint roots give $(X^2+ktX+1)^{g-1}$.
In (3) the coefficient multiplying $e_s$ for $0\le s<g$ is $(g-s)(-\epsilon X)^s(X^2+1)^{g-1-s}/g$ with $e_0=1$.
This proves affinity and the denominator bound for that formula, and diagonal injectivity gives equality everywhere for $\epsilon=-k$.

For $d$ distinct real trace values, differentiation retains $g-d$ roots by multiplicity and places one in each of the $d-1$ gaps by Rolle's theorem, including the case $d=1$ with no gaps.
Each trace in the interval lifts to a quadratic with both roots on the circle.
The product rule gives C904 v28 with $m=g$ and derivative order one, and reflection of the traces changes the lift by $X\mapsto-X$.
This preserves measure and integrality.
The divisibilities $g\mid i s_i$ in the ascending coefficient convention of v28 and survival of an exterior trace remain separate tests for the full derivative to give a positive integral competitor.
Strict contraction there applies when the input has positive logarithmic measure.

The mean quadratic has least denominator $g$ and meets the disk condition because its trace is an average in the interval.
For shrinking strict records, minimality and additivity exclude proper factors and zero roots, and the strict Smy71 threshold eventually gives reciprocity with no fixed point of inversion.
The inverse pairs therefore give $e_1$ as the sum of all $2g$ roots.
The total logarithmic measure $\mu$ bounds each modulus by $\exp(\mu)$, so an integral $e_1/g$ has modulus at most two once $2\exp(\mu)<3$.
The specialized quadratic then has zero logarithmic measure.
A common denominator before specialization gives no corresponding bound after cancellation.
This finding concerns the intermediate Claim alone and makes no Task determination.

### Source scope

I found the local source evidence sufficient for these uses.
I accepted complex factorization with multiplicities from the recorded Sha23 statements of 14 May 2023 and the strict reciprocity criterion from the recorded Smy71 inspection for irreducible monic inputs below the multiplicative threshold.
I used Smy08, arXiv math/0701397v2, sections 1–4, for the natural logarithm of the full root product including the absolute leading coefficient.
I checked the recurrence for $2T_s(Y/2)$ and the recorded DLMF 18.5.1 and §18.38(i) attributions.
C934 v9 uses an alternating average of Laurent values, and v348 proves its sign-change estimate directly.
C904 v30 concerns integral polynomial rules with roots on the circle and serves only as context.
I used the cited reviews at the scopes below without repeating the original literature proof audits or assessing unrelated conclusions of the input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v348.md#statement) | I checked the full cube, the affine coefficient grid, every allowed degree, both conclusions and sharpness for each fixed cap. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0904_v348.md#power) | I checked the formal identity at all orders and the diagonal and independent sign bounds. |
| [Finding](#finding) | [Maximum ratio](../../claims/Yin_C_G0904_v348.md#slope) | I checked minimality at the maximum, (4) and the separate quadratic obstruction including missing indices. |
| [Finding](#finding) | [Equal inputs](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked (5), padding by zeros and exclusion of exterior parameters with arbitrary multiplicities. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0904_v348.md#centering) | I checked (6), the uniform relative error in (7) along the contradiction sequence and the elimination of orders two through four. |
| [Finding](#finding) | [Middle orders](../../claims/Yin_C_G0904_v348.md#middle) | I checked the logarithmic derivative, the binomial comparison and (8) at the integer cutoff. |
| [Finding](#finding) | [Final orders](../../claims/Yin_C_G0904_v348.md#last) | I checked (9), all ordered disjoint choices in (10), the shift and both uniform bounds through the last coefficient. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0904_v348.md#equality) | I checked (11), the two arithmetic alternatives, both endpoints, equality in the real-part estimate and reconstruction off the diagonal. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0904_v348.md#controls) | I checked both signs of the derivative, the quadratic mean, its obstruction at small records and the scope after specialization. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the monic trace convention, reciprocal lift and allowance for repeated roots. |
| [Finding](#finding) | [Chebyshev polynomials](../../claims/Yin_C_G1010_v2.md#powers) | I checked the initial values, monicity and the cosine identity on the interval of length four. |
| [Finding](#finding) | [Cosine attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded source identification for DLMF 18.5.1 used in the recurrence normalization. |
| [Finding](#finding) | [Trace review](Yin_R_G3034_v1.md#finding) | I checked the coverage of the trace convention, the scaled first-kind identity and complex factorization. |
| [Finding](#finding) | [Extremal comparison](../../claims/Yin_C_G0934_v9.md#classification) | I compared the Laurent sampling argument with the direct polynomial sign test. |
| [Finding](#finding) | [Minimax attribution](../../claims/Yin_C_G0934_v9.md#origin) | I checked the identification of the monic extremal property in DLMF §18.38(i). |
| [Finding](#finding) | [Sampling review](Yin_R_G1943_v1.md#finding) | I checked the scope of the earlier alternating average and extremal attribution. |
| [Finding](#finding) | [Complex factorization](../literature/Sha23/readme.md#polynomials) | I checked Theorem 6.33 and Corollary 6.34 on page 54 at the recorded statement scope for both factorizations. |
| [Finding](#finding) | [Trace derivative](../../claims/Yin_C_G0904_v28.md#statement) | I checked the order-one normalization, the coefficient divisibilities and the hypotheses of strict contraction. |
| [Finding](#finding) | [Derivative argument](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the interval boundary with multiplicities and the strict contraction interface for a positive input. |
| [Finding](#finding) | [Derivative review](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the coverage of the boundary, strict inequality and arithmetic test used in the comparison. |
| [Finding](#finding) | [Integral rules](../../claims/Yin_C_G0904_v30.md#statement) | I checked the distinct coefficient, degree and root hypotheses for the introductory comparison only. |
| [Finding](#finding) | [Integral rule review](Yin_R_G0562_v1649.md#degree-and-equality) | I checked the limited comparison with the input-dependent derivative test. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility and eventual inverse pairing for the quadratic control. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict minimum and the strict reciprocity threshold. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible hypotheses and strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Reciprocity inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition, recorded inspection of pages 169–175 and the scope of the constant endpoint qualification. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total natural logarithm, the leading coefficient, multiplicities and the bound on each root. |
| [Finding](#finding) | [Measure inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the edition and inspection scope of sections 1–4 for the root product. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted measure and degree quantifiers with the limits of this intermediate result. |
