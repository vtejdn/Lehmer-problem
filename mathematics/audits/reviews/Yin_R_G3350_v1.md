---
author: Yin
---
# Independent review of the truncated mean and phase moments in C1028 v21

## Finding

I found **no mathematical gap** in (3), (5) or the bounded-measure consequence of [C1028 v21](../../claims/Yin_C_G1028_v21.md#statement) at the source scopes below.
The general large-modulus case of (3) uses the asymmetric height estimate.
The phase assertion (5) holds in both ranges without that estimate or the cutoff on positive measure.

I completed this intermediate review at 2027-01-01T14:50 UTC for Sheng Yin, the human author of this record.
I reviewed the entire working file `mathematics/claims/Yin_C_G1028_v21.md` at SHA-256 `984EA80DDBAC7A52554CAF05F01E2CB2B94B9DC5F536AC1C66ED0BAFC35A6C3B`.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, review questions, objective and startup facts from the responsible agent.
I first formed my findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the applicable fixed decisions, review findings, bindings and local source evidence.
No proposer dialogue or defense entered the review.
The finding concerns this necessary condition in the individual G0001 investigation under the common G0002 objective and makes no Task decision.

### Heights and the two uses of the mean

With probability arclength, removing a monomial at zero preserves the integral and centered Jensen gives the total natural logarithmic measure including the log modulus of the leading coefficient.
Circle zeros contribute integrable singularities.
In particular $h(\gamma)=\mu/d$ at each of the $d$ distinct conjugates, which are nontorsion units.
Counting both complex embeddings and weighting integer finite orders by $\omega_{\mathfrak p}$ gives the product formula and $\sum_{\mathfrak p\mid M}\omega_{\mathfrak p}a_{\mathfrak p}=u$.
Under field extension the finite contributions scale by the relative ramification index times residue degree before normalization.

Factoring out $G$ gives the absolute polynomial height of $G$, the mean positive logarithm of the quotient at infinity and the positive finite Gauss norm terms.
All three are nonnegative by the product formula, the root formula and multiplicativity of the finite norm.
The full pole set forces $P\mid G$ after a Laurent shift, so additivity gives $\mu\le H$ even for a presentation with common factors.
For fixed $\delta,\epsilon,A_0$, unbounded deficit in (3) forces $d\to\infty$ along a subsequence and $e^{8H}=o(\log x)$.
We can keep one modulus range throughout, putting equality in the explicit range.

For $G_0=\{\gamma:h(c_\gamma)\le u\}$ the exact cost in (1) is
$$
  \sum_{\gamma\in G_0}h(c_\gamma)+(d-\#G_0)u\le d u^{1-\epsilon}.
$$
Thus at most $d u^{-\epsilon}$ points are discarded.
Also $u^{1-\epsilon}<u$ eventually, so a term at most the mean must give an actual coefficient of height at most $u^{1-\epsilon}$.
The first observation controls an aggregate loss and the second supplies a single point for descent.

### The short relation and the changed exponents

In the explicit range the common box at height $H$ gives $s=\exp(O(\kappa^2))=x^{o(1)}$ and joint coefficient height at most $2sH$.
The rational divisor $P$ of $V$ divides every coefficient conjugate of $V$.
Pivot minors in their span give an integral multiple of $P$ of log length at most $J_0=1+\log s+\log(s!)+2s^2H$ on the same positions.
For a minimal vanishing subsum, the shifted upper part at any gap $b$ has nonzero integer norm of absolute value at most $\exp(dJ_0-b\mu)$.
This gives span at most $dW_0$ with $W_0=(s-1)J_0/\mu\le x^{3+o(1)}$ by Vou96.

Choosing a minimal rational dependence within those positions makes every rational combination on nonempty proper support with nonzero coefficients nonvanishing at $\alpha$.
After shifting the minimum to zero, the vector of signed maximal minors is a nonzero algebraic integer multiple of the primitive coefficient vector of $L$, since an integral combination of its coefficients is one.
Averaging the determinant bound over the conjugates gives log length at most $J_1=\log(s!)+(s-1)^2J_0$.
Consequently $J_2=J_1+W_0\mu=x^{o(1)}$ works for the proper subsum norms in v10.
The support of $XL'$ is proper and nonempty, proving simplicity on every conjugate.

For $B=\lfloor M^{1/(2s)}\rfloor$, simultaneous approximation gives $1\le j\le B^{s-1}$ and residues $r_i\equiv je_i\bmod M$ of size at most $M/B$, with $r_0=0$.
If all vanish, $M/\gcd(M,j)>W_0$ divides every exponent, contradicting the full degree of that power by division of the exponents.
The resulting polynomial with coefficients $r_i b_i$ therefore has nonzero norm at $\alpha$.
Its congruence to $jXL'$ bounds the sum of truncated derivative valuations with content retained, even when $j$ is a nonunit.
The log norm is at most $d(u-\log B+J_2)\le du-du/(3s)$ since $s(J_2+\log 2)=o(u)$.
This verifies (6) independently of the prescribed coefficients.

The projection in v19 applies to the product of the three lifts at precision $x^{-10}$.
For an excess denominator factor, a collision with another factor charges its specialized multiplicity to the radical quotient.
Without a collision the pole order exceeds the corresponding order of the lifted relation, which excludes $\Omega$ and charges at least this multiplicity to the other pole budget.
The factor height is thus at most $2x^{-10}+A_0(\log x)^{-3/2}$.
The sharper bound $\log(2+Z)=O(\kappa\log x)=o((\log x)^{3/2})$ from v19 (12) makes this smaller than $\log 2/(192\log(2+Z))$, the lower bound when the support differences have rank at least two.
The fixed support coset in each primitive direction supplies one sparse multiple of $D_i$ with all multiplicities and a second position on the line, giving fewer than $s$ directions.

Shortening preserves the signed differences up to $T_0$ and keeps every larger distance above $T_0$.
As $dW_0<T_0$, the lifted relation remains a translate of $L$.
The bound for the new vector gives $\log(2+N/d)\le\log(2+u)+x^{o(1)}\le2x^{\delta/3}$ eventually, with each oriented $T_i$ between one and $N$.
This construction uses the original pole orders and other pole budget before any test of a leading coefficient.

### Orders at all roots and leading terms on the retained set

Each connected block translates as a whole even if the blocks change order.
A nonzero row has order less than $s$ at a nonzero point by the Vandermonde determinant on exponents.
For either translation list, at derivative order $i$ below the row order the terms differentiating a translating monomial vanish once the lower block derivatives vanish.
The remaining row uses only internal exponents and has coefficient height at most $2sH+i\log(1+sT_0)$ when nonzero.
A nonzero prefix at a gap $b$ in a vanishing row would give $b\mu/d$ at most this height plus $\log s$ by the product formula at the unit.
Here $\log(1+sT_0)=O(x)$ and $T_0\mu/d\gg(1+u)x^7$.
Each separated partial sum therefore vanishes, and disjoint supports handle an identically zero derivative row.
Induction gives the minimum of the block orders for both lists, with a zero block assigned infinite order.
In particular orders $l-1,l$ of the two rows survive at every root.

For $\theta=X\,d/dX$ the first nonzero Taylor coefficient of a row of order $r$ in $X=\gamma(1+t)$ is $\theta^r C(\gamma)/r!$.
Thus the mixed identity is $c_\gamma\theta^l V(\gamma)=Ml\theta^{l-1}U(\gamma)$.
On $G_0$ the additional height cost $h(c_\gamma)+u$ is at most $2u$, so v19 (16) with its factor $2s^2$ still holds.
The gap argument splits this identity block by block before retranslation.
This proves the coefficient assertion for $G_0$, including equality at the cutoff, without imposing it elsewhere.

### The weighted loss and the quotient length

Cancellation after substitution gives $P D_*$ as reduced denominator up to a Laurent unit, with $D_*(\gamma)\ne0$ and $D_*\mid(L/P)D$.
With primitive local denominator the least clearing exponent of the numerator satisfies
$$
 r_{\mathfrak p}\log\mathrm N\mathfrak p
 =\log^+\|f_*\|_{\mathfrak p}=\log^+\|f\|_{\mathfrak p}.
$$
The two coefficient lists are preserved, so the original height decomposition bounds $\sum\omega_{\mathfrak p}r_{\mathfrak p}$ over primes above $M$ by $H$.
This step requires no comparison of the new archimedean integrals.

At a retained root the factor $\gamma$ in $MN_{\mathfrak p}(\gamma)=c_\gamma\gamma P'(\gamma)D_{*,\mathfrak p}(\gamma)$ is a unit.
Monic division makes $L/P$ integral, and the primitive local divisor divides $(L/P)D_{\mathfrak p}$ integrally by the Gauss norm.
Using $L'(\gamma)=P'(\gamma)(L/P)(\gamma)$ gives the lower bound $a_{\mathfrak p}-r_{\mathfrak p}-v_{\mathfrak p}(c_\gamma)^+$ for the sum of the two valuations.
Truncating each at $a_{\mathfrak p}$ preserves this bound since both are nonnegative and the bound is at most $a_{\mathfrak p}$, even at a zero of $D_{\mathfrak p}$.
The weighted positive orders of $c_\gamma$ cost at most $h(c_\gamma^{-1})=h(c_\gamma)$.
For a discarded root nonnegativity alone loses $\sum\omega_{\mathfrak p}a_{\mathfrak p}=u$ once.
The total clearing cost is at most $(\#G_0)H\le dH$, proving (7) with the exact truncated sum.

For $k=\lceil x\rceil$ the evaluation cokernel has length $v_{\mathfrak p}(\Delta)$ for the Vandermonde determinant $\Delta$.
Taking $D_{\mathfrak p}^k$ modulo the uniformizer to power $ka_{\mathfrak p}$ multiplies the target length by $k$, and the filtration by powers bounds the source length by $k$ times the length for $D_{\mathfrak p}$ at this larger modulus.
Applying this once to the product costs at most $(dx+2(d-1)\mu)/(2k)=O(d)$ globally, including primes with colliding reductions.
Lengths are subadditive and the empty product contributes zero.
In v10 (10) use $L,W_0,J_2,M^k$ and $B_0=\lceil\exp(x^{\delta/2})\rceil$.
Only the two width terms acquire $k$ after division by $du$.
Their logarithms are bounded above by $-x+x^{\delta/2+o(1)}$ and $-x^{\delta/2}+2x^{\delta/3}+x^{o(1)}$.
The remaining fraction is at most $x^{-\delta/2+o(1)}$.
Thus each direction costs $o(du/s^2)$ even for $\delta=1$.
Since $s(H+1)/u+s u^{-\epsilon}=o(1)$, the total errors are $o(du/s)$, contradicting (6) and (7).

### Descent at one pole in the large range

Here $\log u\ge x^{\delta/3}/2$ eventually and $0<\mu\le\mu_0$.
Choose the single coefficient supplied by the mean.
Inverting the quotient replaces the order and sign $-1,-1$ by $1,1$ and the multiplier by $c_\gamma^{-1}$, preserving both heights.
The quotient has a pole before inversion and hence is nonconstant.
For the inverted rows the leading identity is $j!\theta^i U(\gamma)=M i!c_\gamma^{-1}\theta^j V(\gamma)\ne0$ with $i-j=1$.
The block argument of v20 (14) uses $T_1h_0\gg C_1J_0^2\log^4(3dJ_0)$ for $h_0=\mu/d$ and $J_0=1+2s_0H+s_0$ in that argument.
This dominates its internal derivative costs and precedes absorption of the multiplier.
Only internal exponents up to $s_0T_1$ enter the derivative multipliers in (15), and multiplying one row by the inverse coefficient costs at most $h(c_\gamma)$.

Automorphisms fixing $K_0=\mathbb Q(\gamma)$ preserve the labelled linear relation.
Normalizing a basis of the conjugate span to the identity on pivot columns makes every entry fixed by this subgroup.
Some normalized row has nonzero first evaluation since the initial pair does.
For rank $p\le2s_0$, the signed minors cost at most $pJ_1+\log(p!)$, with the common denominator removed by the product formula.
This yields $B(\gamma)=MA(\gamma)\ne0$ over $K_0$ in the same box.
Since $k^2=o(\log x)$, $s_0=\exp(O(k^2))$, $\log(2+T_1)\ll1+x+k^2$ and $1+x=u^{o(1)}$, the bound with term count is
$$
 J\le u^{1-\epsilon+o(1)}+u^{o(1)}\le u^{1-\epsilon/2}.
$$
I used the estimates in the proof of v20 (4), since the unspecified constant in v20 (2) could absorb the saving in the exponent.

A minimal mixed vanishing list exists because $A(\gamma)\ne0$.
It makes each nonempty selection within one row nonzero, including after simultaneous transport of point and coefficients.
Normalizing one retained coefficient to one gives nonnegative local costs with mean sum at most $J$ as in v20 (6).
The value pair has projective height $u$, and each gap in the mixed list costs at most $u+J$ by the nonzero prefix argument.
Hence $u-J\le W_1h_0\le(q-1)(u+J)$, even with overlapping row positions.
In particular $W_1\ge u/2$ since $h_0\le1$.

The inequality $e^{20k}=o(\log u)$ gives $L_*\to\infty$ and $\log S_{2n_0+1}\ll e^{20k}L_*=o(\log u)$.
Also $\log q=O(k^2)=o(\log S_0)$.
Every fixed power of every scale is $u^{o(1)}$ uniformly in its index, including powers involving $a_*=32^{18}$.
The reserve $u^{-\epsilon/2}$ in $J/u$ absorbs these factors.

### Auxiliary roots and the first comparison

For $z\ne0,1$ in a field $E$, the excess in ND26 is the mean of $\log^-|1-\sigma z|$ plus the nonnegative finite contributions from orders of $z-1$ beyond one.
Thus v20 (8) bounds the required mean with the full factor $r^{a_*}$ on both $(1+\log [E:\mathbb Q])^{a_*}$ and $\delta_E$.
The support cost $\rho_E(z)\le2h(z)$ counts a finite prime once regardless of sign.
The relative power basis of degree $b$ has projective height $(b-1)h(\xi)$, giving the increment $\log b+2(b-1)h(\xi)$ in the normalized log discriminant even for nonintegral $\xi$.

With $\eta=S_0^{-a_*-6}$ the cube argument gives $T\le\lceil2n_0R/\eta\rceil^{n_0}=u^{o(1)}$.
Rounding $W_1/T$ to $M_1$ costs at most $T/2$ per exponent, absorbed by $\eta W_1/T$ since $T^2/\eta=u^{o(1)}$.
The auxiliary polynomial has degree at most $T$ and is nonzero at zero and at $\gamma^{M_1}$ by minimality.
The residual exponents are bounded by $2\eta W_1/T$.
The mean absolute log radius is $2h_0$, and there is no finite increase from unit powers.
This bounds the constant coefficient height and separately the sum of all root heights with multiplicities by $H_1=J+4\eta W_1h_0/T$ via the product formula and Jensen.

Apply the estimate at $r=\lceil S_0\rceil$ separately to $\gamma^{M_1}/\xi$ in $K_0(\xi)$ for each root.
These values avoid zero and one.
The degrees are at most $dT$, the discriminant terms at most $1+x+2\mu+\log T+2T h(\xi)$, and the finite support costs at most $2h(\xi)$.
Only the complex averages need transfer to a common splitting field.
The discriminant contributions involving $h(\xi)$ sum to at most $2T H_1$.
Using $TM_1\le2W_1$ and $W_1h_0\le2qu$ gives
$$
 \frac{W_1h_0}{S_0}=o(u),\qquad
 S_0^{a_*}T(2+x+\log T)^{a_*}=u^{o(1)},\qquad
 S_0^{a_*}TH_1\le u^{1-\epsilon/2+o(1)}+8q u S_0^{-6}=o(u).
$$
The last bound controls the constant and $S_0^3H_1$ terms as well.
This proves the required $o(u)$ mean in v20 (9), including a constant auxiliary polynomial.

### Transported leading terms and the second comparison

At $\bigl|\log|\sigma\gamma|\bigr|\le u/(4W_1)$ the shifted first row has log modulus at most $J_\sigma-3u/4$.
The fraction with $J_\sigma>u/4$ is at most $4J/u$, so (9) of v20 excludes this central interval except on a fraction $o(1)$.
At most one eighth exceed $16h_0$ in absolute log radius.
Choosing the more frequent sign and inverting point and variable together if necessary gives at least $d/3$ embeddings in $[h_0/(8q),16h_0]$ for the log radius.

The $n_0+1$ alternate intervals in v20 must include one empty for both rows.
Otherwise the selected vectors would have a nontrivial relation with coefficients bounded by $(2n_0R)^{n_0}$, impossible by the spacing factor $S_0^9$ and $\log((n_0+1)(2n_0R)^{n_0})=O(k^2)$.
For that scale $S$, the leading selections have height at most $H_2=J+u/S^{10}$ and are nonzero.
With $\lambda=u/(100qS)$ we have $\lambda\to\infty$ and $H_2/\lambda=100qSJ/u+100q/S^9=o(1)$.
Deleting the exceptional fractions bounded by $(J+2H_2)/\lambda$ leaves at least $d/4$ embeddings.
The relative tail in either row is at most $\exp(2\lambda-u/(8qS))=e^{-10.5\lambda}$.
Thus the transported leading ratio $z_0$ divided by $M$ is $1+O(e^{-10\lambda})$ there.
Its exponent difference $a=b_B-b_A$ satisfies $u/32\le a h_0\le W_1h_0$ by the upper radius bound and the span.

Since $z_0$ lies in the point field, its fibers on the orbit have common size $b$ and each fiber product has degree at most $d/b$ and height at most $bh_0$.
If $b\ge d/10$, this unit has degree at most ten and total measure at most $\mu_0$, hence height zero by the strict choice of the cutoff.
Comparing four leading values within a fiber and multiplying over its members would give $ba h_0\le4bH_2$, impossible.
Thus at least $(d/4)(d/4-d/10)>d^2/40$ good ordered pairs have distinct images.
One orbit of such distinct-image pairs has good fraction at least $1/40$.
Its pair field has uniformly weighted embeddings since the two points generate it.

The quotient $z$ of these images belongs to that field and avoids zero and one.
The mean of $\log^-|1-\sigma z|$ is $\gg\lambda$ by the good fraction.
The degree is at most $d^2$, the normalized log discriminant at most $2(1+x)+4\mu$, the height at most $2a h_0+4H_2$, and the finite support cost at most $8H_2$ from the four transported values.
With $r=\lceil S^2\rceil$ the upper bound divided by $\lambda$ is
$$
 O\left(\frac{q^2}{S}+\frac{qS^7J}{u}+\frac{q}{S^3}
             +\frac{qS^{2a_*+1}(2+x)^{a_*}}u\right)=o(1).
$$
This proves the contradiction without introducing the original coefficient field into either discriminant estimate.

### Phase moments

For the distinct units in (4), $Df$ has degree at most $n$.
The coefficient of $X^j$ in $f$ for $1\le j\le n$ is the negative moment divided by $M$, and the constant term vanishes.
Multiplication by integral $D$ proves integrality through the full degree of $Df$.
Every pole is simple with coefficient $w_y/M$ in the specified coordinate.
Monicity gives finite pair maxima one, and averaging the root formula gives $T(Df,D)=W+\mathbb E_\sigma I(f^\sigma)$.

Dividing the entire sum once by $1+n/M$ leaves a constant of modulus at most one and at most eight signed real or imaginary kernel groups after separating inside and outside points.
Each group uses nonnegative coefficients of sum at most one because every conjugate of a phase has modulus one.
For its kernel $K$, nonnegative real part gives $\log^+|K|\le\log|1+K|$ at regular boundary points.
The mean on the right is $\log(1+K(0))\le\log2$ by Jensen on numerator and denominator, allowing boundary poles.
Bounding the sum by nine times the product of the maxima with one proves (9) before any restriction on $n$.

In the explicit range $h(w_\gamma)=0$ for every $\gamma\in\Omega$, and the other simple poles satisfy the height bound in (4).
Thus v19 (2) applies directly with no dependence on $\epsilon$.
In the other range v18 (4) applies because $\mu>0$ and degree preservation at $M$ separates all conjugates at every $N\mid M$.
Its small-cost argument for $n\le M\log u$ uses the omitted successive minimum above $\exp(u^{1/3})$ and a rounding saving $u^{2/3}$ against $u^{1/3+o(1)}$.
The resulting common cosets meet the hypotheses of v17 with parameters $1,1/4,1/2$.
Occupancy would give $W\ge M^{1/4}\mu>2M^{1/4}/\log^3(3d)$, incompatible with the small cost since $d\le n\le M\log u$.
For larger $n$, $\log(1+n/M)$ alone exceeds $\log\log u$.
Thus v18 imposes no extra restriction on $n$ or the prime factors of $M$ here.
From $\log u\ge x^{\delta/3}/2$ one gets $\log\log u\ge(\delta/3)\log x-\log 2$ and hence $\log\log\log\log M\ge\log\log x-O_\delta(1)$.
This gives the same coefficient $1/8$ in (5).
For bounded $\mu$, $W=\mu+\sum_{y\notin\Omega,\,y\in E}h(y)$ is bounded, so the diverging factor $(\log\log d)^{1/8}$ absorbs the additive one after exponentiation.
Neither range constructs moment assignments or proves an unrestricted Mahler gap.

### Source completeness and limits

I found the local evidence adequate for these uses.
The mathematical bodies of v18, v19 and v20 through their last prose newline match the digests in R3340, R3344 and R3348 respectively.
I used prior coverage for unchanged inputs and checked the altered estimates directly.
Den09 supplies the convention and Hay59 (1.2) supplies centered Jensen with the boundary argument despite the electronic display issue.
I used the recorded RS17 translate and inclusion checks and accepted the cited degree, lattice minimum, prime interval and individual height results at their recorded statement and applicability scopes.
This includes the Eve99 account of the rational relation bound for phases.
I did not re-audit the original publications, intersection theory, Henk's proof, the central binomial estimates, Mann's original proof or Voutier's determinant and numerical checks.

For the general large range I accepted Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, p. 6 with the exponent on p. 10 at the scope of ND26 U001 and R2337.
The files for ND26 U001, Ser26 U001 and R2334 match the digests recorded in R2337.
The substitute covering bound suffices independently of the unchecked sharper attribution on p. 7.
The range lemma allows arbitrary number fields, and the two tests use one Witt point and valuation sets fixed before choosing the tests.
The first gives decay on the second set, where elimination bounds the first coordinate and allows the constant-one test.
The range and vanishing declarations at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
I retain the assumptions on the reported build, export fidelity, correspondence to that release and external checkers with their trusted foundations.
I did not rebuild the formalization, verify the export directly, replay kernels or independently prove Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v21 origin](../../claims/Yin_C_G1028_v21.md#origin) | I checked the change from an individual cap and the separate phase argument. |
| [Finding](#finding) | [C1028 v21 statement](../../claims/Yin_C_G1028_v21.md#statement) | I checked (1) through (3), the common function, total measure, uniform constants and both alternatives. |
| [Finding](#finding) | [C1028 v21 phases](../../claims/Yin_C_G1028_v21.md#phases) | I checked (4), (5), the size conclusion and the hypotheses retained in this case. |
| [Finding](#finding) | [C1028 v21 moderate](../../claims/Yin_C_G1028_v21.md#moderate) | I checked the derivative saving, the two order tests and the restriction of the leading identity to the retained roots. |
| [Finding](#finding) | [C1028 v21 finite](../../claims/Yin_C_G1028_v21.md#finite) | I checked (7), the loss per root and the weighted length comparison at the larger modulus. |
| [Finding](#finding) | [C1028 v21 large](../../claims/Yin_C_G1028_v21.md#large) | I checked (8), the new cost after descent and both asymmetric comparisons for each fixed $0<\epsilon<1$. |
| [Finding](#finding) | [C1028 v21 independent](../../claims/Yin_C_G1028_v21.md#independent) | I checked (9), both modulus ranges, the iterated logarithms and the limits of the conclusion. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the height decomposition, extension weights, cancellation and finite Gauss norm. |
| [Finding](#finding) | [C904 v286 cut](../../claims/Yin_C_G0904_v286.md#cut) | I checked the two prefix bounds at a unit over a number field and their use on translated blocks. |
| [Finding](#finding) | [C1028 v19 statement](../../claims/Yin_C_G1028_v19.md#statement) | I compared the former cap with (1) and applied (2) directly to the phases in the explicit range. |
| [Finding](#finding) | [C1028 v19 relation](../../claims/Yin_C_G1028_v19.md#relation) | I checked (9) and (10), rational minimality, widths, norms and simple zeros. |
| [Finding](#finding) | [C1028 v19 derivative](../../claims/Yin_C_G1028_v19.md#derivative) | I checked (11) using every power degree and the fixed content of the derivative. |
| [Finding](#finding) | [C1028 v19 factors](../../claims/Yin_C_G1028_v19.md#factors) | I checked the collision and pole alternatives, the rank exclusion and the divisors with multiplicity. |
| [Finding](#finding) | [C1028 v19 move](../../claims/Yin_C_G1028_v19.md#move) | I checked the preservation of short differences, the lifted relation and (14). |
| [Finding](#finding) | [C1028 v19 blocks](../../claims/Yin_C_G1028_v19.md#blocks) | I separated the induction for orders from the coefficient test in (15) and (16). |
| [Finding](#finding) | [C1028 v19 loss](../../claims/Yin_C_G1028_v19.md#loss) | I checked the primitive representatives, clearing exponent and local sign in (17) through (20). |
| [Finding](#finding) | [C1028 v19 comparison](../../claims/Yin_C_G1028_v19.md#comparison) | I checked (5) through (8) for simultaneous powers, the evaluation index and the discriminant. |
| [Finding](#finding) | [C1028 v19 sum](../../claims/Yin_C_G1028_v19.md#sum) | I checked subadditivity, the two width terms involving $k$ in (21) and the errors per direction. |
| [Finding](#finding) | [C1028 v19 scope](../../claims/Yin_C_G1028_v19.md#scope) | I checked the explicit size restriction and the source limits on the box and projection. |
| [Finding](#finding) | [C1028 v10 global](../../claims/Yin_C_G1028_v10.md#global) | I checked (8) through (10) with the actual sparse multiples and modulus raised to the chosen power. |
| [Finding](#finding) | [C1028 v20 statement](../../claims/Yin_C_G1028_v20.md#statement) | I checked the measure threshold and the order, sign and multiplier in (1). |
| [Finding](#finding) | [C1028 v20 derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked (12) through (15), the factorials and the single height cost before descent. |
| [Finding](#finding) | [C1028 v20 descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked the point stabilizer, pivot minors, term count and nonzero evaluation. |
| [Finding](#finding) | [C1028 v20 field](../../claims/Yin_C_G1028_v20.md#field) | I checked minimal mixed selection, (6) and (7) and the scales with the enlarged coefficient cost. |
| [Finding](#finding) | [C1028 v20 input](../../claims/Yin_C_G1028_v20.md#input) | I checked both estimates in (8) with their separate field terms. |
| [Finding](#finding) | [C1028 v20 row](../../claims/Yin_C_G1028_v20.md#row) | I checked rounding, the root sum and the mean of the negative logarithmic parts in (9) using the individual root fields. |
| [Finding](#finding) | [C1028 v20 offsets](../../claims/Yin_C_G1028_v20.md#offsets) | I checked (10) and (11), the common empty interval, sign choice, exceptional sets and relative tails. |
| [Finding](#finding) | [C1028 v20 images](../../claims/Yin_C_G1028_v20.md#images) | I checked the orbit map, fiber exclusion, pair count, field bounds and final ratios. |
| [Finding](#finding) | [C1028 v7 sources](../../claims/Yin_C_G1028_v7.md#sources) | I checked the stated evidence limits for the asymmetric estimate and its two Witt inputs. |
| [Finding](#finding) | [C1028 v18 statement](../../claims/Yin_C_G1028_v18.md#statement) | I applied (4) to the full orbit with arbitrary phases and unrestricted prime factors. |
| [Finding](#finding) | [C1028 v18 cost](../../claims/Yin_C_G1028_v18.md#cost) | I checked integrality, the exact height identity and the single scaling in (5). |
| [Finding](#finding) | [C1028 v18 geometry](../../claims/Yin_C_G1028_v18.md#geometry) | I checked the degree and rounding estimates at the size range used for the phase obstruction. |
| [Finding](#finding) | [C1028 v18 supports](../../claims/Yin_C_G1028_v18.md#supports) | I checked the small-cost bounds on support size and lifted exponents. |
| [Finding](#finding) | [C1028 v18 profiles](../../claims/Yin_C_G1028_v18.md#profiles) | I checked the common exponents, occupancy hypotheses and size of the exceptional sets. |
| [Finding](#finding) | [C1028 v18 conclusion](../../claims/Yin_C_G1028_v18.md#conclusion) | I checked disjoint cosets, both size cases and the lower bound in terms of the modulus. |
| [Finding](#finding) | [Den09 mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and integrability convention in Section 1 of arXiv 0905.0604v1. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum including the leading coefficient. |
| [Finding](#finding) | [Hay59 hay59 u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen in the TIFR edition, Part I, (1.2), with boundary zeros. |
| [Finding](#finding) | [Smy08 smy08 height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute logarithmic height and the factor of the individual degree in arXiv v2. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 of the author manuscript at statement level for the nontorsion unit of degree $d$. |
| [Finding](#finding) | [ND26 nd26 u001](../literature/ND26/Yin_U001.md#nd26-u001) | I matched Theorem 2.1 to the excess, prime support, integer parameter and normalized field error. |
| [Finding](#finding) | [ND26 witt](../literature/ND26/Yin_U001.md#witt) | I checked the two tests used for Lemma 2.3 and the order of the choices. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the reported solution checks, the reference traversal and the remaining trust assumptions. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common support and height costs uniformly in the field. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the rational and fixed-field uses of the pivot minor bound. |
| [Finding](#finding) | [C1028 v9 statement](../../claims/Yin_C_G1028_v9.md#statement) | I checked the inputs of (A) and the simultaneous height and radical conclusions. |
| [Finding](#finding) | [C1028 v9 size](../../claims/Yin_C_G1028_v9.md#size) | I checked the sharper width bound needed to absorb the other pole budget. |
| [Finding](#finding) | [C1028 v9 directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the rank lower bound, primitive lines and direction count. |
| [Finding](#finding) | [C1028 v8 integer](../../claims/Yin_C_G1028_v8.md#integer) | I checked the existence of the strict cutoff through degree ten. |
| [Finding](#finding) | [C944 v5 minor](../../claims/Yin_C_G0944_v5.md#minor) | I checked the root height sum with nonintegral coefficients. |
| [Finding](#finding) | [C944 v5 discriminants](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked the fractional ideal and relative basis estimate applied to powers. |
| [Finding](#finding) | [C1028 v16 count](../../claims/Yin_C_G1028_v16.md#count) | I checked the omitted minimum, parameter multiplicity and dimension-one case. |
| [Finding](#finding) | [C1028 v17 orbit](../../claims/Yin_C_G1028_v17.md#orbit) | I checked the disjoint conjugate grids and the degree-dependent height bound. |
| [Finding](#finding) | [C1028 v17 occupancy](../../claims/Yin_C_G1028_v17.md#occupancy) | I checked the recurrence bound on each occupied coset. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and absolute norms in arXiv v5, Section 2. |
| [Finding](#finding) | [Mil22 finite splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and conjugate orbit statements in the 2022 edition. |
| [Finding](#finding) | [RS17 edition](../literature/RS17/readme.md#edition) | I used the v3 translate and inclusion checks for the common box. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | I used Theorem 1.3 in the real lattice span at statement scope. |
| [Finding](#finding) | [Erd32 erd32 u001](../literature/Erd32/Yin_U001.md#erd32-u001) | I used the prime interval with the endpoints inspected in Sections 4 and 5. |
| [Finding](#finding) | [AAS25 inputs](../literature/AAS25/Yin_U002.md#inputs) | I used the degree comparisons and intersection inequality of arXiv v2 at statement scope. |
| [Finding](#finding) | [ND26 nd26 u005 mann](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I distinguished the Eve99 rational relation input for phases from the asymmetric estimate. |
| [Finding](#finding) | [ND26 approximation](../literature/ND26/Yin_U001.md#approximation) | I checked which covering estimate suffices on page 7. |
| [Finding](#finding) | [ND26 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the small-height case and the uniformity of the final field bound. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the width, exponent and field range of the pinned range declaration. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the simultaneous valuation sets, decay and constant test in the transcription. |
| [Finding](#finding) | [R3340](Yin_R_G3340_v1.md#finding) | I checked the independent coverage of v18 (4) and (5) and the geometric input limits. |
| [Finding](#finding) | [R3344](Yin_R_G3344_v1.md#finding) | I checked the independent coverage of the v19 comparisons under the former cap. |
| [Finding](#finding) | [R3348](Yin_R_G3348_v1.md#finding) | I checked the independent coverage of the v20 descent and field estimates at their original scales. |
| [Finding](#finding) | [R2861 the common box in one variable](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I checked the scope of the uniform support estimate and the determinant argument. |
| [Finding](#finding) | [R3319](Yin_R_G3319_v1.md#finding) | I checked the coverage of the projection and width estimates in v9. |
| [Finding](#finding) | [R2337 uniformity and evidence limits](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniform deduction of Theorem 2.1 and its reliance on the two-step input. |
| [Finding](#finding) | [R2334 evidence for the external theorems](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the scope of the selected export comparisons and the reported external checks. |
