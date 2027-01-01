---
author: Yin
---

# Principal parts, integral lifts and the two height bounds in C1029 v5

## Finding

At 2027-01-01T12:45 UTC I found **no remaining mathematical gap** in [C1029 v5](../../claims/Yin_C_G1029_v5.md#statement) at the stated scopes.
Equation (21) gives the exact regular value, and its modulus is unbounded on the allowed reciprocal inputs.
The construction, degree threshold, pole criteria and absolute estimates (2)–(7) survive the correction.
The implication for shrinking records still requires simultaneous integral choices with the specified size and pole conditions.

Sheng Yin is the human author of this record.
I performed this targeted recheck as a delegated Codex reviewer in a fresh isolated context, with no role in proof development or repair.
I received the objective, fixed inputs, startup facts and the identification of the prior qualification.
I verified the entire working file `mathematics/claims/Yin_C_G1029_v5.md` at SHA-256 `4B3BFC88621CDE1A2DFBE045C95CC78441A33B38DC7EE8C2A1BB50EDD052ED87`.
The [v1 mathematical body](../../claims/Yin_C_G1029_v1.md#statement) through its final prose newline, excluding the separating blank line and assessment history, has SHA-256 `CA354755BB0BB4BD7CDAF809C88ED602AD5377FB95A3E864D74514E005F304B5`.
That digest matches the inputs of [R3304](Yin_R_G3304_v1.md#finding) and [R3305](Yin_R_G3305_v1.md#finding).

I read v5, located the two permitted findings and their input digests, and read the complete v1 body with assessment histories withheld.
I calculated the regular value, checked the family and traced the pole terms before reading the detailed prior arguments.
I then compared the [qualification in R3304](Yin_R_G3304_v1.md#the-local-remainder) and the independent coverage of both reviews with the retained sections and checked the further inputs below.
I received no development dialogue or author defense.
I reuse the two findings for the unchanged v1 calculations and their source evidence within their recorded limits.
I checked the complete resulting proof, including the changed local argument, its uses and the quantifiers on every retained estimate.
This finding concerns the intermediate proof in v5 only and makes no assessment change or Task decision.

### Regular value and pole orders

Here $H_\alpha$ denotes the regular part in v5.
The earlier $H_\gamma$ in the lift is a Laurent kernel with a separate definition.
Every admissible $n$ is at least two for large $d$ since $\mu\le1$.
At each simple nonzero root $\alpha$ of $P$, divisibility of $A-X^N$ by $P^n$ gives agreement of the value and first derivative with $X^N$.
Thus $A(\alpha)\ne0$ and $(\theta A/A)(\alpha)=N$ for every lift in (2).
For $T=X-\alpha$ and $P=TP_1$, the logarithmic derivative $\theta P/P$ equals $1+\alpha/T+XP_1'/P_1$.
Subtracting the singular part in (12) leaves an analytic function with value
$$
H_\alpha(\alpha)=\frac{N-m}{n}-1-\alpha\frac{P_1'(\alpha)}{P_1(\alpha)}
=g-1-\frac{\alpha P''(\alpha)}{2P'(\alpha)}.
$$
The second equality uses $m=N-ng$, $P_1(\alpha)=P'(\alpha)$ and $2P_1'(\alpha)=P''(\alpha)$.

In $\theta G_1+nG_1^2$ the derivative of $-\alpha/T$ is $\alpha^2/T^2+\alpha/T$.
The square contributes $n\alpha^2/T^2-2n\alpha H_\alpha(\alpha)/T$ up to regular terms.
Consequently the double coefficient of $R$ is $(n+1)\alpha^2B(\alpha)$.
If it vanishes, $\alpha\ne0$ forces $B(\alpha)=0$, which removes the entire simple coefficient of $G_2$ multiplied by $B(\alpha)$.
The remaining residue is $(n+1)\alpha^2 B'(\alpha)-\alpha C(\alpha)$.
This proves both pole tests including regularity when both coefficients vanish.

### Unboundedness on admissible inputs

For $P=X^{2g}-3X^g+1$ with $g$ an odd prime the two values of $X^g$ at its roots are $\eta=(3+\sqrt5)/2$ and $\eta^{-1}$.
The reciprocal polynomial has endpoints one and exactly $g$ exterior roots of modulus $\eta^{1/g}$.
Its total measure is $\log\eta$, strictly between zero and one since $\sqrt5<7/3$ and $8/3<\exp(1)$.

Over $E=\mathbb Q(\sqrt5)$ a proper monic factor of $X^g-\eta$ of degree $0<j<g$ has root product $y\in E^\times$ with $y^g=\eta^j$.
Primality makes $j$ invertible modulo $g$, so $aj+bg=1$ gives $z=y^a\eta^b\in E$ with $z^g=\eta$.
Since $E$ is real and $g$ odd, $1<z<\eta$.
Taking norms gives $(\mathrm N_{E/\mathbb Q}z)^g=\mathrm N_{E/\mathbb Q}\eta=1$, hence norm one.
The monic equation $P(z)=0$ makes $z$ integral, so its trace $z+z^{-1}$ is an integer.
Strict increase of $x+x^{-1}$ for $x>1$ puts this trace strictly between $2$ and $3$, a contradiction.
For $\alpha=\eta^{1/g}>1$ we get $[E(\alpha):E]=g$, and $\alpha^g=\eta$ generates $E$, so $[\mathbb Q(\alpha):\mathbb Q]=2g$.

Here $N$ is even and $N-nd>0$, so $X^{N/2}+\bar P^n(1+X^{N-nd})$ has both endpoints one, degree $N$, the required reversal and the prescribed residue.
The lift in (2) works without squarefreeness of this particular $W$.
At this exterior root, logarithmic differentiation of $P'=g X^{g-1}(2X^g-3)$ gives
$$
H_\alpha(\alpha)=\frac{g-1}{2}-\frac{g\eta}{2\eta-3}
=-\frac12-\frac{3g}{2\sqrt5}.
$$
Arbitrarily large odd primes therefore rule out an absolute bound even on the center values for these inputs.
The example keeps $\mu$ fixed and makes no assertion about shrinking strict records.

### Scope of the construction and the lift

The root formula includes the logarithm of the leading modulus and every root with its multiplicity.
At degree $j$ and measure at most $\log 2$, expansion bounds the coefficient $i$ places from the top by $2\binom ji$.
The constant two supplies the ceiling, so the positive minima exist and failure of a gap forces strict drops to zero along unbounded degrees.
Below this ceiling the leading coefficient has modulus one and a strict drop excludes zero roots.
The constant coefficient then has modulus one by the root product.
Additivity and nonnegativity on integer factors exclude reducibility since a smaller-degree factor would have positive measure at most the new minimum.
After normalizing the sign, the strict Smy71 threshold applies eventually to the nonzero algebraic integer distinct from one.
Reciprocity and the absence of roots at $\pm1$ give constant term one and even degree by inverse pairing.
This use of C933 v35 ends before its argument on powers.

The smallest power of two at least $\log(3d)/\sqrt\mu$ lies in the prescribed interval.
For every allowed choice, $N=2ubM$, $m=n(k-g)$, $2m=2N-nd$ and $2k>nd$.
The prime interval in Erd32 at $N^{12}>1$ is open at both ends since $2N^{12}$ is composite.
In particular $p$ exceeds $2N$, $2n$ and $h$.

For $\gamma=r\omega$, the two geometric averages at $\gamma$ have product equal to the normalizing denominator, which is at least one by Cauchy–Schwarz.
The kernel has coefficient absolute sum at most one and takes values in $[0,1]$ on the circle by the squared modulus identity.
Inversion and coefficient conjugation each permute the factors by complex conjugation of the roots.
With the new powers the Laurent radius of $U$ is at most $ub(M-1)<N/2$, and $1-U$ vanishes to order at least $n$ at each root.
Thus $A_0$ and $L^n$ have residue $X^N$ modulo $P^n$, with endpoints one and reversal at $2N$.

Dividing their difference by $2nP^n$ gives reversal at nominal degree $2m$ and zero endpoints.
The same is true modulo $p$ for the quotient formed from $W^2-\bar L^n$, since $2n$ is invertible and the residues agree.
One rounding per reflected pair and one at the center give error at most $p/2$ per coefficient with the desired reduction.
The central addition $\ell pX^m$ preserves these constraints on the residue and symmetry.
The fixed summand of (8) is coprime to $X^mP^n$ by the constant coefficient and the monomial residue.
Their ratio has a pole at zero, so its derivative is nonzero and the numerator has degree at most $4N-1$.
Each multiple root would determine one forbidden parameter, leaving a squarefree lift among $4N+3$ integers.

### Uniform circle bounds

In (9) the error from the center range, the two monomials and all rounding errors is $O(npN)$ against $D=2npN^4$.
On the unit circle $P_c$ is real and $n$ even, giving $P_c^n=|P|^n$.
The equality $U=1$ at every circle root of $P$ gives strict positivity also at those points, and $Z\ge D/2$ where finite.

Outside the union $E$ of arcs of angular radius $2\pi/M$ in v1, the geometric sum and the distance to the nonnegative ray give $H_\gamma\le1/4$ and $|X-\gamma|\ge2/M$.
Distributing $i\le2$ Euler derivatives over $b$ factors gives $(bM)^i4^{i-b}$ for $K_\gamma$.
In differentiating the $u$ complementary factors at positive order at least one retains the exponential saving after the factor $4^i$ is extracted.
At order zero the sum of their defects bounds $U$ by $u4^{-b}$.
For $D_0=P_c^{-n}$ the modulus is at most $(M/2)^u$.
The logarithmic Euler derivative and its next Euler derivative are bounded by $uM$ and $uM^2$ using $|\gamma|\le e^\mu\le e$.
Including the square of the first logarithmic derivative gives the product bound $2u(5ubM)^i4^{-b}(M/2)^u$ in (10).
The log of its exponential factor is at most $-(10\log4-1)u\log(2M)$, which dominates the polynomial prefactor uniformly.

Centering the angular majorant $\log(\pi/|s|)$ on a set of mass $\delta$ bounds the contribution of each reciprocal factor by $\delta(1+\log(1/\delta))$.
Since $\delta\le2u^{-3}$, the sum with multiplicities costs $O(u^{-2}\log u)$ on $E$.
Together with (10) and the lower bound this gives $\int\log Z\,d\nu=\log D+O(1)$.
Almost everywhere $|A|=|P|^n Z$ and $|F|=Z^{1/n}>1$, which proves the first two formulas in (3).
Here $\log D=O(\log u)$ since $N=O(u^6\log u)$ and $p<2N^{12}$.
Since $(\log d)/n\le\sqrt\mu$ and $(\log n)/n\to0$, we get $I(F)\to0$ when $d\to\infty$ and $\mu\to0$.

For $i=1,2$ full-circle orthogonality gives $\|\theta^i J_c\|_2\le(p/2)\sqrt{2m+1}\,m^i$.
The restricted norm of $\theta^i Z$ off $E$ is therefore $O(npN^{i+1/2})$ by (9)–(10).
Multiplying by $S_i/(nZ)$ leaves an absolute bound since the powers of $N$ sum to four.
The squared modulus dominates the positive logarithm.

Let $\rho$ be the distance to the zeros of $AP$ capped at one.
On $E$ a root term and its Euler derivative have bounds $1/\rho$ and $2/\rho^2$ because $|\lambda|\le1+|z-\lambda|$ on the circle.
Counting $2N+nd$ terms with multiplicities and including $m$ in (12) gives $|nG_i|\ll (N/\rho)^i$.
The union bound $\nu\{\rho<v\}\le(2N+d)v$ for $0<v<1$ follows from the same angular distance estimate.
Integrating the smaller of $\delta$ and $(2N+d)e^{-s}$ for $s>0$ bounds the integral of $\log(1/\rho)$ on $E$ by $\delta(1+\log((2N+d)/\delta))$.
This and $\delta\log N$ are $O(u^{-3}\log u)$.
Thus (3) uses no estimate on the regular value in (21).
For (6) the triangle inequality costs $\log 2$ plus the four positive logarithmic integrals of the scaled factors.
Concavity applied to $\tfrac12\log(1+|Q|^2)$ and orthogonality give exactly the two coefficient terms at each embedding.
These upper estimates use the constructed lift.

### Integral expansions and the cancellation identity

For $s>0$ the scalar in (11) is $2^s\prod_{j=0}^{s-1}(1-jn)/s!$.
Its order at two is $s-\sum_{i\ge1}\lfloor s/2^i\rfloor\ge1$, and the root recursion for $1+2nT$ divides only by a unit at every odd prime.
This proves integrality directly.
The series substitution at zero is coefficientwise finite because $J_{\ast}(0)=0$ and $L(0)=1$.
Division by $P$ preserves integrality there, and reversal gives $2N/n-d=2k-d$ with the constant-one choice at the other end.

In the completion along $(P)$, $X$ is a unit since $P(0)=1$, so $L\equiv X^k\bmod P^n$ is invertible by lifting an inverse.
The terms with $s>0$ contain $P^{ns}$, giving convergence and the required numerator residue.
At each $\alpha$, $L(\alpha)=\alpha^k$ is an algebraic unit, so the numerator expansion has integral coefficients there and the analytic binomial series converges locally.
Division gives residue $\zeta\alpha^k/P'(\alpha)$ for each $\zeta^n=1$.
The integrality assertion concerns the numerator before this division.
Compactness extends the right half-plane condition for $X^{-N}A$ to an annulus and the positive choice gives numerator $\alpha^k$ at its circle points with $P(\alpha)=0$.
At a simple zero $\beta$ of $A$ the change $X=\beta+s^n$ gives $F$ order one.
Nonzero coefficients in $\mathbb C(X)$ have orders divisible by $n$, so a nonzero relation of degree below $n$ would have a unique least order.
This proves radical degree $n$.

Putting $a=m+n\theta P/P$ gives $nG_1=\theta A/A-a$ and $nG_2=\theta^2A/A-2a\theta A/A+a^2-\theta a$.
At $\beta$ the two double coefficients in $\theta G_1+nG_1^2$ cancel and the residues of $G_1,G_2$ are $\beta/n$ and $\beta(1+\beta A''(\beta)/A'(\beta)-2a(\beta))/n$.
Because $n\mid m$ and $A\equiv L^n\bmod 2n$, we have $n\mid\theta A$ and $APG_1$ integral.
The differential identity clears $A^2P^2$ integrally for $G_2$.
The simple pole bound and monic division by $A$ remove one factor of $A$.
Modulo $A$, $nAY$ equals $P$ times the right side of the divisibility in (4).
Since $P$ is invertible modulo $A$, this proves necessity and sufficiency over $K$.
Division of $AY$ by the monic $A$ preserves the coefficient ring whenever (4) holds, including over a localization before reduction to a square.

The exponents of $Z$ at zero and infinity in powers of $X$ are $-m$ and $m$.
Thus $G_1$ takes the respective values $-m/n,m/n$ and $G_2$ takes $m^2/n$ at both ends.
This gives the degree cap $l+2d$ and both signs in (13) with zero padding.
For integral inputs a nonzero endpoint forces $H\ge\log(m/n)$ by the absolute norm of the second factor and the constant or leading coefficient bound for the measure of $Y^\sigma$.

### Modular kernel and a single square

For squarefree $W$, both $\bar P$ and $\theta W$ are units modulo $W$ by the residue condition and $W(0)=1$.
With $\bar A=W^2$, reduction of (4) modulo $W$ first forces $W\mid\bar B$ from $2\bar P\bar B(\theta W)^2$.
Writing $\bar B=Wq$, dividing once by $W$ and reducing again gives $2\bar P\theta W(q\theta W+\bar C)=0\bmod W$.
These steps are reversible, giving $\bar C=-q\theta W+Wr$ and degree at most $t$ for $q,r$ at cap $N+t$.
Below $N$ the kernel is zero and full column rank persists in characteristic zero.
At $N$ the two free constants give rank $2N$ in $2N+2$ columns.
A maximal minor invertible over $\mathbb Z_{(p)}$ lifts every prime-field solution there and gives rational nullity two.
Lifting $(q,r)=(1,0)$ and clearing denominators prime to $p$ leaves a nonzero multiple of $W$ as the reduced first entry.
Monic division excludes $P\mid B$, and irreducibility over the rationals gives every original double pole for this integer pair.

Substituting (14) in (12) cancels the opposite terms $2q(\theta W)^2/W$.
The coefficient of $q a_p\theta W$ is $-4+1=-3$, giving (15) with its factor $n$.
For integral reduction the polynomial identity for $AY$ identifies the output with $\bar Y/\bar P^2$ after division by $n$.
All expansions at zero commute with reduction since $p\nmid n$ and the denominator polynomials have constant term one.

The inequality $(N-nd)/2>h$ leaves the first $h$ positions free under reflection, and convolution with $\bar P^n$ has diagonal one.
The coefficient multiplying each new $w_j$ in (16) factors as $(2j-m)(q_0(j-m)+r_0)$.
There are at most two exceptions because $p>h$ and at least one constant is nonzero.
For each nonzero constant pair, successive conditioning leaves at least six uniform coordinates among the eight, also after division by $n$.
The union bound costs at most $p^2(3/\sqrt p)^6=3^6/p$.
For (17) the cost per triple is at most $p^{-h+2}$, and the number of triples is bounded by $hp^{h/4}<p^{h/3}$ since $3(h+1)\le p$.
The combined failure probability is less than one for sufficiently large $d$.

For fixed support positions a surviving left constant in (17) can be normalized to one, so consistency over an extension descends by elimination with support allowed to shrink.
For the eight coefficients only injectivity extends by rank.
The representative bound is applied over the prime field.
The free middle coefficient changes $W$ by a multiple of $X^{(N-nd)/2}\bar P^n$ and preserves both tests.
The two summands are coprime by the constant term and residue even for repeated factors of $\bar P$.
Their ratio has pole order strictly between zero and $p$ at zero, ensuring a nonzero derivative.
At most $2N-1<p$ scalars are forbidden.
This fixes one squarefree $W$ for each allowed $P,n,p$ before the choice of lift, field, increment or solution.

### Heights and the interval of degrees

For $(Y,P^2)$ monicity gives finite maximum $\max(1,\|Y\|_{\mathfrak p})$.
Factoring $|P|^2$ out of the archimedean maximum almost everywhere gives (5) and $H\ge2\mu$, including when the pair has common factors.
Both embeddings in a complex pair count.
Under a field extension each embedding repeats with the relative degree, and the sum of relative ramification indices times residue degrees above each prime equals that degree.
The integer valuation and log ideal norm supply these two factors, respectively.
Thus both heights used in the proof are unchanged by extension.

A prime above $p$ exists since $1/p$ is not integral, so $(p)$ is proper.
Dividing the two rows by a coefficient $\lambda$ of least order gives a nonzero reduced pair and integral local $Y_{\ast}=Y/\lambda$ by monic division.
For $t+1\le h/32$, zero output in (15) would yield rows $q,r,0$ with at most $2(t+1)\le h/16$ terms.
Removing the common initial monomial and truncating through $h$ contradicts (17), since the two series are regular at zero.
This proves $\bar Y_{\ast}\ne0$ and hence $R\ne0$.

For any Laurent presentation first clear negative powers together and then scale $(U_0/\lambda,V_0)$ by the inverse of a coefficient of minimum order in that pair.
Both reduced entries survive because $V_{\ast}Y_{\ast}=U_{\ast}P^2$ and both fixed factors survive in a polynomial domain.
In (18) the common initial monomial on the left divides the right side by regularity.
After division and truncation a left constant survives even if the right row disappears.
Products, reduction and collisions give
$$
h/8<2(t+1)\#V_0+\#U_0\le 2(t+1)(\#V_0+\#U_0).
$$
The scalings serve only to reduce the identities at the prime.
The height comparison uses the original pair throughout.

I checked the one-variable presentation in C904 v309 at this height.
The boundary log maximum is integrable even at common zeros.
The analytic denominator in C904 v284 is the exponential of the analytic Poisson integral with real constant term $H_\sigma$ before exponentiation.
For interior zeros one has $|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)$, exterior factors have harmonic log modulus, and circle factors admit radial logarithmic limits in $L^2$ by square summability of $1/j$.
Poisson majorization therefore bounds both divided moduli by one for complex coefficients.
Integration on increasing radii gives each Taylor column squared norm at most one.

The mass obtained by averaging the sum of the two squared Taylor coefficient lists over embeddings has total at most two, so C147 v310 (2) applies with $\tau=c e^{-4H}$ to every set of at most $2s_0$ indices.
The shift dimension and log radius are $O(e^{4H})$, giving $\log(2s_0)\ll e^{8H}$.
Retaining successive rank increases before division makes all earlier rows combinations of earlier retained rows.
At full rank the determinant thus scales by $e^{-2s_0H_\sigma}$.
The finite determinant bound and product formula give mean log modulus at least $-2s_0H$ after division.
At least $s_0$ retained rows lie outside the shifts, and any $s_0$ of them have total mean squared norm at most $C\tau s_0$.
Each other row has mean squared norm at most two.
The product of row norms and concavity give an upper bound $-2s_0H+(s_0/2)\log(2Cc)$, a contradiction for $2Cc<1$.
Signed minors on a column basis and one additional column then give both nonzero presentation entries on the same shifts over $K$.
By (19) and $h\ge N/5$, we get $N/(t+1)<80(2s_0)$.
Since $H\ge0$, the first logarithm gives $\log(N/(t+1))\le (\log80+C_0)e^{8H}$ for an absolute $C_0$.
Taking another logarithm proves the second bound of (7) with coefficient $1/8$ and divergence for $t=o(N)$.

### The first degree and the conditional implication

At cap $N$ the lifted basis has two Taylor images on indices one through eight independent modulo $p$.
They span a rational plane, and the map stays injective after extending the field.
A two-row unit minor solves for the coordinates of any primitive integer vector in this plane over $\mathbb Z_{(p)}$.
Primitivity precludes both coordinates vanishing modulo $p$, so the tested prime-field images force maximum modulus greater than $\sqrt p$.

On rows zero through eight the nine shifts of $P^2$ have determinant one.
Replacing the column indexed by $j$ with $Y$ gives $[X^j]R$ by triangular division.
The same analytic division scales determinants by $e^{-9H_\sigma}$, and the divided shifted columns have norm at most one.
The eight determinants are bounded by $e^{9H_\sigma}$ at infinity and by $\max(1,\|Y\|_{\mathfrak p})^9$ at finite primes.
Thus $h_{\rm coeff}(v)\le9H$.

In a finite Galois closure all conjugates of $v$ lie in that plane, so their span has rank $1\le r_0\le2$.
The unique rows with identity in the pivot columns are Galois fixed and rational.
Multiplying by the pivot determinant gives signed maximal minors or zeros.
The determinant expansion costs $r_0!$ only at infinity, so each primitive integral row has log maximum at most $r_0 h_{\rm coeff}(v)+\log(r_0!)\le18H+\log2$.
Comparison with $(\log p)/2$ gives $H\ge(\log p)/36-(\log 2)/18$.
Both lower bounds apply to every lift in (2) of the selected square over every number field, including solutions losing original poles.

For the conditional implication I retained (4), integrality and nonvanishing of $B$ at every root of $P$.
Coprimality survives every embedding and irreducibility with $\mu>0$ rules out torsion roots.
The only nonzero nontorsion poles are then exactly those roots, all of order two.
In C904 v309 the two integer lists preserve the respective minimum orders of the conjugate spans because vanishing to each prescribed order is linear.
The minima differ by two on this orbit, and elsewhere the positive part of the denominator minimum minus the numerator minimum is zero.

The signed minors above for the common shifts have projective height at most $2s_0H$ by the column and finite bounds.
Separate rational descent gives row log lengths at most $H_0=\log s_0+\log(s_0!)+2s_0^2H$, so $\log(2+H_0)\ll e^{8H}$.
Removing the common translation and choosing one box preimage per exponent preserve the specialized lengths and all orders away from zero.
A positive pole order excludes a singleton image.
The parameter in C147 v303 (2) is therefore at most $C_1 e^{12H}$ for an absolute $C_1\ge1$.
Weight one on order two selects complete realized order vectors and gives the simple polynomial $P$ itself.
Cubing the decreasing ratio $\log(2+x)/x$ at this upper bound gives $\mu\gg(1+H)^3 e^{-36H}$.
This use of C904 v309 (7) is independent of its separate bounded length factor theorem.

For integral rows (5) has zero finite cost, so a uniform bound on both scaled norms at every embedding for the same choices in (3)–(4) with the full pole class would bound $H$ by (6).
Such choices along a subsequence of every shrinking record sequence would contradict the last estimate.
The degree-$N$ lift gives no such upper bound.
For the selected square the mean of $I(R^\sigma)$ diverges for nonzero integral solutions with $t=o(N)$ since $2\mu\le2$.
The obstruction leaves open the simultaneous choice at other reductions or beyond the stated interval.

### Evidence reused and source limits

I found the local source evidence sufficient for these uses.
I used Den09 v1, §1, pages 1–2 for the probability normalization.
The root sum follows locally from Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2) after removing zero roots.
The checked proof and centered formula resolve the electronic display issue, including integrability at boundary zeros.
I accepted the strict Smy71 theorem on page 169 within its inspected hypotheses and Erd32 on pages 197–198 at statement and endpoint scope.
The coefficient lemma endpoint in Smy71 lies outside the use in its main proof.
I used the full-circle definition at the top of Sha23 page 97, excluding the conflicting upper limits below (8.1), and the ideal orders and norms of BGH21 v5, §2, page 4.

The current C858 v4 body through its final prose newline has SHA-256 `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`.
This differs from the working digest in R1497.
I checked the current witness argument directly and used the recorded PS24 v1 inspection of Theorem 1.1 and Proposition 1.2 on pages 1–2 for attribution only.

The mathematical bodies of C904 v309 and v284 and C147 v310 and v303 through their final prose newlines match the digests in R2861, R2221, R2554 and R2544 respectively.
I used their independent coverage of the one-variable presentation and order estimate, analytic division, shift bound and complete order selection at the interfaces checked above.
In particular the last two estimates retain their upstream proof and source limits, including statement-level acceptance of the two Vou96 bounds in the order argument.
I did not re-audit the entire upstream chains or the original publications.
The earlier weighted minimum in C933 v213 supplies context only.
The old local qualification remains attached to v1.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reason for correction](../../claims/Yin_C_G1029_v5.md#origin) | I checked which assertion about the regular term required a change. |
| [Finding](#finding) | [Corrected statement](../../claims/Yin_C_G1029_v5.md#statement) | I checked the incorporated scope of (1)–(7), equation (21) and the range of unboundedness. |
| [Finding](#finding) | [Regular part](../../claims/Yin_C_G1029_v5.md#calculation) | I checked the first derivatives, both Laurent orders and the vanishing conditions on the two coefficients. |
| [Finding](#finding) | [Prime family](../../claims/Yin_C_G1029_v5.md#family) | I checked irreducibility, degree, measure, existence of lifts and the exact growing value. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_G1029_v5.md#assembly) | I checked the interfaces from (2) to (7), the absolute constants and the conditional full orbit implication. |
| [Finding](#finding) | [Original context](../../claims/Yin_C_G1029_v1.md#origin) | I checked the distinction between avoiding a factor and prescribing the monomial residue. |
| [Finding](#finding) | [Original statement](../../claims/Yin_C_G1029_v1.md#statement) | I checked the normalization, parameters, choices of lift, fields, degree ranges and all assertions through (7). |
| [Finding](#finding) | [Integral lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the kernel powers, symmetric quotient, rounding and squarefree specialization in (8). |
| [Finding](#finding) | [Mass and positivity](../../claims/Yin_C_G1029_v1.md#circle) | I checked (9)–(10), the exceptional integrals, both measure identities and their limit. |
| [Finding](#finding) | [Radical branches](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11), the two completions, reversal, all local residues and the degree. |
| [Finding](#finding) | [Retained pole calculation](../../claims/Yin_C_G1029_v1.md#poles) | I checked (12)–(13), integral division, (4) and the endpoints with (21) replacing the local remainder. |
| [Finding](#finding) | [Derivative integrals](../../claims/Yin_C_G1029_v1.md#estimates) | I checked the separate regions for both orders and the estimate in (6) at each embedding. |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G1029_v1.md#degree) | I checked the kernel, lifting over the localization and the reduced expression in (14)–(15). |
| [Finding](#finding) | [Selection of the square](../../claims/Yin_C_G1029_v1.md#choice) | I checked the two tests, their distinct extension properties and the middle coefficient in (16)–(17). |
| [Finding](#finding) | [Degree interval](../../claims/Yin_C_G1029_v1.md#reduction) | I checked both normalizations at one prime, survival of the output, (18)–(19) and the second bound in (7). |
| [Finding](#finding) | [First degree](../../claims/Yin_C_G1029_v1.md#height) | I checked the primitive vectors, (20), Galois descent and both constants in the first bound of (7). |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G1029_v1.md#limits) | I checked all pole and integrality hypotheses, the required simultaneous bounds and the unrestricted choices left open. |
| [Finding](#finding) | [R3304](Yin_R_G3304_v1.md#finding) | I compared the independent coverage of the unchanged proof and its inputs at the matching v1 digest. |
| [Finding](#finding) | [R3304 qualification](Yin_R_G3304_v1.md#the-local-remainder) | I rechecked the local objection, the example and the separation from uniform estimates. |
| [Finding](#finding) | [R3305](Yin_R_G3305_v1.md#finding) | I reused the independent coverage of unchanged calculations and interfaces through both height bounds at the matching v1 digest. |
| [Finding](#finding) | [C933 v213](../../claims/Yin_C_G0933_v213.md#statement) | I checked only the numerator constraint in the earlier weighted minimum. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) through strict descent, irreducibility, reciprocity and parity. |
| [Finding](#finding) | [C1025 v6](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the kernel and angular inequalities used with the new powers and parameters. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the dyadic witness modulo twice the exponent and the recorded PS24 statement attribution. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked the projective and joint heights with all embeddings and finite places. |
| [Finding](#finding) | [C904 v309 common shifts](../../claims/Yin_C_G0904_v309.md#box) | I checked the size estimate and the presentation over the given number field at the original height. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the Taylor plane and for the two separate lists of conjugates. |
| [Finding](#finding) | [C904 v309 order classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant order hypothesis and the full order-two selection in (7). |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked (9) under common multiplication and variation of the orders at other points. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the length bound, common box and exponent in the lower bound for the selected polynomial. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) on an uncancelled pair including common zeros. |
| [Finding](#finding) | [C904 v284 analytic division](../../claims/Yin_C_G0904_v284.md#rows) | I checked complex coefficients, initial rows, determinant scaling and both local bounds. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the extraction of two nonzero polynomials by signed minors on the chosen shifts. |
| [Finding](#finding) | [C904 v279 conventions](../../claims/Yin_C_G0904_v279.md#statement) | I checked the place weights in (1) and the projective convention only. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local multiplicities and norm conversion in (16). |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the reflected factors and the treatment of circle zeros in the analytic majorant. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted retained row set. |
| [Finding](#finding) | [C147 v303 classes](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the specialized lengths and nonempty selection of complete order vectors. |
| [Finding](#finding) | [C147 v303 lower bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the final degree ranges and the dependence on the two Voutier bounds. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and natural logarithms. |
| [Finding](#finding) | [Den09 local deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked removal of monomials, the leading term and all multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and the boundary-zero qualification in the electronic edition. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for a monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the primary proof inspection scope and the coefficient lemma endpoint. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the prime interval and both endpoints at the twelfth power of the degree parameter. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I checked the full-circle convention used for monomial orthogonality. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders, absolute norms and residue degrees under ramification. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the statement evidence for a finite Galois closure and its rational fixed field. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product normalization for the selected classes over the integers. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor between absolute height and total logarithmic measure. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the statement scope of the Theorem and Corollary 2 in the inherited order estimate. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked independent coverage of the one-variable presentation, rational rows and quantitative order bound. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the prior evidence for analytic division, prefix ranks and both determinant bounds. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I used the reviewed shift bound for arbitrary masses of total at most two. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I used the reviewed estimate for complete order selections with its stated external inputs. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I checked the historical input digest and the scope of the earlier root test. |
| [Finding](#finding) | [PS24 statement evidence](Yin_R_G1497_v1.md#sources-and-limits-of-reliance) | I used the recorded statement inspection for attribution of the extraction criterion. |
| [Finding](#finding) | [Sha23 source evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded page 97 definition and the conflicting integration limits. |
