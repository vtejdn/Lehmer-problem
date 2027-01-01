---
author: Yin
---

# Independent review of the order and cost estimates in C1029 v4

## Finding

I find the complete argument for (1)–(5) valid for the stated monic irreducible $P$ of even degree, with $P(0)=1$, $0<\mu\le1$ and $1\le r\le n$, under the given congruence, output and pole hypotheses.
I reviewed the working copy of C1029 v4 at 2027-01-01T12:32 UTC for Sheng Yin.
The SHA-256 of the entire file was 2687E9E4EF56BAE3813DA8B7F3737E634598FC36A72207D839231B44AC22BCB5.
I worked in a separate agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical sections of C904 v313 and C1028 v2 with assessment histories withheld.
I then checked the selected upstream decisions, the relevant portions of their reviews and the cited local source evidence.
This finding covers the intermediate claim and makes no Task determination.

### Orders at the roots

I read the unqualified integral Laurent polynomial $W$ as an element of $\mathbb Z[X,X^{-1}]$.
This matters both for the common order and for the measure of its derivative.
The coefficients $B_j$ and the assumed output $Y$ may lie in $\mathcal O_K[X,X^{-1}]$ for any number field $K$.
There is no need for $P$ to remain irreducible over $K$.

Nonconstancy makes $W-1$ nonzero, so $v$ is finite.
After clearing a monomial, divisibility over $\mathbb Q$ by the monic $P$ implies integral divisibility.
If $(W-1)/P^v$ vanished at any root $\beta$, its cleared numerator would therefore have another factor $P$, contradicting maximality.
Since $P(0)=1$ and the roots are simple, the local order is exactly $v$ at every root.

With $t=X-\beta$, applying $\theta$ to a term of degree $b$ gives terms of degrees $b-1$ and $b$ with coefficients $\beta b$ and $b$ times the original coefficient.
Only taking the degree drop at every step can reach $b-j$ in $j$ steps.
This proves the coefficient rule even when a step gives zero.
For every $1\le j\le r$, both normalized derivatives have coefficient $\beta^j(-n)_j/n$ at $t^{-j}$.
In the numerator of (6), the two terms at $t^{v-n-j}$ have coefficients $c_\beta a_\beta\beta^j(v-n)_j$ and $c_\beta a_\beta\beta^j(-n)_j$ before subtraction.
Dividing by $nWZ_0$ gives precisely (6), including $v=n$ and $0\le v-n<j$.

The difference of factorials is positive for odd $j$.
For even $j$ the nonnegative integer argument $v-n$ must be at least $j$ for equality, and strict increase there gives the unique solution $v-n=n+j-1$.
At each root $\beta$ the coefficient of $t^{-r}$ in $R$ is $B_r(\beta)\beta^r(-n)_r/n$.
At the chosen $\alpha$ only the summand with $B_r(\alpha)\ne0$ can contribute to degree $v-r$ in $D$.
This proves the pole equivalence and exact order assertion.
The exceptional equality forces the leading difference to vanish and leaves open whether the whole difference vanishes.

### Integrality and span

From $\theta Z_0/Z_0=ng-n\theta P/P$ one gets $Q_1=gP-\theta P$.
Differentiating $nZ_0Q_j/P^j$ gives (7), with the extra $-j\theta P$ in the multiplier of $Q_j$.
Thus for $j\ge1$ the $Q_j$ are integral polynomials of degree at most $jd$, and the pole coefficients prove nonvanishing.
The output assumption gives $P^rD=Y-\sum_j B_jP^{r-j}Q_j\in\mathcal O_K[X,X^{-1}]$.
At each root its order is at least $v$ by (6).
After a monomial shift, division by the monic $P^v$ stays in $\mathcal O_K[X]$ and the root multiplicities force the remainder to vanish.
Undoing the shift proves (1), also when $v=r$.

For nonzero $D$ the endpoint coefficients multiply without cancellation, giving span at least $(v-r)d$.
At zero $\theta=X\,d/dX$ and at infinity $\theta=-u\,d/du$ for $u=1/X$.
It preserves each lower bound on order, so the ratios for $Z$ and $Z_0$ are regular at both ends.
This confines the support of $D$ to the interval spanned by the supports of the $B_j$.

### Heights and logarithmic derivatives

I used C904 v313 (1) and (7) for the given pair $(Y,P^r)$ and checked the maximum for $(1,B_1,\ldots,B_r)$ directly.
At each finite prime both joint maxima are one by integrality and the unit coefficients in $P^r$ and $1$.
Averaging over all $[K:\mathbb Q]$ embeddings counts both members of each complex pair.
Factoring $|P|^r$ almost everywhere gives $H=r\mu+\mathbb E_\sigma I(R^\sigma)$ even with common factors.
No strict record or splitting field hypothesis enters these identities.

For (8) each root contributes $z/(z-\gamma)$ with multiplicity.
On the circle the kernel $\overline{(1-\bar\gamma z)^{-1}}$ for $|\gamma|\le1$ includes $\gamma=0$, and the expression $1-(1-z/\gamma)^{-1}$ handles $|\gamma|>1$.
After division by the degree each kernel sum has nonnegative weights of total mass at most one.
The real part of $(1-bz)^{-1}$ is $(1-\Re(bz))/|1-bz|^2$ wherever regular.
Thus $|1+H_i|\ge\max(1,|H_i|)$, and the reduced numerator and denominator of $1+H_i$ have no zeros in the open disk.
Their log means give $I(H_i)\le\log(1+H_i(0))\le\log 2$ even with boundary poles.
Bounding the sum by three times the largest modulus gives the absolute bound $\log 3+2\log 2$ in (8).
This uses only the kernel argument from C1028 v2.

Writing $A_j=G_{j+1}^0/G_j^0$, I obtain
$$
\frac{A_j}{nd}=\frac{\theta Q_j}{ndQ_j}+\frac12-
       \left(1+\frac jn\right)\frac{\theta P}{dP}.
$$
Here $Q_0=G_0^0=1/n$ is a constant used only in the ratio calculation.
For $0\le j<r\le n$ the first term has bounded positive log mean by $\deg Q_j\le jd$ and (8), and the last multiplier is at most two.
Thus $I(A_j)\le\log(nd)+O(1)$ uniformly.
Outside a finite set the product of all $\max(1,|A_j|)$ bounds every $|G_i^0|$ at once since $|G_0^0|\le1$.
The sum for $R_0^\sigma$ costs one joint coefficient maximum and a factor $r$, which proves (9) with an absolute error of order $r$.

### The two comparisons and their range

For $D\ne0$ the leading coefficient of $D/P^{v-r}$ is a nonzero algebraic integer.
Its mean log modulus is the logarithm of the absolute norm divided by $[K:\mathbb Q]$, hence nonnegative.
The root formula then gives $\mathbb E_\sigma m(D^\sigma)\ge(v-r)\mu$.
The upper bound from the difference is $\log 2+H-r\mu+\mathbb E_\sigma I(R_0^\sigma)$, so (9) gives (2) with $v\mu$ on the left.

For $D=0$ the top coefficient test requires even $r$ and $v=2n+r-1$.
Differentiation of $W-1$ makes $\theta W$ a nonzero multiple of $P^{v-1}$ in $\mathbb Z[X,X^{-1}]$.
Consequently $m(\theta W)\ge(v-1)\mu$.
The identity $\theta W/(ndW)=G_1/d+\theta P/(dP)-1/2$ bounds $m(\theta W)-m(W)$ above by $\log(nd)+I(G_1/d)+O(1)$ using (8).
Subtracting $n\mu$ gives (3) since $v-1-n=n+r-2$.
Taking the positive part of the logarithm in the radical integral gives $m(W)-n\mu\le nI_{\rm rad}$ without choosing a branch.

The inequalities $v\ge n$ and, in the second case, $r\ge2$ give (4).
The error is absorbed in (5) as $nd\to\infty$.
For fixed $r$, full-circle integration kills each cross term with distinct Laurent exponents.
The joint coefficient integral at each embedding is therefore at most $\tfrac12\log(1+\sum_j\|B_j^\sigma\|_2^2)$ by the tangent inequality.
The triangle inequality gives $H\le r\mu+\log r+H_B+\sum_{j=1}^r I(G_j)$.
A common polynomial bound at all embeddings, the stated estimates for $I(G_j)$ and $\mu\le1$ give the claimed bound on $H+H_B$.
At fixed $r$ this excludes a divergent $n\mu/\log(nd)$ under the simultaneous estimates.
In the indicated shrinking range this ratio is at most $2\sqrt\mu\log(3d)/\log(nd)$, which tends to zero.
The comparison leaves existence in that range undecided.

### Source coverage

I found the local evidence adequate for the uses above.
Den09 arXiv 0905.0604v1 supplies natural logarithms and Haar probability in Section 1 on pages 1–2.
The explicit root sum is the deduction in the Den09 unit from Hay59 (1.2) after removing powers of $X$.
It retains the log modulus of the leading coefficient and involves no division by $d$.
For Hay59 I used the centered formula with integrable boundary zeros and excluded the defective Theorem 1 display in the electronic edition.
The questioned identification of total measure with normalized height in Den09 plays no role.
The full-circle definition at the top of Sha23 page 97 suffices for the finite orthogonality calculation.
The conflicting limits below (8.1), annulus estimates and distributional argument play no role.
I relied on the recorded source inspections at these passages and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v4 motivation](../../claims/Yin_C_G1029_v4.md#origin) | I checked the scope of the comparison with the prescribed monomial. |
| [Finding](#finding) | [C1029 v4 statement](../../claims/Yin_C_G1029_v4.md#statement) | I checked the hypotheses, pole equivalence, coefficient rings, heights, span and conclusions (1)–(3). |
| [Finding](#finding) | [Power restriction](../../claims/Yin_C_G1029_v4.md#scale) | I checked (4), (5) and the sufficient conditions for fixed order. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G1029_v4.md#orders) | I checked (6) at every order, the parity exception, (7), integral division and both support bounds. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G1029_v4.md#derivative) | I checked the kernels in (8) and the uniform product estimate yielding (9). |
| [Finding](#finding) | [Integral multiples](../../claims/Yin_C_G1029_v4.md#comparison) | I checked the norm bound, the alternative derivative multiple, the radical inequality and the coefficient estimate. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G1029_v4.md#limits) | I checked the two asymptotic comparisons and the scope left undecided. |
| [Finding](#finding) | [C904 v313 definition](../../claims/Yin_C_G0904_v313.md#statement) | I checked the pair in (1), the embedding multiplicities and the finite coefficient maxima. |
| [Finding](#finding) | [C904 v313 local heights](../../claims/Yin_C_G0904_v313.md#places) | I checked (7) for the given presentation before cancellation and the zero finite contribution. |
| [Finding](#finding) | [C1028 v2 derivative](../../claims/Yin_C_G1028_v2.md#derivative) | I checked the positive real part argument used in (8) independently of the progression estimates. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and integrability convention. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for multiplicities, leading coefficient, monomial shifts and boundary zeros. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the questioned normalized height identification is unused. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) in the TIFR electronic edition, Part I, Section 1.2, pages 3–4, including boundary singularities. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked full-circle integration against the definition at the top of page 97 in the May 2023 notes. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared the prior check of C904 v313 (7) for common factors and local maxima. |
| [Finding](#finding) | [R3290](Yin_R_G3290_v1.md#finding) | I compared the kernel bound and treatment of boundary factors for C1028 v2 (7). |
| [Finding](#finding) | [R3291](Yin_R_G3291_v1.md#finding) | I compared the check of the reduced numerator and denominator for the same positive real part estimate. |
| [Finding](#finding) | [R1835 Fourier evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded full-circle convention and the incorrect upper limits below (8.1) in Sha23. |
