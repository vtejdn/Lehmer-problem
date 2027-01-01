---
author: Yin
---

# Independent review of the inner polynomial and the gap in C1019 v5

## Finding

At 2027-01-01T02:24 UTC I found the full statement and argument of [C1019 v5](../../claims/Yin_C_G1019_v5.md#statement) mathematically sound under the stated hypotheses.
The SHA-256 of the entire working file was `1B01287102375643D85FC68C8E397BC94FF18E8791B973EA199F3C36C76D5B4A`.
Sheng Yin is the record author.
I worked in a separate Codex context and had no role in developing the proof.
I received the fixed candidate, review instructions and scope from the responsible agent.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, without proposer discussion, defenses or prior verdicts.
I then checked the applicable decisions, source evidence and earlier findings for the inputs used below.
This finding covers the intermediate claim only.

### Normalization and uniformity

The recurrence gives $C_j(x)=z^j+z^{-j}$ by multiplication by $x$, with $C_j$ monic integral for $j\ge1$.
The distinct leading degrees $jn,jn+1$ permit descending subtraction of monic integral terms, proving integrality of both outer polynomials and $N=sn+e$ even when one polynomial vanishes.
The case $s=0$ cannot meet (2).
The lift has degree $D=2N$, is reciprocal and has both extreme coefficients one.
Thus the reciprocal roots give the same total positive logarithm as the original roots, including multiplicities.
In particular each has modulus at most $e^{m(P)}$.

Failure of every absolute threshold gives a sequence with $\eta=W/s\to0$, hence $s,D\to\infty$.
Since $\eta^2=lD\log D/s^2\ge2l n\log D/s$, the estimate $n\log D=o(s)$ holds even with growing $l$.
All the following estimates are uniform along such sequences.

The theorem of C1004 v5 fixes the multiplicity bound and assumes shrinking measure.
I checked the layer calculation anew for (6).
A layer consists of complete separable irreducible root sets of the monic integral reverse, so its root polynomial is monic integral by Gauss's lemma.
Write $M_\beta=\max(1,|\beta|)$ and $v=w_\beta\overline{w_\gamma}$.
The difference $|1-\rho v|^2-\rho|1-v|^2$ equals $(1-\rho)(1-\rho|v|^2)\ge0$.
Before smoothing, $|1-v|$ equals $|\beta-\gamma|/(M_\beta M_\gamma)$ across the circle and the squared excess on the same side is $(1-|w_\beta|^2)(1-|w_\gamma|^2)$.
The product of distances over ordered pairs of distinct roots in a layer of size $d$ is the absolute discriminant, at least one even for $d=1$.
Expanding the negative logarithms at $\rho=1-1/D$ therefore bounds the weighted square sum by
$$
 d\log D+\tfrac12 d(d-1)|\log\rho|+2(d-1)m(P).
$$
Here the diagonal costs at most $\log D$ per root and the layer's exterior logarithms sum to at most $m(P)$.
Since $\sum d=D$, $\sum d(d-1)\le D(D-1)$ and $|\log\rho|\le1/(D-1)$, the sum over layers is $O(D\log D)$.
Cauchy–Schwarz costs a single factor $l$ and $\rho^D\ge1/4$ removes the weights through $D$.
At positive indices $\theta P/P$ has coefficients $-\sum_\beta\beta^j$.
For $y=\log|\beta|>0$ the reflection changes the power by modulus $e^{jy}-e^{-jy}\le2jy e^{jm(P)}$, giving the other estimate in (6).

After cancellation each exterior factor of $J$ has circle modulus $|\beta|$ and its pole is strictly outside the disk.
The empty product covers zero measure.
Uniform convergence for each polynomial gives $\sum_i|J_i|^2=e^{2m(P)}$ by orthogonality.
No common radius beyond one is needed.
In (7) the convolution with the reflected powers costs at most
$$
 \left(\sum_{j=1}^k |p_j|^2/j\right)^{1/2}
 \left(\sum_{j=1}^k j|J_{k-j}|^2\right)^{1/2}
 \ll W\sqrt k .
$$
The two remaining terms cost at most $ke^{m(P)}$ and $2\sqrt k e^{m(P)}$, absorbed for $k\le D$ since $W^2\ge D\log2$.
The bound of two for the coefficients of $\theta L/L$ includes the double roots at $a=\pm2$.
The coefficient of $JT$ at the first possible index $k$ in (8) is $kc$ because $J_0=1$.

### Degree divisible by the inner degree

Write $u_j=[z^j]u$.
For $e=0$ the first index $1\le j<n-1$ with $u_j\ne0$ would give $|su_j|\ge s$ in a nonconstant coefficient, contrary to (8).
Reciprocity pairs the remaining indices $n-1,n+1$ and the middle coefficient can be removed by an integral translation.
This gives exactly $U=C_n+aX$.
At $n-1$ and $n$, (7) with $L=1$ bounds $(n-1)m$ and $nc+J_1(n-1)m$ by $O(W\sqrt n)$, where $m=sa+b$.
At $k=2n-2$ the only earlier logarithmic terms have indices among $n-1,n,n+1$.
Each contributes $O(W\sqrt n)$ after differentiation and convolution, giving $|[z^k]\log P|\ll W/\sqrt n$.
The coefficient of $P$ there is $\binom{s}{2}a^2+(s-1)ab+\mathbf1_{n=3}m$ and the logarithm subtracts $m^2/2$.
Substitution of $b=m-sa$ gives (9), with the coincident linear term counted once at $n=3$.
For $|a|\ge1$, division by $s^2a^2$ gives $-1/2+o(1)$ uniformly since $m=o(s)$.
This proves the claimed contradiction with room for the factor $1/4$.

### Degree one above a multiple of the inner degree

With $q=[Y^{s-1}]B/s$ the changes are $U\mapsto U+q$ and $F(Y)\mapsto F(Y-q)$ for $F=A,B$.
The new coefficient of $Y^{s-1}$ in $B$ is zero and $a=-[Y^s]A$ remains an integer.
Only $u_n$ changes, so every $u_j$ below $n$ stays integral.
The leading factor is $z(x-a)=1-az+z^2$.
The next term from $A$ starts at $n+1$ and the remaining terms from $XB$ start no earlier than $2n$, giving (10).
For $|a|\le2$, (8) applied to $P/L$ rules out the first nonzero coefficient at any $1\le j<n$.
For $|a|\ge3$, taking the formal power with $h=1/s$ cancels $u$ from the linear correction because $u(u^{s-1}/u^s)=1$.
Thus $L^{1-h}P^h=Lu+hc z^{n+1}+O(z^{2n})$.
The paired indices $3,2n-1$ of $Lu$ avoid $n+1$ and lie below $2n$ even for $n=3$.
The middle coefficient may be rational in this case and reciprocity still gives (11).

For either sign of $a$, $d_j$ has sign $(\operatorname{sgn}\gamma)^j$ and $a d_{j-1}=d_j+d_{j-2}$.
The nonlinear terms of the exponential for $L^{-h}$ are majorized at order $j$ by
$$
 g^j\frac{2h}{j}\left(\exp\left(2h\sum_{i=1}^{j-1}1/i\right)-1\right).
$$
Since $hk\log(2k)=o(1)$, multiplication by $L$ costs an absolute factor in the error bound of (12) for $3\le j\le k$.
Indeed $|a|\le2g$ and $j/(j-2)\le3$.
The linear coefficient in $h$ is $d_j/j-a d_{j-1}/(j-1)+d_{j-2}/(j-2)$, with the negative leading sign in (12).
The error relative to $hg^j/j^2$ is $O(hj\log(2j))=o(1)$ uniformly.

Put $g_0=(3+\sqrt5)/2$.
In (12) the ratio of the second modulus to the first is at most $g_0^{-2}(1+g_0^{-2})j/(j-2)<0.17j/(j-2)$.
The two terms have opposite signs.
This gives the upper estimate for all $j\ge3$ through $k$ and leaves more than $0.70$ of the leading scale $hg^k/(k(k-1))$ eventually for $k\ge5$.
Since $1+g_0^{-6}<1.004$, the stated upper bound $1.01hg^3/6$ also holds eventually.
The ratio of these last bounds at $k=5$ is at most $1.01\cdot20/(0.70\cdot6g_0^2)<0.702$ and its successive multiplier is $(k+1)/((k-1)g)<1$.
This verifies separation in (13) for both signs.
The low coefficients are $1,-(1-h)a,(1-h)(1-ha^2/2)$.

On $|z|=r_0=3/4$, put $v=r_0e^{1/100}<1$.
The branch of $\log P$ at zero is regular on a larger disk.
Through $D$ the absolute sum is bounded by a constant times $W\sum_{j\ge1}r_0^j/\sqrt j + m(P)\sum_{j\ge1}v^j$ by (6).
The remaining sum is bounded by $\sum_{j>D}v^j$ since $D/j<1$.
Thus $h\log P=O(\eta)$ there and coefficient extraction from $P^h-1$ proves (14) for every positive index.

For $1\le j\le k/2$ the squared ratio in the convolution sum is at most four.
Thus the terms with $1\le j\le k-3$ cost $O(\eta h g^k/k^2)$ once the geometric tail is included.
The tail of the numerical sum for $j>k/2$ is $O(k^2(1.96)^{-k/2})$ since $r_0g\ge r_0g_0>1.96$.
Terms with $f_0,f_1,f_2$ at either index cost $O(\eta r_0^{-k}(g+hg^2))$.
The $hg^2$ part relative to $hg^k/k^2$ is $O(\eta k^2r_0^{-2}(r_0g)^{2-k})=O(\eta)$.
After absorbing both small errors, (11) forces $(r_0g)^{k-1}\ll k^2\eta s$.
If $k>2\log s$ infinitely often, taking logs and dividing by $k$ gives $\log(1.96)\le1/2+o(1)$, a contradiction.
Hence (15) follows from $k-1=2(n-1)$ and $k\sqrt{s}\,r_0^{-k/2}\ll(\log s)s^{1/2+\log(4/3)}=o(s)$.

At a first nonconstant index $j<n$, the coefficient of $\theta\log L$ is $-d_j$, giving the plus sign on the right of the final recurrence.
After division by $sj$ the right side is $O(\eta/\sqrt j+s^{0.02-1}+g^{n-1}/s)=o(1)$ uniformly.
Integrality rules this out.
In both ranges of $a$, symmetry leaves only the two extreme coefficients and the middle one.
Undoing the shift gives $U=C_n+b$ with $b$ integral by the original coefficients.
The contradiction in each degree class yields a single absolute $K$.

### Rotation, common factors and records

Translation of the outer arguments by $b$ preserves the specified denominator value.
The common value of $C_n(x_i)$ makes the three evaluations affine in $x_i$, so both their constant and linear parts cancel in the cyclic sum.
Multiplication by $z^{N+1}$ gives the nonzero multipliers $\zeta_i^{-N}(\zeta_j^{-1}-\zeta_k^{-1})$ in front of the displayed $A_i$.
At $z_*$ the binomials are nonzero and $x_i=t$ would force $\zeta_i z_*=z_*$ or $z_*^{-1}$.
For $i=1,2$ both possibilities are excluded.
The other two evaluations are $(x_i-t)B(C_n(t))\ne0$, so only the first entry vanishes.
The full relation would propagate any proportionality to all three entries.

Reversal makes each polynomial monic over the algebraic integers.
Taking the minimum root multiplicities and the remaining sublists gives algebraic integer coefficients after reversing back, with constant terms one.
Uniqueness of the normalized gcd and polynomial division keep all coefficients in $\mathbb Q(\mu_n)$.
The residual entries have gcd one, retain the relation and distinct directions, and the first retains the nonzero nontorsion root.
Their joint degree over $\mathbb Q(\mu_\infty)$ is one, regardless of the conductor.
At every coefficient embedding the phases remain roots of unity, so the three rotated copies of $P$ each have measure $m(P)$ and the binomials have measure zero.
The removed factor has nonnegative measure by its constant term, so the maximum of the residual sums is at most $3m(P)$.
The zero alternative in C978 v8 is impossible, giving the asserted $\min(1/100,\epsilon_1/3)$ after including larger measures.

Positive measure for the monic lift supplies an off-circle root and hence a trace outside $[-2,2]$.
For a coprime pair a zero denominator there would give a common zero.
At fixed $n$ and bounded $l$, $D=2sn+O(1)$ makes the degree condition automatic for large $s$.
The common factor qualification matters since for any nonzero trace polynomial $A$ the identity $(A\circ C_n)^\sharp(z)=A^\sharp(z^n)$ preserves measure by the circle integral.
For degree two the even and odd decomposition works for every trace polynomial and only two rotations are available.

For shrinking strict records the coefficient bounds $2\binom{D}{j}$ at $m(P)\le\log 2$ give finiteness in bounded degree, hence $D\to\infty$.
Removing a zero root preserves measure, and a proper integral factorization would give a positive competitor of smaller degree by additivity and nonnegativity.
Smyth's strict bound applies eventually to the monic minimum since $e^{m(P)}<\theta_0$ and neither sign of one can be a root.
Reciprocity pairs distinct inverse roots, separability gives $l=1$, and the basis $1,C_1,\ldots,C_N$ gives the monic integral trace.
For a root $\alpha$, set $F=\mathbb Q(\alpha)$, $H=\mathbb Q(\alpha^n)$ and $\gamma=\mathrm N_{F/H}\alpha$.
Over each embedding of $H$ the extensions give the same modulus of $\alpha$, so $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|$ for each such embedding $\tau$.
Consequently $m(P)=[H:\mathbb Q(\gamma)]m(\gamma)$, where $m(\gamma)$ uses its monic minimal polynomial.
If $H$ were proper, the algebraic integer $\gamma$ would give a competitor of smaller degree with positive measure at most $m(P)$.
Thus distinct conjugates have distinct $n$th powers for every $n$.

On the tail below the gap, (2) would force every exterior trace to annihilate the denominator.
At one such trace the numerator then vanishes too, including when $B=0$.
All $n$ rotations of a lift root would be distinct conjugates with the same $n$th power.
This contradiction gives $s<K\sqrt{2N\log(2N)}$ simultaneously for every representation in question.
For $N\ge2$ it follows that $n>(2\sqrt2 K)^{-1}\sqrt{N/\log(2N)}$.
The argument leaves larger inner degrees unrestricted and gives no conclusion on the unrestricted Lehmer problem.

### Input evidence and limits

I found the source coverage adequate for these uses.
Den09 supplies the probability integral and Hay59 gives centered Jensen after removing zeros at the origin.
Adding the interior corrections to the logarithm of the absolute constant term gives the stated root sum with the leading coefficient, including integrable boundary zeros.
I used the recorded source inspections for this formula, primitive products, the zero case and Smyth's threshold.
I did not reopen the original publications.

I checked the cited C decisions and the applicable passages of their reviews after my initial mathematical assessment.
With LF endings and one final LF, the texts before assessment history match the reviewed hashes for C1004 v5, C1019 v1 and v4, C933 v35 and C978 v7 and v8.
In particular the v7 extraction required by R2671 is the one reviewed in R2670 and adopted in v7.
It gives strict rank increase, generation and simultaneous substitutions even with bounded discrepancy at rank zero.
I rely on the reviewed C978 v8 theorem at that scope.
I checked the adapted factorization, layer bounds, rotations and norm descent directly.
This review does not repeat the full upstream proof chain or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v5 context](../../claims/Yin_C_G1019_v5.md#origin) | I checked the comparison with the polynomial case and the role of the two coefficient blocks. |
| [Finding](#finding) | [C1019 v5 statement](../../claims/Yin_C_G1019_v5.md#statement) | I checked (1) through (5), the quantifiers, normalization, examples and limits. |
| [Finding](#finding) | [Reflected moments and coefficients](../../claims/Yin_C_G1019_v5.md#coefficients) | I checked the sequence reduction and (6) through (8) with variable degrees and multiplicities. |
| [Finding](#finding) | [Divisible degree](../../claims/Yin_C_G1019_v5.md#multiple) | I checked the translation, all earlier terms in the convolution and the collision at degree four in (9). |
| [Finding](#finding) | [Linear leading factor](../../claims/Yin_C_G1019_v5.md#one) | I checked the rational shift, surviving integrality, both ranges of the linear coefficient and (10) through (11). |
| [Finding](#finding) | [Separation of coefficients](../../claims/Yin_C_G1019_v5.md#separation) | I checked (12) through (15), the signs, constants, sums, uniform errors and the concluding recurrence. |
| [Finding](#finding) | [Gap and records](../../claims/Yin_C_G1019_v5.md#rotation) | I checked the relation, common division, field and embedding bounds, both denominator cases and the uniform record consequence. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv:0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [C1004 v5 hypotheses](../../claims/Yin_C_G1004_v5.md#statement) | I identified the fixed multiplicity and vanishing measure assumptions of the earlier theorem. |
| [Finding](#finding) | [C1004 v5 layers](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected pair inequality and the extension of the square sum to the present parameters. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 on pages 162–163 for the monic integral layer factors. |
| [Finding](#finding) | [C475 v1 factorization](../../claims/Yin_C_G0475_v1.md#statement) | I compared the normalization of the exterior factors for a minimal polynomial of positive measure. |
| [Finding](#finding) | [C475 v1 equation (1)](../../claims/Yin_C_G0475_v1.md#finite-inner-compression-exact-rank) | I checked the pole locations and the change to constant term one for the full product. |
| [Finding](#finding) | [C1019 v4 rotations](../../claims/Yin_C_G1019_v4.md#rotation) | I checked the multipliers in (9) with the whole monic trace and the specified nonvanishing denominator. |
| [Finding](#finding) | [C978 v8 gap](../../claims/Yin_C_G0978_v8.md#statement) | I checked every hypothesis of (1), the embedding maximum, relative degree one and the zero alternative. |
| [Finding](#finding) | [C978 v8 common factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked integral normalized division, descent to the coefficient field and retention of the selected root. |
| [Finding](#finding) | [C978 v8 decision](../../claims/Yin_C_G0978_v8.md#decision-gap) | I checked the selection of the reviewed theorem and its dependence on the later extraction. |
| [Finding](#finding) | [C978 v7 extraction](../../claims/Yin_C_G0978_v7.md#statement) | I checked the rank, generation and order conclusions needed in the qualification of R2671. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the scope of the common thresholds for specialization and characters. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | I checked the adoption of the version inspected in R2670. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the recorded scope of the Kronecker criterion on printed page 322 of arXiv:math/0701397v2. |
| [Finding](#finding) | [Smy08 U001 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the zero case for a nonzero algebraic integer and the distinction between total measure and absolute height. |
| [Finding](#finding) | [C1019 v1 comparison](../../claims/Yin_C_G1019_v1.md#statement) | I checked the scope of the earlier polynomial fixed point statement. |
| [Finding](#finding) | [C1019 v1 critical values](../../claims/Yin_C_G1019_v1.md#inner) | I checked the grouping by outer critical value in (3) as context only. |
| [Finding](#finding) | [C1019 v1 trace](../../claims/Yin_C_G1019_v1.md#records) | I checked the inverse pairing and integral trace basis on the record tail. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality in (9), separability and the obstruction to every power degree drop. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed page 169 and the exclusions of zero and one. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection on pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) and the use of a single degree drop against strict minimality. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the reviewed v8 hash, the zero case, the cost bound and the stated condition on v7. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked the matching v7 hash and coverage of the extraction and simultaneous substitutions. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I checked the earlier coverage of layer discriminants and multiplicity costs. |
| [Finding](#finding) | [R687](Yin_R_G0687_v1.md#whole-compression-independent-finding) | I checked the earlier normalization and exterior factors at their original scope. |
| [Finding](#finding) | [R3121](Yin_R_G3121_v1.md#finding) | I checked the earlier scope of the nonvanishing and common division argument. |
| [Finding](#finding) | [R3123](Yin_R_G3123_v1.md#finding) | I checked the earlier rotation scalars and the bound at every embedding. |
| [Finding](#finding) | [R3113](Yin_R_G3113_v1.md#finding) | I checked the scope of the integral trace conversion. |
| [Finding](#finding) | [R3114](Yin_R_G3114_v1.md#finding) | I checked the earlier reciprocity and parity argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the power degree conclusion for strict records. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope of the norm product in C231 v1. |
