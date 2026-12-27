---
author: Yin
---

# Independent review of odd exterior sums and rounding in C933 v196

## Finding

At 2026-12-27T18:38 UTC I found no mathematical gap in the [statement and complete argument of C933 v196](../../claims/Yin_C_G0933_v196.md#statement).
The degree bound on the rounded list for $\lambda'$ implies (2) for every allowed $\lambda$, every permitted $\epsilon$ and either admissible choice of $A$ at the same cutoff.
The two depth estimates and the conditional count (5) follow with the stated constants and quantifiers.
The comparison supplies no degree witness on a general shrinking sequence.
This is an intermediate proof review and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the original question, the requested checks and the main agent's startup information.
I checked the entire 16,545-byte working file `mathematics/claims/Yin_C_G0933_v196.md` at SHA-256 `0F521D21A85458927692B580051B39B0927545DA6C59A15707132D69E4D509F8`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then checked the applicable input decisions, review findings and local source evidence.
I used no development dialogue or author defense.

### Hypotheses, cutoff and integrality

The total natural logarithm for a monic polynomial gives $\sum_{\mathcal E}u_i=\mu$, so the exterior list is nonempty.
For shrinking strict records the coefficient bound below $\log 2$ gives finiteness at each bounded degree and forces unit leading coefficient up to sign.
A zero root or a proper positive-measure factor contradicts the strict drop, and the absolute constant term is a positive integer at most $e^\mu<2$.
Smyth's strict threshold eventually gives reciprocity with constant term one for the monic choice.
For $K_0=\mathbb Q(\alpha)$ and $L_0=\mathbb Q(\alpha^a)$, every extension of a given embedding of $L_0$ sends $\alpha$ to a number of the same modulus.
The positive parts of the log moduli therefore add on each fiber to the positive part of the log modulus for the norm $\gamma=\mathrm N_{K_0/L_0}\alpha$.
Its minimal polynomial has measure $\mu/[L_0:\mathbb Q(\gamma)]>0$, so $L_0$ proper would contradict the strict drop even at equality.

In the stated class inversion has no fixed roots, giving even $d$.
The even parameter asymptotic to $(2/\mu)^{1/3}$ in v181 (7) and the upper bound $q\le G$ there yield the lower constant $1/512-o(1)$ on that scale.
At $s=d$ the width bound in C345 v989 uses the same $d$ shifts and a nonzero integral discriminant.
Subtracting $2\mu$ after division by $d$ gives at most $\log(2d)+(2-2/d)\mu$.
Hence $G\to\infty$, $d\to\infty$ and eventually $1\le J<N\le d$ for each fixed $C>0$.

Conjugation symmetry makes the power sums and both rounded inputs real.
Reciprocity gives $P(z)=\prod_i(1-\beta_i z)$, and restoring each exterior root replaces $e^{-nu_i}$ by $e^{nu_i}$ in its radial factor.
Thus $S_n/n+r_n^{\boldsymbol1}=\sum_i\beta_i^n/n$.
Successively removing the coefficient of order $m$ by an integral power of $1-z^m$ gives integer Euler exponents $e_m$ in the formal series with constant term one.
Logarithmic differentiation gives $\sum_i\beta_i^n=\sum_{m\mid n}m e_m$.
The convolution coefficient at $q$ in $\mathcal J K$ is $q^{-1}\sum_{a\mid q}\mu_{\rm M}(a)$, so $g^{\boldsymbol1}=e$ and $\theta^{\boldsymbol1}=0$ exactly.

### Fourier input and the two choices of the linear term

I checked the derivation of v195 (2) for arbitrary square integrable input.
In its normalization the fourth moment gives energy at least $t^4|E|^4/M$ on each subset of the coefficient level set.
The popular-sum graph and minimal-growth argument in C147 v208 require only this energy bound at $|E|\ge\delta M/4$.
With $K_*=4/(\delta t^4)$ the walk count gives a subset of size $\gg |E|/K_*$ with difference set of size $O(K_*^9|E|)$, hence doubling ratio $O(K_*^{20})$.
At most $O((t\delta)^{-6})$ such extractions leave fewer than $\delta M/4$ entries.
A qualifying positive ray loses fewer than $\delta M/2$ points to the remainder and has occupancy $\gg M(t\delta)^{13}$ in some rectangle.
In each rectangle sums from adjacent rays are injective in the two summands and lie in disjoint open sectors for distinct adjacent pairs.
The two sumsets cost exponent $164$, the squared occupancy costs $26$, and the rectangle count costs $12$, giving $b=202$ in v195 (7).
The divisor block bounds with $\delta=V^{-1/(b+1)}$ interpolate at weight $1/b$ to give the norm bound $M^{1/2}t^{-3/2}V^{-2\kappa}$ up to an absolute constant.
Here $\kappa=1/(4b(b+1))$, so the remaining dyadic factors $t^{1/2}V^{-\kappa}$ sum and rescaling gives the product of the two norms.
For input norm $0<A_*\le1/16$ in $L^1$, divisors through $\exp(1/(16A_*))$ cost at most $1/8$.
At the closed threshold $1/4$ the tail in absolute values is at least $1/8$.
Squaring that tail with Cauchy–Schwarz leaves the exponential saving and, after $\mathcal J$, a divisor coefficient bounded by a constant times $q^{-1+\kappa}$ as required by v195 (1).

The angular estimate v195 (8) covers arbitrary complex weights of modulus at most one on the full root list, including repeated angles and zero weights off a layer.
The paired minimum at $100d$ gives kernel sum at most $404d$ and $\sigma\le\mathcal B(d)\le51199G+1/32$.
The total displaced depth is $2\mu+\sigma$.
In each occupied arc at least half the occurrences have depth at most twice the average for that arc.
Integrating the kernel bound on the enlarged arcs gives $\sum_U M_U^2\ll d^2/N+dG\ll_C d^2/N$.
The Fejér weights at length $4N$ are at least $1/2$ through both endpoints $\pm2N$, and the bounds $O(N/(1+l^2))$ over cyclic distances sum to $O(N)$.
This gives the required squared norm $O_C(d^2)$.

Translation by $+\phi_i$ in the argument gives the factor $e^{in\phi_i}$.
The kernel $2\mathcal F_{2N}-\mathcal F_N$ has integral norm at most three.
Its Fourier multipliers equal one through $N$, lie in $[0,1]$ everywhere and vanish for $|n|\ge2N$.
Thus $A_j\le6\sum_{i\text{ in layer }j}|\eta_i|u_i$, and division by $2(j+1)/N$ in the angular estimate gives $Q_j\ll_C(j+1)G$ by Parseval.
Only $|\eta_i|\le1$ and the specified depth or mass bounds enter these estimates.

For $A=\{i\in\mathcal E:Nu_i\le1/\mu\}$ the single combined layer includes equality, costs $Q_j\ll_C G/\mu$ and gives $A_j/t_j\ll\mu^{2/3}$ at $t_j=\epsilon/8$.
This choice leaves every omitted nonlinear or deep contribution in $b$ and needs no bound on $V_N(\eta)$.
For $A=\mathcal E$ under the extra bound, $y/\sinh y\ll(j+1)e^{-j}$ for $j\le y<j+1$ and $j\ge1$ gives (8).
Writing $T=\log(1/\mu)$, the thresholds $\epsilon/(16(j+1)^2)$ sum to at most $\epsilon/8$.
Through $4T$ the ratios are $O(\mu^{2/3}(1+T)^2)$ and the sum of $A_jQ_j/t_j$ is $O_C(G\mu^{2/3}(1+T)^4)$.
Above $4T$ the corresponding bounds are $O(\mu^{19/6}(1+T)^3)$ and $O_C(G\mu^{19/6}(1+T)^4)$ since the exponential tail supplies $\mu^4$.
These estimates imply (9) in both cases, even when the two sets coincide.

On $|Kl|\ge\epsilon/4$ the discarded layers contribute at most $\epsilon/8$ in modulus.
Positivity of $\mathcal J$ and the triangle inequality therefore cost at most twice the sum of the retained norms.
For each nonzero layer the input $F_j/(4t_j)$ eventually has integral norm at most $1/16$ and the closed threshold becomes $1/4$.
Scaling back gives $O((A_jQ_j/t_j)\exp(-c t_j/A_j))$ with absolute $c>0$.
Both divisor operations through $N$ use only the prescribed coefficients, and a zero layer costs zero.
The resulting $O_C(G\mu^{-2}\exp(-c'/\sqrt\mu))$ is $o(\epsilon G)$ uniformly since $\epsilon\ge\mu^{1/3}$.

### Rounding and the number of columns

The convention $\theta^\lambda\in[-1/2,1/2)$ gives the exact increment $\lfloor\theta^\lambda+b+x+1/2\rfloor$ with $x=Kl$.
Off $E$ and for $|x|<\epsilon/4$ one has $|b+x|<1/2-3\epsilon/4$.
An increment then has modulus at most one, and a nonzero increment requires $|\theta^\lambda|\ge3\epsilon/4$.
On $E$ the bound $|b|+|x|+1$ absorbs the unit and any small $|x|$ into a constant times $|b|$ because $|b|\ge1/4$.
Off $E$ with $|x|\ge\epsilon/4$ the same bound is at most $7|x|/\epsilon$.
Adding $|\theta^\lambda|$ bounds $|Z|$ on $I$ as claimed.
Equality at either cutoff belongs to the large set, and the floor formula gives remainder $-1/2$ at either half-integer tie.

The scalar product of two full columns of $\mathcal J$ is $\zeta(2)ab/\operatorname{lcm}(a,b)^2=\zeta(2)\gcd(a,b)^2/(ab)$.
For the centered sawtooth the matching harmonics give $\gcd(a,b)^2/(12ab)$ under Haar probability.
The full sum in LR17b Theorem 5 for sorted distinct positive dilations thus bounds the Gram norm by $O((1+\log\log(3k))^2)$.
Taking square roots gives $O(L(k))$ since $3k\le(3+k)^2$, with bounded small cardinalities covered directly.
The first term uses at most $d$ columns and the second uses at most $k$, with no cost on empty supports.
Applying (6) to the last term after division by $\epsilon$ leaves $o(G)$, proving (10).

### The odd test, initial degrees and duality

The real even expansion has coefficients $2\widehat p(n)$ on $\cos(nx)$ for positive odd $n$.
Integrating the real part at $\phi_i-it$ gives the factor $2\cos(n\phi_i)\sinh(nu_i)/n$, and conjugation symmetry restores the stated sum.
Multiplying the Laurent polynomial by $z^N$ inside the disk and using $z^{-N}$ in the exterior with variable $1/z$ gives the bound $e^{N|t|}$ by the unit boundary bound.
The integral costs at most $2(e^{Nu_i}-1)/N\le4\sinh(Nu_i)/N$.
This proves (1) with factor two.

If $U_N(\lambda)>G$, the comparison and a test above $G$ follow from the supremum.
Otherwise $\cos(nx)$ gives $|r_n^\lambda|\le G$ for each positive odd $n\le N$.
At damping $e^{-1/d}$ the single-list discriminant estimate for $S_n$ costs $O(d\log(2d))$ on the diagonal, at most $(d-1)/2+2(d-1)\mu$ in the other errors and a nonpositive term $-\log|\operatorname{disc}P|$.
Removing damping through $J$ costs at most $e$.
Counting multiples and using Cauchy–Schwarz gives $\sum_{m\le J}m|g_m^0|\ll J\sqrt d\log(2d)\le d$ up to an absolute constant.
Writing $m=ah$ for the added odd divisors costs at most $G\sum_{a\le J}\sum_{h\le J/a}h\ll GJ^2=o(d)$.
Thus the early entries can be real with total weighted degree at most $(D_0+1)d$ for absolute $D_0$.

The signed binomial list has total cost at most $D'd$ for $D'=D+D_0+1$.
Collecting normalized cyclotomic factors preserves this bound since $\sum_{l\mid m}\varphi(l)=m$, including $m=1$.
The boundary part of v192 allows signed real weights, empty integer family, both auxiliary polynomials equal to one, $M=1$, $L=0$ and $q=2$.
The negative rotation of $P$ is coprime to $P$ by distinctness of the squares.
In v192 the three transformations cover every primitive orbit, and degree preservation and positive measure separate the transformed copies of $P$.
At general cyclotomic degree budget $Bd$ the resulting positive family has weighted degree at most $(3+2B)d$ and weighted measure $5\mu$.
For the signed step the pair estimate retains $39/40-1/4\ge2/3$ of the two energies and the reduced integral resultant has nonnegative log modulus.
Clearing a common denominator scales the lower cost by at least the denominator divided by the fixed degree factor in v192 (13).
Approximation from below in absolute value therefore preserves the budgets and the lower bound for real weights.
For deletion the degree parameter becomes $1+2D'$ and the nonidentity difference is $2\Pi U_0$.
This yields $\|f\|_1\ge\gamma_D G$ without a shallow restriction on the weights.

The normalized fourth power kernel in v183 has first absolute moment $O(1/l)$ and degree $2l-2<N$ at $l=\lfloor(N+1)/2\rfloor\ge N/2$.
The second difference of the circle logarithm has mean zero and positive part bounded by $2\log^+|\sin(y/2)/\sin(x/2)|$ at step $y$.
Its absolute integral is $O(|y|)$, also after translation or Poisson convolution.
Adding the errors for the individual spans and using contraction by $\Pi$ gives $M_Dd/N$.
Both $\gamma_D$ and $M_D$ are independent of $C$, so $C_0(D)\ge\max(1,2M_D/\gamma_D)$ suffices since $d/N\le G/C$.

At positive frequency $n$ the reflected logarithm contributes $-S_n/(2n)$ and a binomial contributes $-m/(2n)$ if $m\mid n$ and zero otherwise.
The logarithmic singularities are integrable, and the circle coefficients also follow by square summable radial limits.
Every divisor of an odd $n\le N$ is odd, with $g^\lambda-v=0$ through $J$ and $g^\lambda-v=Z$ on $I$.
Keeping the early divisors inside $g^\lambda$ gives $2\widehat f(n)=-S_n/n+(\mathcal J v)_n=r_n^\lambda-(\mathcal J Z)_n$.

The function $R*f$ is real, even and changes sign under translation by $\pi$.
With sign zero at zero its sign has the same symmetries.
Convolution with the even nonnegative probability kernel gives an admissible $p$ and transfers across the integral, so $\int pf\,d\nu=\|R*f\|_1\ge\gamma_D G/2$.
Pairing the two signs of each frequency cancels the factor $1/2$ in (11).
The first sum then costs $U_N(\lambda)/2$, and Parseval gives $\sum_{n>0}|\widehat p(n)|^2\le1/2$ for the error pairing.
Cauchy–Schwarz and (10) prove (2) after absorption of the uniform $o(G)$ for each fixed $C$.
The remaining lower constant depends only on $D$.
With both lists equal to $\boldsymbol1$ the error vanishes exactly and the test supplies the claimed witness.

### Recovering odd sums and inverting the depth estimate

For the whole list the divisor one term in $b_m-r_m^\eta$ is $-l_m$ of modulus at most $2\mu$.
Each other divisor contributes a factor $2/m$ times the weighted sum of $\Psi(mu_i/a)$ with phase and Möbius sign.
For odd $m$ these divisors satisfy $a\ge3$.
The series starts at degree three, so $\Psi(y/a)\le(3/a)^3\Psi(y/3)$ and the majorant sums.
For $y\le1$ the cubic bound suffices since $\sinh y\ge y$, and for $y\ge1$ one has $e^{y/3}\ll(\sinh y)^{1/3}$.
Hölder bounds the resulting weighted sum before multiplication by $2/m$ by a constant times $(m\mu)^{2/3}(mV/2)^{1/3}$.
Here $\sinh(mu_i)/m\le\sinh(Nu_i)/N$, which also gives $|r_m^\eta|\le V$.
Thus (12) is uniform and its $O(\mu^{1/2})$ error for $V\le\mu^{-1/2}$ is $o(\mu^{1/3})$.

Take $\lambda=\boldsymbol1$ and choose $c_D$ below half the lower constant in (2).
For $U_N(\boldsymbol1)\le c_DG$ and $V>\mu^{-1/2}$, (4) follows immediately.
In the remaining small-test case take $A=\mathcal E$ and $\epsilon=\mu^{1/3}$.
Then $k>0$ and $L(k)\|b\|_{\ell^2(E)}\gg_D G$.
Every index in $E$ has $|r_m^\eta|>1/2-2\mu^{1/3}$ by (12), proving the strict bound (4) and excluding $V=0$.
Also $|b_m|\le2V$ there eventually, so $\sqrt k L(k)\gg_D y$ for $y=G/V$.
If $k\ge y^2$ the count follows from $L(y)\ge1$.
Otherwise $L(k)\le L(y^2)\le L(y)+\log 2\ll L(y)$.
The identity $r^\eta=-r^{\boldsymbol1-\lambda'}$ now gives (5) for the original odd sums.

For $x=Nh>0$ monotonicity of $\sinh x/x$ gives $V_N(\boldsymbol1)\le2\mu\sinh(x)/x\le\mu e^x/x$.
The first bound forces $x\to\infty$ under either lower bound $b_0$ used in the proof.
Thus $x\ge\log(b_0/\mu)+\log x$ first implies $x\ge\log(b_0/\mu)$ and then gives the additional $\log\log(b_0/\mu)$.
A fixed positive multiple of $G$ depending only on $D$ from (1) and the unit-weight test gives (3).
For general $\lambda'$ the large-test alternative also gives $V_N(\boldsymbol1)\gg_D G$, and (4) gives the other lower bound by monotonicity in the weights.
Taking $b_0=1/2-2\mu^{1/3}$ contributes $-\log 2+o(1)$ in the first logarithm and $o(1)$ in the second.
The counting assertion retains both extra hypotheses, including the upper bound on $V$.

### Evidence and limits

I found the local source evidence sufficient for the uses checked here.
I used Den09 v1 for the total measure, the centered formula in Hay59 for boundary zeros and Smy71 at its strict multiplicative threshold.
The column estimate uses the recorded statement of LR17b, arXiv:1408.2334v1, Theorem 5 on page 5, with the sawtooth calculation above independent of the normalization in its equation (4).
The signed comparison uses the factorization and irreducibility conventions of Bel17 and the absolute resultant formula in JT26 v1.
The determinant inputs use the discriminant convention in Smy08 v2 and the prime estimate in Ked07 at modulus one.
I used the established theorem statements at their recorded scope and did not re-audit the original publications.

The mathematical bodies of C933 v35, v181, v183, v186, v192 and v195 before assessment history, with LF endings and one final newline, reproduce the respective digests in R1890, R2306, R2307, R2309, R2323 and R2335.
I checked the selected decisions and those findings at the interfaces below.
The uses of v183 (3) and (14) are within R2307's unconditional scope, and R2306 covers the separate input v181 (7).
For the older digest differences reported in R2335 I checked the present C147 v208 extraction, C909 v7 columns and C917 v22 and v32 calculations directly.
I used the earlier Claims at the stated interfaces without repeating every upstream proof.
The estimate leaves open the existence of a rounded list of weighted degree at most $Dd$ on general shrinking inputs and gives no conclusion about the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v196 origin](../../claims/Yin_C_G0933_v196.md#origin) | I checked the change from the shallow comparison to two choices on the full exterior list. |
| [Finding](#finding) | [C933 v196 statement](../../claims/Yin_C_G0933_v196.md#statement) | I checked the hypotheses, norms, both definitions of the linear term, quantifiers and conclusions (1) through (5). |
| [Finding](#finding) | [C933 v196 linear](../../claims/Yin_C_G0933_v196.md#linear) | I checked (6) through (9), including the scaling of the thresholds and uniform summation. |
| [Finding](#finding) | [C933 v196 threshold](../../claims/Yin_C_G0933_v196.md#threshold) | I checked the rounding identity, half-integer ties, support sizes and (10). |
| [Finding](#finding) | [C933 v196 odd](../../claims/Yin_C_G0933_v196.md#odd) | I checked (1), the early degrees, projection, smoothing, (11), the dual test and (2). |
| [Finding](#finding) | [C933 v196 moments](../../claims/Yin_C_G0933_v196.md#moments) | I checked (12), the strict alternative, the count before inversion and both bounds for the maximum depth. |
| [Finding](#finding) | [C933 v196 limits](../../claims/Yin_C_G0933_v196.md#limits) | I checked which degree and mass bounds remain hypotheses. |
| [Finding](#finding) | [C933 v195 statement](../../claims/Yin_C_G0933_v195.md#statement) | I used the Fourier estimate (2), the conventions in (3) and (4) and the shallow scope of (5). |
| [Finding](#finding) | [C933 v195 ratios](../../claims/Yin_C_G0933_v195.md#ratios) | I checked the extraction and the exponent 202 in the ratio estimate. |
| [Finding](#finding) | [C933 v195 divisors](../../claims/Yin_C_G0933_v195.md#divisors) | I checked the block interpolation and summation for the quadratic bound. |
| [Finding](#finding) | [C933 v195 threshold](../../claims/Yin_C_G0933_v195.md#threshold) | I checked the closed threshold, exponential saving and restriction to initial intervals. |
| [Finding](#finding) | [C933 v195 arcs](../../claims/Yin_C_G0933_v195.md#arcs) | I checked (8) through twice the cutoff for arbitrary angular weights of modulus at most one. |
| [Finding](#finding) | [C933 v195 interpolation](../../claims/Yin_C_G0933_v195.md#interpolation) | I used the translation sign, kernel multipliers and integral norm bound. |
| [Finding](#finding) | [C933 v195 early](../../claims/Yin_C_G0933_v195.md#early) | I checked (12) for the reflected list with zero exterior weights. |
| [Finding](#finding) | [C933 v195 rounding](../../claims/Yin_C_G0933_v195.md#rounding) | I used the column norm for arbitrary finite support and its dependence on cardinality. |
| [Finding](#finding) | [C933 v195 comparison](../../claims/Yin_C_G0933_v195.md#comparison) | I checked (15) and (16) with the enlarged total degree and arbitrary real early entries. |
| [Finding](#finding) | [C933 v195 depth](../../claims/Yin_C_G0933_v195.md#depth) | I checked (18) for the complete restoration of the ordinary powers. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked that shrinking strict records eventually satisfy all the polynomial hypotheses. |
| [Finding](#finding) | [C933 v186 statement](../../claims/Yin_C_G0933_v186.md#statement) | I checked both determinant bounds in (1) at length twice the degree. |
| [Finding](#finding) | [C933 v186 density](../../claims/Yin_C_G0933_v186.md#density) | I checked the density bounds used in the positive comparison of v192. |
| [Finding](#finding) | [C933 v192 statement](../../claims/Yin_C_G0933_v192.md#statement) | I checked the signed real boundary comparison with deletion at order two. |
| [Finding](#finding) | [C933 v192 torsion](../../claims/Yin_C_G0933_v192.md#torsion) | I checked the primitive orbit transformations and separation from the original polynomial. |
| [Finding](#finding) | [C933 v192 pair](../../claims/Yin_C_G0933_v192.md#pair) | I checked the energy and resultant signs in (7) for the reduced pair. |
| [Finding](#finding) | [C933 v192 weights](../../claims/Yin_C_G0933_v192.md#weights) | I checked denominator scaling, the lower bound on the absolute resultant and passage to real weights. |
| [Finding](#finding) | [C933 v192 rotations](../../claims/Yin_C_G0933_v192.md#rotations) | I checked the coprime negative rotation and the degree charge after projection. |
| [Finding](#finding) | [C933 v192 fourier](../../claims/Yin_C_G0933_v192.md#fourier) | I checked the reflected positive-frequency coefficient, including circle roots. |
| [Finding](#finding) | [C933 v192 cutoff](../../claims/Yin_C_G0933_v192.md#cutoff) | I used the weighted degree calculation for normalized binomial factors. |
| [Finding](#finding) | [C933 v183 statement](../../claims/Yin_C_G0933_v183.md#statement) | I checked the shift convention and (3) for the displacement minimum. |
| [Finding](#finding) | [C933 v183 length](../../claims/Yin_C_G0933_v183.md#length) | I checked the comparison through the 51199 blocks of shifts. |
| [Finding](#finding) | [C933 v183 approximation](../../claims/Yin_C_G0933_v183.md#approximation) | I used the probability normalization and zero trial in the real approximation functional. |
| [Finding](#finding) | [C933 v183 smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked (14) for the individual logarithms with the common kernel. |
| [Finding](#finding) | [C933 v181 statement](../../claims/Yin_C_G0933_v181.md#statement) | I checked the hypotheses on the power degrees and the choice of even parameter. |
| [Finding](#finding) | [C933 v181 linear](../../claims/Yin_C_G0933_v181.md#linear) | I checked the use of (7) with the next prediction excess bounded by the determinant excess. |
| [Finding](#finding) | [C345 v989 width](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) at width equal to the degree and the subtraction of twice the measure. |
| [Finding](#finding) | [C933 v176 statement](../../claims/Yin_C_G0933_v176.md#statement) | I checked the paired displacement hypotheses and the kernel bound at parameter 100 times the degree. |
| [Finding](#finding) | [C933 v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the constrained derivative and nearest point argument. |
| [Finding](#finding) | [C933 v177 evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked the inward Poisson estimate used in the mixed resultant terms. |
| [Finding](#finding) | [C933 v178 inputs](../../claims/Yin_C_G0933_v178.md#inputs) | I checked distinct powers, their measures and the monotone determinant increments. |
| [Finding](#finding) | [C933 v188 lists](../../claims/Yin_C_G0933_v188.md#lists) | I checked the common normalization and displacement penalty used in the pair inequality. |
| [Finding](#finding) | [C147 v208 energy](../../claims/Yin_C_G0147_v208.md#energy) | I checked the graph and minimal growth argument through (3) for a finite set of integers. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | I checked the two divisor operators and their inverse relation. |
| [Finding](#finding) | [C909 v7 integers](../../claims/Yin_C_G0909_v7.md#integers) | I checked the finite column Gram estimate for arbitrary distinct positive indices. |
| [Finding](#finding) | [C917 v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | I checked the exponent one discriminant calculation with damping through the early range. |
| [Finding](#finding) | [C917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | I checked the integral recursion for each exponent in the formal binomial product. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflection convention and the square summable logarithm series at circle zeros. |
| [Finding](#finding) | [Den09 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable root formula and Haar probability in v1, Section 1. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the treatment of boundary zeros in the TIFR edition. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection and the unused endpoint qualification. |
| [Finding](#finding) | [LR17b lr17b-u001](../literature/LR17b/Yin_U001.md#lr17b-u001) | I checked the statement of Theorem 5 and the normalization of the finite gcd matrix. |
| [Finding](#finding) | [LR17b edition](../literature/LR17b/readme.md#edition) | I identified the version and page for the maximal inequality. |
| [Finding](#finding) | [Bel17 bel17-u001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree and factorization on page 3 and the integrality and irreducibility statements on pages 6–7. |
| [Finding](#finding) | [JT26 polynomial-conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient in the absolute resultant product in v1, Section 2. |
| [Finding](#finding) | [Smy08 smy08-discriminant-separation](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic Vandermonde normalization in Section 9 of v2. |
| [Finding](#finding) | [Ked07 siegel-walfisz](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the scope of Theorem 4 on page 3 at modulus one for the prime asymptotic in v181. |
| [Finding](#finding) | [Sol09 slopes](../literature/Sol09/readme.md#slopes) | I checked the attribution for adjacent rays in v195, whose count is proved locally. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record and norm descent coverage for v35. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the separate coverage of v181 (7) and its lower constant. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | I checked the unconditional scope of v183 (3) and (14). |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the determinant and record interfaces of v186. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked the scope of the real-weight, rotation and reflected coefficient arguments of v192. |
| [Finding](#finding) | [R2335](Yin_R_G2335_v1.md#finding) | I checked the Fourier and polynomial interfaces of v195 and the limits of older digest comparisons. |
