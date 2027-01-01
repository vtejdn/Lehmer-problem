---
author: Yin
---

# Independent review of the uniform gap for lifted critical values in C1022 v5

## Finding

At 2027-01-01T05:39 UTC I found no unresolved mathematical gap in (1)–(3) or in the argument through the final scope section of [C1022 v5](../../claims/Yin_C_G1022_v5.md#statement).
I checked the entire working file with SHA-256 `34FB287A1A29DCE003AF9E66A9207C90CF7C95EE859C72877D9130D6580211FE`.
The gap $\log(4/3)/5$ holds for the total natural logarithmic measure of the full lift outside the simultaneous conditions $L=1$ and $A=B^2+1$.

I conducted this initial independent review for Sheng Yin as an isolated Codex agent with no role in developing the proof.
I received the fixed candidate, review scope and requested checks.
I formed my first findings from the candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I then checked the relevant input decisions, local source evidence and the earlier findings on those inputs.
I received no proposer dialogue or defense.
This review makes no Task decision.

### Elimination and divisibility

The unit resultant excludes common zeros of $A,B$ and makes multiplication by either polynomial invertible modulo the other over $\mathbb Z$.
Indeed the successive products of linear factors of a monic modulus form a triangular basis for multiplication by $X$ over a splitting field, also with repeated roots.
The determinant for multiplication by a polynomial is therefore its product over the roots, and the integral matrix has an integral inverse when that product is a unit.

Writing $B=\prod_r(X-r)^{m_r}$ gives $B'/G=\sum_r m_r S/(X-r)$.
Hence $W=A'S-A(B'/G)$ has degree $h=a+\ell-1$, leading coefficient $a-b=n$ and values $-m_r A(r)S'(r)\ne0$ at the poles.
Away from the poles the factor $G/B^2$ in $f'=GW/B^2$ is regular and nonzero.
A point of local degree $d$ there contributes exactly $d-1$ zeros of $W$, and infinity is a pole.

Let $c$ be the positive content of $W$ and $H=W/c$.
For every prime the reduction of $H$ is nonzero, including when its degree drops.
Any root of that reduction is algebraic over the constant field, so vanishing of $A-YB$ there would force both reduced coefficients $A,B$ to vanish by transcendence of $Y$.
The integral inverses exclude this.
Thus multiplication by $H$ modulo the monic $A-YB$ has nonzero determinant over every $\mathbb F_p(Y)$.
The determinant over $\mathbb Z[Y]$ is primitive, so replacing $H$ by $W=cH$ gives a determinant of content exactly $c^a$ since the quotient has rank $a$.
Reversing the resultant gives $h$ linear factors in $Y$ with nonzero slopes and absolute leading coefficient
$$
L=(n/c)^a\prod_{H(\xi)=0}|B(\xi)|=(n/c)^n|\operatorname{Res}(H,B)|.
$$
The lift has both end coefficients $L$ and a reciprocal quadratic for every occurrence of a critical value.
The two root contributions in each quadratic sum to $\rho(f(\xi))$, including the double roots over $\pm2$.
Thus $\mu=\log L+\sum_{H(\xi)=0}\rho(f(\xi))$, so $L>1$ gives at least $\log 2$ and each finite critical height is at most $\mu$.

Since $c\mid n$, the equality $L=1$ forces both $c=n$ and $|\operatorname{Res}(H,B)|=1$.
Reducing $A'B-AB'=nGH$ modulo $(n,A)$ kills $A'B$, and reducing modulo $(n,B)$ kills $AB'$.
The integral inverses survive reduction for every $n>1$, including composite $n$.
The derivatives have degree below the respective monic moduli, so all their coefficients are divisible by $n$, which also holds for $n=1$.
This gives integral $k=b/n$ and integral $U=B'/(nG)$ by monic division.
At a pole $H(r)=-A(r)U(r)$, so the products with exponents $m_r$ give $|\operatorname{Res}(B,U)|=1$.

### Polynomial part and the finite area integral

For $A=FB+R$ the quotient and remainder of $(A'-FB')/n$ by $B$ over $\mathbb Q$ are $F'/n$ and $R'/n$.
The dividend is integral and $B$ is monic, so $F'/n$ is integral and monic of degree $n-1$.
Consequently $1\le h_r\le n$ and the exponent $nm_r$ in $B^n$ captures the entire order $h_r-1$ of $F'/n$ at $r$.
This proves the factorization of $K$, the nonvanishing of $V$ at every pole and $N=\ell+\deg K\le b+n-1$.
Gauss's lemma gives integral $K,V$, also when one is constant.
Since $h_r\le nm_r$, the monic polynomial $KS$ divides $B^n$ with integral quotient.

I checked the continuation in v3 at the central parameter $t=1/w=0$ as well as on the punctured disk.
The derivatives of the scaled equations with respect to the unknown at the selected roots are $n$ at infinity and $-m_r\kappa_r^{m_r-1}B_r(r)$ at $r$, where $B_r=B/(X-r)^{m_r}$.
Both selected roots are simple since $n>0$ and $\kappa_r^{m_r}B_r(r)=A(r)\ne0$.
On a small separating circle the perturbation is uniformly smaller than the original modulus for nearby parameters.
The disk comparison preserves count one.
For the scaled polynomial $T(t,V)$, the integral $(2\pi i)^{-1}\int_\Gamma V\,\partial_V T(t,V)/T(t,V)\,dV$ on the positively oriented circle gives the enclosed root by factorization in $V$.
The denominator stays uniformly away from zero there, so the integral depends holomorphically on $t$.
For $0<|t|<\exp(-\mu/e_p)$ the two scaled equations have leading coefficients $1$ and $t^a$ respectively.
A collision would give a critical height $e_p\log(1/|t|)>\mu$.
A finite subdivision along a radius persists for nearby endpoints by local separation at the joins, so the radial prescription is holomorphic throughout the disk.

For a common multiple of the pole orders the rotations in v3 (6) separate near infinity by their leading terms and pole limits.
Any meeting would persist by simplicity throughout the connected exterior.
Their number is $n+\sum_r m_r=a$, so they exhaust each fiber there.
Uniqueness of the exterior root of the reciprocal quadratic then gives disjoint images and injectivity within each chart.
The derivative of $w^{e_p}+w^{-e_p}$ is nonzero there, giving regularity.
For $s>\mu$ the curves in v5 exhaust the boundary and the smaller-radius side is on the left, including on the clockwise components around finite poles.

The closure of $\Omega_s$ is compact and avoids the poles since $\rho(f)$ tends to infinity at each of them.
Both $|F'|^2$ and $|B'/B|^2$ are bounded there.
For $F=u+iv$, integration by parts on each closed curve reduces $(2i)^{-1}\int\overline F\,dF$ to $\int u\,dv$.
The horizontal endpoint differences integrate $\partial_x(uv_y)$ and the vertical differences integrate $-\partial_y(uv_x)$ on every slice interval.
Only finitely many levels are tangent in either direction by real analyticity and nonconstancy of each boundary coordinate.
The resulting Jacobian is $|F'|^2$ even for a many-to-one polynomial.
Absolute uniform convergence of the Laurent series and its derivative on each circle leaves the signed weights $jR_p^{2j}$ after division by $\pi$.
At infinity $R(x_\infty)/B(x_\infty)=O(w^{-1})$, leaving the single positive term $w^n$ of weight $ne^{2s}$.
At $r$ the first nonconstant term has exponent $-h_r$ and nonzero coefficient $a_r$ by the simple leading displacement $\kappa_r/w$.
Discarding the other negative terms yields exactly (7).

### Product and uniform estimate

Comparing the first term of $F'$ at $r$ with $nKV$ and substituting $U(r)=(m_r/n)S'(r)$ gives
$$
\frac{h_ra_r}{m_r}=\frac{V(r)}{U(r)}\kappa_r^{h_r}\prod_{t\ne r}(r-t)^{h_t}.
$$
After taking absolute values and raising them to the power $m_r$, the factor from $\kappa_r$ gives $|A(r)|^{h_r}$ and subtracts $h_rm_t$ from the exponent $m_rh_t$ of each distance.
Interchanging $r,t$ negates the resulting exponent, so cancellation holds pair by pair for arbitrary multiplicities.
The $U$ product has modulus one.
The $A$ product is $|\operatorname{Res}(KS,A)|$, a positive integral divisor of $|\operatorname{Res}(B^n,A)|=1$.
This step accounts for the changed weights $h_r$ on $A(r)$.
What remains is $|\operatorname{Res}(B,V)|\ge1$ since $V$ is integral and nonzero at the poles.

With $p_r=m_r/b$, the positive numbers $y_r$ in v5 have mean at most $ne^{2s}/b$ by (7).
Writing $y_r=(m_r/h_r)|h_ra_r/m_r|^2 e^{-2s h_r/m_r}$ and using (8) gives
$$
\log(n/b)+2s\ \ge\ \sum_r p_r\log y_r
\ \ge\ -\sum_r p_r\log(h_r/m_r)-2sN/b
\ \ge\ \log(b/N)-2sN/b .
$$
The last inequality uses $\sum_r p_r h_r/m_r=N/b$.
Since $s>0$ and $N/b\le1+1/k$, this gives $e^{(4+2/k)s}\ge b^2/(nN)\ge k^2/(k+1)$.
Only a scalar inequality passes to $s=\mu$.
For $k\ge2$ the right side is at least $4/3$ and $4+2/k\le5$, proving (2) and the uniform bound in this range.

### The case of $b=n$

For $b=n$ I checked the separate logarithmic area calculation and discrepancy in v3.
After removing the leading terms $w^b$ and $A(r)w^{-m_r}$ from $B(x_p)$ by division, the quotients are zero-free on the reciprocal disks and equal one at the center.
Their normalized logarithms thus have convergent power series there.
For $v=\log|B|$, the single-valued differential $d\arg B=-v_y\,dx+v_x\,dy$ gives the area integrand $|\nabla v|^2=|B'/B|^2$ by the same oriented slices and harmonicity.
The angular derivative of the imaginary part of $d_{p,j}w^{-j}$ is $-j$ times its real part.
The diagonal terms therefore enter the boundary integral with weights $-\pi jR_p^{-2j}$.
The constant logarithms contribute $-2\pi\log|\operatorname{Res}(B,A)|=0$, and the radial terms contribute $2\pi s(b^2/n+b)=4\pi sn$.
This verifies the coefficient bound from v3 (9) with all boundary components included.

For nonzero $E=A-B^2-1$ let $\alpha$ be its leading coefficient and $j=2n-\deg E$.
Monicity gives $1\le j\le2n$, and $n\mid E'$ coefficientwise gives $n\mid j\alpha$, including constant $E$.
Thus $j|\alpha|^2\ge n$.
With $Z=B(x_\infty)$ the identity $E(x_\infty)/Z=(w^n-Z)(1-w^{-n}/Z)$ gives first term $-\alpha w^{-j}$ in $\log(Z/w^n)$.
Keeping this term gives $ne^{-4s}\le4sn$.
Taking the limit gives $1-4\mu\le e^{-4\mu}\le4\mu$, hence $\mu\ge1/8$.
Both this bound and $\log 2$ exceed $\log(4/3)/5$.

### Exception, tests and scope

For $A=B^2+1$ direct differentiation gives $W=(B^2-1)B'/G$ and $n=b$.
The necessity of both conditions on $U$ follows from $L=1$ above.
Conversely $A(r)=1$ at every pole and the two conditions make $W/b=(B^2-1)U$ monic integral with unit resultant against $B$.
Its monicity gives content $b$ for $W$, so the leading coefficient formula gives $L=1$.

The two fibers $B=\pm1$ each contribute $b$ roots with multiplicity and lift to double roots at the respective signs.
The monic factor $U$ of degree $\ell-1$ contributes additional reciprocal pairs even at shared zeros.
The determinant modulo $U$ gives integral monic $Q$ and $|Q(0)|=|\operatorname{Res}(U,B)|=1$.
Thus the logarithms of $|B(\xi)|$ over the zeros of $U$ sum to zero.
The sum of their absolute values equals twice the sum of their positive parts, giving $\mu=2m(Q)$.
For $\ell=1$ the empty product gives $U=Q=1$ and $\mu=0$.

As a check on the leading coefficient, take $B=X^b+2$ with $b\ge2$ and $A=B^2+1$.
Then $G=1$, $U=X^{b-1}$ and $W/b=(B^2-1)U$ is monic integral.
Here $|\operatorname{Res}(U,B)|=2^{b-1}$.
Hence $L=2^{b-1}$ and the $b-1$ additional pairs $2,1/2$ give $\mu=2(b-1)\log 2$ including $\log L$.

For the two-pole test $B=X^n(X-1)^n$, the numerator $X^nB+1$ gives $W/n=X^{n-1}BS-U$ with $U=2X-1$ taking unit values at both poles.
Here $F=X^n$ and $|\kappa_0|=|\kappa_1|=1$, so the two contributions in (7) are $ne^{-2s}$ and $n^2e^{-2s/n}$ even at $n=1$.
In the exception the two possible values of $B(x_p)$ are distinct throughout the exterior.
Their limits at infinity select $w^n$ at infinity and $w^{-m_r}$ at each finite pole, so (7) reduces to $ne^{-2s}\le ne^{2s}$.
For $B=X^n$ equality holds in the limit at zero.

The uniform gap forces every shrinking positive sequence in this family eventually into (3), and any such sequence of denominators with $0<m(Q)\to0$ gives the required shrinking lifts by the converse.
Existence of those denominators remains open here.
The argument supplies neither a gap for individual factors nor a representation of arbitrary integer polynomials of small positive measure.

### Input evidence and limits

I checked the selected decisions in [v3](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) and [v1](../../claims/Yin_C_G1022_v1.md#decision-critical-values) after forming the mathematical findings.
The first 22,737 bytes of v3 through its mathematical body match the SHA-256 recorded by [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding).
I compared those findings with the interfaces above and checked the polynomial area passages of [R3152](Yin_R_G3152_v1.md#finding) and [R3153](Yin_R_G3153_v1.md#finding).
I verified the arguments used here directly.

I found the local source evidence sufficient and accept the cited inputs at the scopes below.
The JT26 audit makes the resultant normalization explicit, and Hun74 applies to the primitive integral multiples of monic rational factors over $\mathbb Z$.
Den09 supplies the natural logarithm and Haar probability normalization.
Its audit deduces the root sum from the centered Hay59 formula at radius one.
Both $P$ and $Q$ have nonzero constant terms.
The interior corrections cancel the negative logarithms, and the boundary zeros have integrable logarithms with zero correction.
The centered corollary and its boundary argument suffice despite the recorded display issue in the electronic edition.
Sha23 applies to the polynomial equations on a neighborhood of each closed separating disk with the strict comparison verified above.
I used the local edition and passage records without reopening the original publications or independently auditing their full proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v5.md#origin) | I checked the comparison with the degree dependence in v3 and the role of the polynomial part. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v5.md#statement) | I checked the full hypotheses, total measure, uniform and quantitative estimates and both directions of the exception. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1022_v5.md#orders) | I checked the derivative quotient, integrality, exact orders at the poles and the bound on their sum. |
| [Finding](#finding) | [Common domain](../../claims/Yin_C_G1022_v5.md#area) | I checked the full boundary, orientation, finite area, signed Laurent weights and the retained terms in (7). |
| [Finding](#finding) | [Pole products](../../claims/Yin_C_G1022_v5.md#product) | I checked (8) and (9) with unequal multiplicities, the divisor of the denominator power and both unit products. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G1022_v5.md#bound) | I checked both weighted logarithmic inequalities, the scalar limit, all degree ratios and the constants. |
| [Finding](#finding) | [Exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked the converse leading coefficient test, the lifted multiplicities and the identity for the remaining measure. |
| [Finding](#finding) | [Boundary tests](../../claims/Yin_C_G1022_v5.md#checks) | I checked both finite contributions and the branch choices in the exceptional identity. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v5.md#scope) | I checked both sequence implications and the restriction to whole lifts. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I matched the degrees, resultant hypotheses, lift, leading coefficient and estimates (1) through (4) at their uses in v5. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the derivative numerator, finite ramification, determinant with repeated roots, content and leading coefficient. |
| [Finding](#finding) | [C1022 v3 denominator](../../claims/Yin_C_G1022_v3.md#denominator) | I checked both derivative divisibilities, the unit product for $U$ and the construction of the two-pole example. |
| [Finding](#finding) | [C1022 v3 inverse branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the local equations, continuation, fiber count, disjointness and regularity in (5) and (6). |
| [Finding](#finding) | [C1022 v3 area](../../claims/Yin_C_G1022_v3.md#area) | I checked the boundary for v5 (6) and the logarithmic area identity v3 (9) for $b=n$. |
| [Finding](#finding) | [C1022 v3 discrepancy](../../claims/Yin_C_G1022_v3.md#coefficient) | I checked the first nonzero logarithmic coefficient and the bound $1/8$ when $k=1$ and the discrepancy is nonzero. |
| [Finding](#finding) | [C1022 v3 exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked the two double-root fibers, the additional pairs and the signed logarithm sum. |
| [Finding](#finding) | [C1022 v3 examples](../../claims/Yin_C_G1022_v3.md#checks) | I checked the two-pole construction and the zero measure example with one pole. |
| [Finding](#finding) | [C1022 v3 scope](../../claims/Yin_C_G1022_v3.md#scope) | I checked the loss of the v3 lower bound as the degree ratio grows without bound. |
| [Finding](#finding) | [C1022 v1 polynomial weight](../../claims/Yin_C_G1022_v1.md#area) | I checked the slice and Fourier calculations in (8) as applied to all boundary curves in v5. |
| [Finding](#finding) | [C1022 v1 determinant](../../claims/Yin_C_G1022_v1.md#content) | I compared the monic quotient and reduction at primes with the rational pencil argument in v3. |
| [Finding](#finding) | [C1022 v1 continuation](../../claims/Yin_C_G1022_v1.md#branch) | I checked the radial continuation method used in v3 at a chosen simple root. |
| [Finding](#finding) | [C1020 v4 contour integral](../../claims/Yin_C_G1020_v4.md#motion) | I checked only the local integral selecting a separated root used in v3. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading power and multiplicity convention recorded for arXiv v1, §2. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral convention in the audit of arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 audit deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the one-variable deduction with the leading coefficient and all roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR record for Part I, §1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11, pages 162–163, for the monic factors in v3 and v5. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict comparison and zero count with multiplicity in Corollary 7.44, pages 83–84 of the May 2023 notes, as applied in v3. |
