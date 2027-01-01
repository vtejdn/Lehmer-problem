---
author: Yin
---

# Integral radical lifts and the height after cancellation in C1029 v1

## Finding

At 2027-01-01T12:24 UTC I verified the construction, the pole criteria, both height bounds and the conditional implication in [C1029 v1](../../claims/Yin_C_G1029_v1.md#statement).
**One local remainder requires qualification.**
The convention on absolute constants on line 49 would be false if applied to the Laurent remainder on line 303.
That remainder is holomorphic at each fixed root, which suffices for the pole calculation.
The estimates in (3), (6) and (7) retain absolute constants.

I reviewed the entire working file `mathematics/claims/Yin_C_G1029_v1.md` at SHA-256 `CA354755BB0BB4BD7CDAF809C88ED602AD5377FB95A3E864D74514E005F304B5`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, objective and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then checked the applicable fixed decisions, source evidence and prior findings at the interfaces below.
This intermediate review makes no Claim adoption or Task decision.

### The local remainder

At a root $\alpha$ of $P$, the congruence $A\equiv X^N\bmod P^n$ with $n\ge2$ gives $(\theta A/A)(\alpha)=N$.
Writing $P=(X-\alpha)P_1$ gives $P_1'(\alpha)/P_1(\alpha)=P''(\alpha)/(2P'(\alpha))$.
Thus (12) gives
$$
\lim_{X\to\alpha}\left(G_1(X)+\frac{\alpha}{X-\alpha}\right)
=g-1-\frac{\alpha P''(\alpha)}{2P'(\alpha)}.
$$

For arbitrarily large odd primes $g$, take $P=X^{2g}-3X^g+1$, $\eta=(3+\sqrt5)/2$ and $\alpha=\eta^{1/g}>1$.
This reciprocal polynomial has constant term one and measure $\log\eta\in(0,1)$, since the two sets of $g$ roots have radii $\eta^{1/g}$ and $\eta^{-1/g}$.
To check irreducibility, a proper monic factor of $X^g-\eta$ of degree $0<j<g$ over $\mathbb Q(\sqrt5)$ would give the product $y$ of its roots in that field with $y^g=\eta^j$.
Integers $a,b$ with $aj+bg=1$ would give $z=y^a\eta^b$ with $z^g=\eta$.
This real number is an algebraic integer by the monic equation $P(z)=0$ and has norm one because $g$ is odd and $\eta$ has norm one.
Its integral trace would satisfy $2<z+z^{-1}<\eta+\eta^{-1}=3$, a contradiction.
Since $\mathbb Q(\alpha)$ contains $\eta$, its degree is $2g$.

Here $\alpha P''(\alpha)/(2P'(\alpha))=(g-1)/2+g\eta/(2\eta-3)$.
The displayed limit is $-1/2-3g/(2\sqrt5)$ for every admissible lift.
Even a neighborhood depending on the input cannot give an absolute bound on this regular part.
After the principal part is removed the rational remainder is regular at $\alpha$, so its Euler derivative is regular there too.
The estimates on the exceptional arcs below use distances to all roots directly.

### Parameters, records and the simultaneous lift

The constant two bounds the positive minimum at each degree by $\log 2$.
The coefficient of index $j-i$ in degree $j$ is then bounded by $2\binom ji$ for every competitor up to that ceiling, by expanding the root product with its leading coefficient.
Hence the minima exist and failure of the unrestricted gap forces infinitely many strict decreases to zero in increasing degrees.
Below $\log 2$ the leading coefficient has modulus one, a zero root is removable, and the nonzero constant coefficient also has modulus one.
Additivity and nonnegativity on integer factors force irreducibility at a strict decrease.
After a sign change Smyth's strict threshold applies eventually since the root is an algebraic integer distinct from zero and one and the multiplicative measure tends to one.
Reciprocity and the absence of roots at $\pm1$ give constant term one and even degree.
No degree condition on powers is needed.

The next power of two at or above $\log(3d)/\sqrt\mu$ lies in the prescribed interval, and every admissible $n$ is even for large $d$.
We have $N=2ubM$, $m=N-u/2=n(k-g)$ and $2k>u$, so the central perturbation affects neither endpoint.
The prime interval follows at the integer $N^{12}>1$ since its double is composite.
In particular $p>2N$, $p>2n$ and $p>h$.

In the kernel for $\gamma=r\omega$, the denominator is at least one by Cauchy–Schwarz and the numerator at $\gamma$ equals that denominator.
The sum of absolute values of its coefficients is at most one, and on the circle the numerator is a squared modulus.
Conjugation and inversion each permute the factors, even with repeated directions.
The product in $1-U$ has $u$ factors counting repetitions, so its Laurent radius is at most $ub(M-1)<N/2$ and its order at every root of $P$ is at least $n$.
Simplicity of the roots of $P$ yields $A_0\equiv X^N\bmod P^n$.

Reversal at degree $2N$ fixes $A_0$ and $L^n$, with both endpoints one.
Dividing their difference by $2nP^n$ gives symmetry at nominal degree $2m$ and zero endpoints.
The same division of $W^2-\bar L^n$ is exact over the residue field, since $2n$ is invertible and the prescribed residue squares to $X^N$.
Reflected coefficients therefore admit the same nearest representative with error at most $p/2$, including the single central choice.
Changing the center by $\ell p$ preserves both congruences.
The fixed summand in (8) is coprime to $X^mP^n$ by its constant term and its residue.
Their ratio has a pole at zero, hence nonzero derivative in characteristic zero.
Each repeated root determines one parameter and lies among at most $4N-1$ critical points, leaving a squarefree choice among $4N+3$ integers.
This step allows repeated factors of $W$.

### Positivity, logarithms and differentiation

In (9) the error in $V$ is $O(npN)$ uniformly over this entire interval of centers, against $D=2npN^4$.
Since $P_c$ is real and $n$ is even, $P_c^n=|P|^n$ on the circle.
There $0\le U\le1$ and $U=1$ at every zero of $P$, proving strict positivity and $Z\ge D/2$ off the poles.

Outside $E$ the geometric sum and the distance to the nonnegative ray give $H_\gamma\le1/4$ and $|X-\gamma|\ge2/M$.
The coefficient bound gives $|\theta^i H_\gamma|\le M^i$ through order two.
Each ordered differentiation of $K_\gamma$ leaves at least $b-i$ factors untouched, giving $(bM)^i4^{i-b}$.
For $i=1,2$ at least one of the $u$ factors in the outer product is differentiated, retaining a factor $4^{-b}$ after extracting $4^i$.
For $i=0$ summing the defects gives $U\le u4^{-b}$.

For $D_0=P_c^{-n}$ the modulus is at most $(M/2)^u$ there.
The logarithmic Euler derivative is bounded by $uM$ and its Euler derivative by $uM^2$, using $|\gamma|\le e^\mu\le e$.
The second derivative of $D_0$ includes the square of the first logarithmic derivative.
The product rule thus bounds the three orders in (10) by $2u(5ubM)^i4^{-b}(M/2)^u$.
The last two factors have log at most $-(10\log4-1)u\log(2M)$, which absorbs the prefactors uniformly.

For an arc union of mass $\delta\le2d/M\le2u^{-3}$, the integral of each reciprocal linear factor's positive logarithm is at most $\delta(1+\log(1/\delta))$ by integrating $\log(\pi/|s|)$ on the centered arc of that mass.
Multiplying the sum by $n$ costs $O(u^{-2}\log u)$ even with overlapping arcs.
The upper bounds for $Z$ on the two regions and its lower bound give $\int\log Z=\log D+O(1)$.
Almost everywhere $|A|=|P|^n Z$ and $|F|=Z^{1/n}>1$, so both measure identities follow with the stated normalization.
Since $N=O(u^6\log u)$ and $p<2N^{12}$, the quotient $\log D/n$ tends to zero by $\log d/n\le\sqrt\mu$ and $(\log n)/n\to0$.

For $i=1,2$ full-circle orthogonality bounds the norm of $\theta^iJ_c$ by $(p/2)\sqrt{2m+1}\,m^i$ before restriction to the complement of $E$.
Together with the two endpoint monomials and (10) this gives $O(npN^{i+1/2})$ for the restricted norm of $\theta^i Z$.
Multiplication by $S_i/(nZ)$ costs at most $2N^{7/2-i}/D$, giving bounded square integral and hence bounded positive logarithmic integral.

On $E$ each root term has modulus at most $1/\rho$ and derivative at most $2/\rho^2$ since $|\lambda|\le1+|X-\lambda|$ on the circle.
Counting $2N+nd$ terms with multiplicity and including $m$ gives $|nG_i|\ll (N/\rho)^i$ by (12).
The union bound on angular distances gives $\nu\{\rho<v\}\le(2N+d)v$ for $0<v<1$.
Integrating the smaller of $\delta$ and $(2N+d)e^{-s}$ for $s>0$ bounds the contribution of $\log(1/\rho)$ by $\delta(1+\log((2N+d)/\delta))$.
This and $\delta\log N$ are $O(u^{-3}\log u)$, uniformly in the radii of the zeros of $A$.
The triangle inequality for $R^\sigma$, followed by concavity applied to $\tfrac12\log(1+|Q|^2)$ and orthogonality for each scaled coefficient polynomial, gives (6) at each embedding.

### Integral branches and cancellation

For $s>0$ the scalar in (11) is $2^s\prod_{j=0}^{s-1}(1-jn)/s!$.
Its order at two is $s-\sum_{i\ge1}\lfloor s/2^i\rfloor\ge1$.
At every odd prime the constant-one $n$th root of $1+2nT$ has integral coefficients by recursion with divisor $n$.
This proves the required integrality over $\mathbb Z$.

At zero $J_*(0)=0$ and $L(0)=P(0)=1$, so substitution is coefficientwise finite and division by $P$ preserves integrality.
Reciprocity gives the exponent $2N/n-d=2k-d$ at the other end.
In the completion along $(P)$, the constant term of $P$ makes $X$ a unit and $L\equiv X^k\bmod P^n$ makes $L$ a unit.
The term indexed by $s$ contains $P^{ns}$, proving convergence and the prescribed residue of the numerator.
At each $\alpha$, $L(\alpha)=\alpha^k$ is an algebraic unit, so the numerator expands integrally there and the binomial series converges analytically in a small disk.
Division gives residue $\zeta\alpha^k/P'(\alpha)$ for each branch.
The right half-plane condition extends to an annulus by compactness, and at a circle root of $P$ the positive root of $X^{-N}A$ is one.
At a simple zero $\beta$ of $A$ the substitution $X=\beta+s^n$ makes $F$ of order one and every nonzero coefficient in $\mathbb C(X)$ of order divisible by $n$.
Distinct orders modulo $n$ exclude a dependence among the first $n$ powers, giving degree exactly $n$.

Differentiating $Z$ gives $nG_1=\theta A/A-a$ and $G_2=\theta G_1+nG_1^2$ with $a=m+n\theta P/P$.
At $\beta$ the two double coefficients in $G_2$ cancel and its residue is $(\beta/n)(1+\beta A''(\beta)/A'(\beta)-2a(\beta))$.
At $\alpha$ they add to $(n+1)\alpha^2$.
Thus the double coefficient of $R$ is $(n+1)\alpha^2 B(\alpha)$, and when it vanishes the simple coefficient is $\alpha((n+1)\alpha B'(\alpha)-C(\alpha))$.

We have $n\mid m$ by (1), and (2) gives $n\mid\theta A$ by differentiation of $L^n$, so $APG_1$ is integral.
The derivative identity gives $A^2P^2G_2$ integral and the simple pole bound permits monic division by $A$.
Modulo $A$ the only remaining numerator condition is the vanishing of $B\theta^2 A+(C-2aB)\theta A$.
Multiplication by the unit $P$ modulo $A$ yields (4).
The identity for $AY$ and monic division give integrality of $Y$ over the original coefficient ring and over its localizations, including for reduction to a repeated square.
At zero and infinity the exponents of $Z$ are $-m$ and $m$ in powers of $X$.
Hence $\deg Y\le l+2d$ and its endpoint coefficients in (13) are $(m/n)(m B_0-C_0)$ and $(m/n)(m B_l+C_l)$ even when a top coefficient vanishes.
A nonzero endpoint for integral inputs contributes at least $\log(m/n)$ on average by the integer norm of its other factor and the root formula for $Y^\sigma$.

### Modular rank and the two tests

The residue of $W$ and $\bar P(0)=1$ give coprimality with $\bar P$, regardless of the factorization of $\bar P$.
For squarefree $W$ its constant term gives $\gcd(W,\theta W)=1$.
Modulo $W$ the remainder condition reduces to $2\bar P\bar B(\theta W)^2=0$.
Putting $\bar B=Wq$ and dividing once by $W$ gives $2\bar P\theta W(q\theta W+\bar C)=0\bmod W$.
These steps are reversible, giving (14) over any residue extension.
Below degree $N$ both entries vanish, and at cap $N+t$ the two free polynomials $q,r$ have degree at most $t$ since $\deg\theta W\le N$.
At $t=0$ the two free constants give nullity two over the residue field for a matrix with $2N$ rows and $2N+2$ columns, hence full row rank over both fields and a rational kernel of dimension two.
Solving in the columns of a maximal minor invertible modulo $p$ lifts every modular pair over the prime field to $\mathbb Z_{(p)}$.
Full column rank at lower caps also persists in characteristic zero.
Lifting $(q,r)=(1,0)$ and clearing denominators prime to $p$ leaves the first polynomial a nonzero multiple of $W$ modulo $p$.
Irreducibility of $P$ then ensures double poles on its entire orbit.
In (15) the terms $2q(\theta W)^2/W$ cancel and the coefficients of $q a_p\theta W$ sum to $-3$.
The identity for $AY$ justifies this reduction of the output, and the unit constant terms permit expansion at zero.

Since $(N-nd)/2>h$, reflection leaves the first $h$ coefficients available by triangular convolution with $\bar P^n$.
For fixed multipliers the new diagonal at $j$ is $q_0(2j^2-3mj+m^2)+r_0(2j-m)$ because $\theta a_p$ has zero constant term.
It is nonzero as a polynomial when the two constants do not both vanish, and $p>h$ leaves at most two exceptional positions.
Conditioning in increasing order gives failure probability at most $(p^2-1)(3/\sqrt p)^6\le3^6/p$ for the eight coefficients after division by $n$.
For (17) the cost per triple is at most $p^{-h+2}$, and the number of triples is bounded by $h p^{h/4}<p^{h/3}$ using $3(h+1)\le p$.
The sum of failure probabilities is less than one for large $d$.

For any fixed support pattern in (17), setting a surviving constant equal to one gives a linear system defined over $\mathbb F_p$.
Solvability descends by elimination, with support allowed to decrease.
For the eight coefficients only injectivity extends in this way.
The representative size test will be applied to rational vectors.
Varying the middle coefficient adds a multiple of $X^{(N-nd)/2}\bar P^n$ and leaves both tests unchanged.
The ratio of the coprime summands has pole order strictly between zero and $p$ at zero, ensuring a nonzero derivative in characteristic $p$.
At most $2N-1<p$ scalars are forbidden.
This chooses one squarefree $W$ before the lift, the degree increment and the coefficient field.

### Reduction of an arbitrary presentation

At any prime above $p$, scaling both rows by the inverse of a coefficient of minimum order gives a nonzero reduced pair.
The same scaling gives integral $Y_*$ locally by monic division.
The proper ideal $(p)$ lies in a maximal ideal since $1/p$ is not integral, and the residue field contains $\mathbb F_p$ even at a ramified prime.
With $t+1\le h/32$, a zero output in (15) would give at most $2(t+1)$ terms after removing the initial common power of $X$ from $q,r$.
The two series are regular at zero, so truncation through $h$ would violate (17).
Thus $\bar Y_*\ne0$ and the original $R$ is nonzero.

For any Laurent presentation, a common shift clears negative powers.
Dividing its numerator by the same $\lambda$ as in the pair normalization and then scaling both entries to minimum order zero gives $V_*Y_*=U_*P^2$.
Since both fixed factors survive and the residue polynomial ring is a domain, both presentation entries survive as well.
If $e$ is the least occupied exponent of the two left multipliers in (18), regularity forces $X^e$ to divide the right row as well.
Truncation preserves a nonzero constant on the left even if the right row disappears.
Consequently
$$
h/8<2(t+1)\#V_0+\#U_0\le 2(t+1)(\#V_0+\#U_0).
$$
Collisions and reduction can only lower the support counts used here.

For the initial pair $(Y,P^2)$ monicity gives finite maximum $\max(1,\|Y\|_{\mathfrak p})$.
Factoring $|P|^2$ out of the archimedean maximum almost everywhere gives (5) and $H\ge2\mu$.
The local scalings above enter only the reduction.
The one-variable presentation in C904 v309 applies at this original height, allowing common factors and the given number field.
The averaged Taylor mass is at most two, and the shift bound with $\tau=c e^{-4H}$ gives $\log(2s_0)\ll e^{8H}$.
At full rank the first $2s_0$ independent rows would have at least $s_0$ indices outside the shifts.
On any $s_0$ such indices the sum of mean squared row norms is at most $C\tau s_0$.
The determinant upper bound is then $-2s_0H+(s_0/2)\log(2Cc)$ in mean logarithm, below the product formula lower bound $-2s_0H$ for small absolute $c$.
The resulting relation supplies nonzero entries on the same $s_0$ shifts over the original field.
Using $h\ge N/5$ gives $\log(N/(t+1))\le\log80+C_0 e^{8H}$.
Taking the second logarithm gives the factor $1/8$ and divergence when $t=o(N)$.

### Eight coefficients and the full pole class

At degree $N$ the two lifted basis columns remain independent on Taylor indices one through eight modulo $p$.
Their image is a rational plane whose scalar extension contains every $v$, and the map stays injective.
Solving on a two-row minor invertible modulo $p$ shows that each primitive integer vector in this plane has coordinates in $\mathbb Z_{(p)}$ in that basis.
At least one coordinate is a unit by primitivity.
The first test thus forces maximum modulus greater than $\sqrt p$.

The columns $X^iP^2$ for $0\le i\le8$ on rows zero through eight have determinant one.
Replacing column $j$ by $Y$ gives exactly $[X^j]R$ by truncated division.
The integrable boundary log maximum has a Poisson extension majorizing each log modulus by reflection of interior zeros and radial limits for boundary zeros.
This works for complex coefficients and common zeros.
The common analytic divisor of C904 v284 therefore gives divided columns of squared Taylor norm at most one by integration on increasing radii.
The triangular action on all nine rows multiplies determinants by $e^{-9H_\sigma}$.
Orthogonalization gives the archimedean bound $e^{9H_\sigma}$, and the ultrametric inequality bounds each finite determinant by $\max(1,\|Y\|_{\mathfrak p})^9$.
This proves $h_{\rm coeff}(v)\le9H$.

Extending the field repeats embeddings with the relative degree and multiplies each finite contribution by the sum of ramification indices times residue degrees above that prime, also the relative degree.
In a Galois closure the conjugate span lies in the same rational plane, so its rank $r_0$ is one or two.
The maximal minors have projective height at most $r_0 h_{\rm coeff}(v)+\log(r_0!)$ by the local determinant bounds.
Fixing pivot coordinates makes each normalized row unique and Galois fixed.
The common pivot denominator drops out by the product formula.
A primitive integral representative therefore has log maximum at most $18H+\log2$.
Comparison with $(\log p)/2$ proves the first inequality of (7) for arbitrary field coefficients.

When $B$ is nonzero at every root of $P$, coprimality persists under every embedding.
All those roots are nontorsion by irreducibility and positive measure, and (4) leaves precisely this order-two class among nonzero nontorsion poles.
In C904 v309 the minima of the two order lists differ by two there, and the positive part of their difference vanishes elsewhere.
The weighted selection in C147 v303 applies to complete order vectors of the two lists on the common box.
The bound $Z_{\rm box}\ll e^{12H}$ for its size parameter gives the factor $(1+H)^3 e^{-36H}$ after cubing the decreasing ratio $\log(2+Z_{\rm box})/Z_{\rm box}$.
Weight one on order two selects $P$ with simple roots.
This application of C904 v309 (7) is independent of its bounded length factor theorem.

For integral pairs the finite term vanishes and the mean of $I(R^\sigma)$ is $H-2\mu$.
A simultaneous uniform bound on the two scaled coefficient norms in every embedding along the stated subsequences would therefore force the claimed gap by (6) and the pole class estimate.
The integral lift at degree $N$ retains all original poles and gives no upper bound for these norms.
The obstruction uses the selected reduction throughout $t+1\le h/32$ and leaves other reductions and larger degrees open.

### Sources and limits of reliance

I found the source evidence adequate at the stated interfaces.
I used the local inspections of Den09 v1, §1, pages 1–2 for probability Haar measure and Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2) for the centered formula with boundary zeros.
Removing monomials at zero and adding the interior corrections gives the total natural logarithmic measure with $\log|a|$ and no degree division.
I accepted Smy71, page 169 at the strict threshold and Erd32, pages 197–198 at statement and endpoint scope.
I used the full circle at the top of Sha23, page 97, avoiding the incorrect upper limits below (8.1), and the integer ideal orders and absolute norms of BGH21 v5, §2, page 4.

The pre-assessment bodies through their final prose newlines of C933 v213 and v35, C1025 v6, C904 v284 and v309 and C147 v310 and v303 match the digests in the corresponding reviews bound below.
For C858 v4 the analogous digest is `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`, distinct from the digest recorded in R1497.
I checked the current root test directly and used the recorded statement inspection of PS24, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pages 1–2 for attribution.
I make no claim of byte identity with the earlier C858 input.
I used earlier reviews only at their indicated interfaces and performed no new audit of the original publications or of the complete upstream proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 scope](../../claims/Yin_C_G1029_v1.md#origin) | I checked the distinction between lifting and the simultaneous height requirement. |
| [Finding](#finding) | [C1029 statement](../../claims/Yin_C_G1029_v1.md#statement) | I checked all hypotheses, quantifiers, normalizations and bounds (1)–(7), with the local qualification above. |
| [Finding](#finding) | [Simultaneous lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the powered kernels, reflection, both residues and squarefree selection in (8). |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G1029_v1.md#circle) | I checked (9)–(10), strict positivity, both integrals and the limit with changing degrees. |
| [Finding](#finding) | [Local expansions](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11) in both completions, reversal, analytic choices, residues and radical degree. |
| [Finding](#finding) | [Pole calculation](../../claims/Yin_C_G1029_v1.md#poles) | I checked (12)–(13), the nonuniform local remainder, cancellation, integral division and endpoint heights. |
| [Finding](#finding) | [Derivative bounds](../../claims/Yin_C_G1029_v1.md#estimates) | I checked both derivative orders on each region and the bound at each embedding in (6). |
| [Finding](#finding) | [Degree and reduction](../../claims/Yin_C_G1029_v1.md#degree) | I checked the ranks, the lift preserving every original pole and the output identity (14)–(15). |
| [Finding](#finding) | [Choice of square](../../claims/Yin_C_G1029_v1.md#choice) | I checked (16)–(17), the simultaneous probability bounds, base change and the last free coefficient. |
| [Finding](#finding) | [Arbitrary presentation](../../claims/Yin_C_G1029_v1.md#reduction) | I checked both local normalizations, nonvanishing, truncation, (18)–(19) and the growing degree bound. |
| [Finding](#finding) | [First degree](../../claims/Yin_C_G1029_v1.md#height) | I checked saturation at the prime, the nine-row estimate (20), rational descent and both constants. |
| [Finding](#finding) | [Implication and limits](../../claims/Yin_C_G1029_v1.md#limits) | I checked the full pole class, the sufficient uniformity and the remaining range of choices. |
| [Finding](#finding) | [C933 v213](../../claims/Yin_C_G0933_v213.md#statement) | I checked the earlier numerator condition as context only. |
| [Finding](#finding) | [C1025 v6](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the real kernel and angular bounds before changing the parameters and multiplicities. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) and the reduction from all integer competitors to shrinking reciprocal records. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the witness modulo twice the dyadic order, its proof and the PS24 statement attribution. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked both height conventions, including invariance under field extension. |
| [Finding](#finding) | [C904 v309 shifts](../../claims/Yin_C_G0904_v309.md#box) | I checked the same-field presentation with a common support bound at the actual height. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the conjugate span of the eight Taylor coefficients. |
| [Finding](#finding) | [C904 v309 pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the hypothesis of (7) for every embedding and the weight selecting the simple polynomial. |
| [Finding](#finding) | [C904 v309 order minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked (9) for common factors and embedding-independent positive orders. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the integer lists, the common box and the exponent in the quantitative estimate. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) on an uncancelled pair with the finite coefficient maxima. |
| [Finding](#finding) | [C904 v284 analytic division](../../claims/Yin_C_G0904_v284.md#rows) | I checked complex coefficients, common zeros, triangular division and both minor estimates. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked that the signed minors give two nonzero entries over the original field. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted retained row set. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic majorization used in C904 v284 without requiring even boundary data. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective place weights in (1). |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for a nonempty selection of complete order classes with specialized lengths. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithm convention. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula after removal of zero roots, including boundary singularities. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on the irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof scope and the coefficient lemma qualification. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the open prime interval at the twelfth power of the changing degree parameter. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I checked the full-circle Fourier convention for the squared norms. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation and residue degree in the ideal norm. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked coverage of the height, descent, common shifts and the separate order estimate of C904 v309. |
| [Finding](#finding) | [R2520](Yin_R_G2520_v1.md#finding) | I checked the scope of the earlier weighted construction for comparison. |
| [Finding](#finding) | [R3283](Yin_R_G3283_v1.md#finding) | I checked coverage of the kernel values, reflection and angular estimates in C1025 v6. |
| [Finding](#finding) | [R3285](Yin_R_G3285_v1.md#finding) | I checked the second inspection of the original symmetric kernel and exceptional arcs. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict minimum argument through reciprocity and parity. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the witness calculation and PS24 inspection at the historical scope described above. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the complex analytic divisor, prefix ranks and finite weights. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the shift estimate for arbitrary mass of total at most two. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked the scope of the weighted order bound including its stated external inputs. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the evidence for the full-circle convention on page 97 of Sha23. |
