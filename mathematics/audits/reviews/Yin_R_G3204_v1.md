---
author: Yin
---

# Weighted counts in orders and absolute values in the Fourier sum

## Finding

At 2027-01-01T07:12 UTC I independently reviewed the complete working candidate [C1023 v1](../../claims/Yin_C_G1023_v1.md#statement) for Sheng Yin.
The SHA-256 of the entire file I reviewed was `291F69651F120D2023F390E4ECE7AA45ABEE2CA3DC181524C3480CDE270A760C`.
I find the assertions (1) through (6) and the stated limits justified, with no unresolved mathematical gap at this scope.
Equation (2) is conditional on a common pair $s,B>0$ for the specified records.
The existence of that bound remains open in this argument.
This finding concerns an intermediate Claim and gives no Task verdict.

I worked as a separate agent in a fresh context and had no role in developing the proof.
I received the fixed candidate, the objective, the review instructions and the responsible agent's startup facts.
I initially excluded assessment histories and formed my findings from the candidate and the relevant mathematical bodies, including the norm identity in C231 part D and its embedding proof in C933 v35.
I then checked the applicable decisions, C231's detailed proof after its history, the source evidence and the matching passages of R1436, R1890 and R515.
I used no development dialogue, author defense or prior verdict to form the initial findings.

### The order and the reduction to strict records

The embedding matrix has full rank because a basis combination separating the finitely many embeddings gives an invertible Vandermonde matrix whose columns lie in its column span.
For $d=1$ the separation condition is empty and the Vandermonde matrix has entry one.
Passing to scaled real and imaginary rows preserves rank and makes a complex place contribute $2|\sigma x|^2$ to the squared norm and $2(|\sigma x|^2-1)_+$ to $D$.
The bound $D\ge E$ and the positive least singular value of the lattice basis dominate both unnormalized sums by a constant times a convergent product of one-dimensional Gaussian series.
The discrete lattice meets the sphere of radius $\sqrt d$ in finitely many points.
Its roots of unity form a finite group whose image in one embedding exhausts the roots of $X^{w_R}-1$ by the permutation product argument.
The primitive root thus obtained has degree $\varphi(w_R)\le d$.
In $\varphi(m)^2/m$ the prime-power factor $p^{\ell-2}(p-1)^2$ is at least one for odd $p$ and at least $1/2$ for $p=2$, giving $w_R\le 2d^2$.

For a generating unit the positive logarithms sum to $\mu$ with one term per embedding of the original field.
The inequalities $e^t-1\ge t$ and $(e^t-1)(e^u-1)\ge0$ for $t,u\ge0$ give the two bounds in (1), including $k=0$ and powers of smaller degree.
One expanding embedding separates distinct powers even after multiplication by roots of unity.
Each orbit has $w_R$ elements, so its contribution after normalization is exactly the weight of the power.
For $0\le k\le 1/\mu$ each weight is at least $e^{-s(e^2-1)}$.

The coefficient bound $2\binom{\ell}{i}$ at multiplicative measure at most two includes the leading coefficient and gives attainment at each bounded degree.
The constant two supplies the degree-zero minimum $\log 2$.
Since $1<\theta_0<2$, the first index $j$ reaching a positive value at most $m(f)<\log\theta_0$ is positive and gives a strict decrease.
The minimizing polynomial has degree $j$, content one and leading coefficient of modulus one.
Removing a zero root would preserve its measure, and the nonzero constant coefficient has modulus at most $e^{\mathfrak m_j}<2$.
A nontrivial factorization would yield a lower-degree integer factor of positive measure at most $\mathfrak m_j$ by additivity and nonnegativity.
The monic representative therefore gives an irreducible unit polynomial, and the constant term makes its root invertible in its generated order.

The root is different from zero and one and $e^{\mathfrak m_j}<\theta_0$, so Smyth's strict theorem gives reciprocity.
For a putative degree drop to $L=\mathbb Q(\alpha^n)\subsetneq K$, all extensions of a given embedding of $L$ have the same modulus on $\alpha$.
For $\gamma=N_{K/L}\alpha$ and each such embedding $\tau$, this gives $\sum_{\sigma\mid\tau}(\log|\sigma\alpha|)_+=(\log|\tau\gamma|)_+$.
The norm is an integral unit and each embedding of $\mathbb Q(\gamma)$ occurs $[L:\mathbb Q(\gamma)]$ times.
Thus $0<m(\gamma)=\mathfrak m_j/[L:\mathbb Q(\gamma)]\le\mathfrak m_j$ at smaller degree, contradicting strict decrease even at equality.
The application of (1) only uses the original generating unit.
For the root selected by the hypothesis, $B\ge(1+\lfloor1/\mathfrak m_j\rfloor)e^{-s(e^2-1)}>e^{-s(e^2-1)}/\mathfrak m_j$.
Together with $m(f)\ge\mathfrak m_j$ and the complementary range $m(f)\ge\log\theta_0$, this proves (2) for the full polynomial domain.

### The two families

For $n=2^j\ge2$ the translate $P_n(X+1)$ reduces to $X^{2n}$ modulo two and has constant term $-2$, giving irreducibility.
In C147 v179 the product $(1-2z^{n-1})(1-2z^{n+1})$ decreases on the positive interval up to the first zero of either factor and crosses $3z^{2n}$ once there.
The reverse triangle inequalities exclude roots of smaller modulus, and equality on the extremal circle forces both powers positive real.
Since $\gcd(n-1,n+1)=1$, inversion gives a unique largest conjugate.
Transitivity would carry a collision of two powered conjugates to a collision involving that conjugate, so all positive powers have degree $2n$.
The exterior equation $\alpha_n^n+\alpha_n^{-n}=2(\alpha_n+\alpha_n^{-1})$ gives $\alpha_n^{n-1}<4$, and inversion controls the interior radii.

I checked the limit in C147 v179 through its uniform estimate in the measure section.
The two circle factors in the measure calculation give $2|2\cos t-\cos(nt)|$ with the prefactor included.
For $1/2\le r<1$ the squared damped modulus is $(1-r)^2+r|1-e^{iw}|^2$.
This bounds the logarithm below by the undamped logarithm minus $(\log 2)/2$, and the upper bound is $\log 2$.
The real analytic factors are nonzero at $t=0$ and have only integrable logarithmic singularities.
Absolute convergence for fixed $r<1$ permits expansion, and periodicity retains only frequencies $k=nl$.
For $\theta(u)=\arccos(\cos(u)/2)$ the derivative is $\sin u/\sqrt{4-\cos^2u}$.
Its two zeros are simple, so the phases $\theta(u)\pm u/n$ have second derivative bounded away from zero on fixed neighborhoods of those points and first derivative bounded away from zero elsewhere for large $n$.
At frequency $K=nl$ the sets with derivative of magnitude at most $K^{-1/2}$ have length $O(K^{-1/2})$.
On the adjacent intervals the reciprocal derivative is monotone and bounded by $K^{1/2}$ in magnitude, giving the same integral bound by parts.
The complement gives $O(K^{-1})$ by bounded second derivative.
The resulting bound on the damped correction is $O(n^{-3/2}\sum_{l\ge1}l^{-3/2})$ uniformly in $r$, sufficient for $\mu_n\to\log 2$.

The annular bound forces at least $\mu_n(n-1)/\log 4$ expanding roots, eventually at least $(n-1)/4$.
There are $n$ inverse pairs, each contributing $4\sinh^2(kt)$ to $E$ at logarithmic radii $\pm t$.
On the stated range of $k$, convexity bounds each contribution by $4\sinh^2(1)/n$.
The number of exponents including zero exceeds $(n-1)/(\sqrt n\log4)\ge\sqrt n/(2\log4)$ even for $n=2$.
This proves the Gaussian lower bound after orbit normalization.
The geometric majorant from $D\ge 2k\mu_n$ tends to $1/(1-4^{-s})$ and covers the normalized contribution of all nonnegative powers and their torsion multiples.

For $d=2^j\ge2$, all $d$ odd powers of $\zeta$ are primitive of order $2d$ and $\varphi(2d)=d$.
Thus $X^d+1$ gives the integral power basis of the specified order.
The geometric sum with ratio $\zeta^{2(l-k)}$ vanishes for distinct basis indices and equals $d$ on the diagonal.
Consequently the squared norm is $d\sum_l m_l^2$ and the sphere of squared radius $d$ consists on this lattice of precisely the $2d$ signed basis vectors, all roots of unity.
Removing the zero vector before multiplying by $q^{-1}/(2d)$ gives (4).
The two tails of the scalar theta sum total at most $2q/(1-q)$.
With $u=2dq/(1-q)$, the bound $e^u-1\le u e^u$ yields $e^u/(1-q)=1+O_s(dq)$ for fixed $s>0$.

### Periodization and the signed multiplier

For $F$ as in (7), the least singular value of $L$ and $\|t+m\|\ge\|m\|/2$ for large $\|m\|$ on a compact set give a summable uniform majorant for the tail.
This justifies continuity and integration term by term on the unit cube.
The integer translations leave the character unchanged, and unfolding with $y=L(t+m)$ gives exactly $V^{-1}\widehat F(L^{-\mathsf T}l)$.
The kernel of index $N-1$ has coefficients $(1-|k|/N)_+$ by counting differences.
Its mass is one, and the geometric sum gives the bound $1/(N\sin^2(\pi\delta))$ off the $\delta$ neighborhood.
Positivity and a union bound give the factor $d$ for the product.
For each fixed lattice and dimension, choosing $\delta$ by continuity and then taking $N$ large proves (7).
The even weights absorb the sign change in integrating the character expansion.
Each finite weighted sum in (7) is bounded in modulus by $A_s$ under the stated transform domination, also when $A_s=+\infty$.
For $W_s\le e^{sd}e^{-s\|y\|^2}$ the lattice sum at the origin includes $W_s(0)=1$, so $1+w_R Z_s\le A_s$.

Writing $a=a_s$, translation by $+je$ in the argument gives the Fourier factor $e^{+2\pi i j\langle\xi,e\rangle}$.
Expanding $1-a(1-\cos t)^3$ gives constant $1-5a/2$ and cosine coefficients $15a/4,-3a/2,a/4$.
Splitting each cosine equally between its two shifts yields the signed weights $15a/8,-3a/4,a/8$.
The multiplier lies in $[1-8a,1]\subset[0,1]$ since $a<1/11$.

For either sign the quadratic identity in (8) follows from $\|e\|^2=b$ and the cross term $\pm4\langle x,e\rangle$.
Using $Q(z)\le\|z\|^2$ on the right leaves the loss $3b$.
At $x=-3e$ the proposed smaller loss $2b$ would require $0\ge 8b/3-2b$ for the plus sign.
Exponentiating with $s>0$ and $3b\le6$ gives $f_{\pm2}\le e^{6s} f_0^{1/3}f_{\pm3}^{2/3}$.
For $r=f_{\pm3}/f_0$, the maximum of $e^{6s}r^{2/3}-r/6$ occurs at $r^{1/3}=4e^{6s}$ and equals $(16/3)e^{18s}$.
The derivative changes from positive to negative there, the value at zero is zero and the expression tends to $-\infty$ at infinity.
The negative weight at each second shift therefore costs at most $4ae^{18s}f_0+(a/8)f_{\pm3}$.
The third shifts cancel these latter costs exactly and the first shifts are nonnegative.
The remaining coefficient of $f_0$ is $1-(5/2+8e^{18s})a=a/2$.

At zero the four shift magnitudes give $1,1,e^{-3bs},e^{-8bs}$.
Hence $H_b(0)-1=(a/4)(5-6e^{-3bs}+e^{-8bs})\ge c_s>0$ because the parenthesis as a function of $bs$ starts at zero and has derivative $18e^{-3bs}-8e^{-8bs}>0$.
Every translate in the finite product expansion has Gaussian decay by $\|y+z\|^2\ge\|y\|^2/2-\|z\|^2$.
Absolute integrability justifies separating the transforms, so the product multiplier gives $|\widehat F|\le|\widehat W_s|$ everywhere.
Nonnegativity on the original lattice allows retention of its origin alone, giving $A_s\ge(1+c_s)^{r_1+r_2}$ without requiring the lattice to split.
Using $r_1+r_2\ge d/2$ and $w_R\le2d^2$ proves (6).
For fixed $s>0$ the exponential in the lower bound dominates the polynomial denominator.
The loss concerns the estimate by absolute values, and cancellation in the actual Fourier sum remains unrestricted.

### Source evidence and scope

I found adequate attribution and applicable local source evidence for the inputs used here.
I accept the statements at the passages recorded below and did not independently audit the original publications.
Den09 v1 supplies Haar probability and the natural logarithm.
After removal of the zero roots, Hay59 (1.2) applies at radius one to an entire polynomial nonzero at the center.
Each interior correction cancels the corresponding logarithm in the center value, boundary zeros are integrable with zero correction, and the leading coefficient remains.
This yields the total measure including constants and agrees with the joint contract.
Mil22 applies in characteristic zero in both degree calculations.
The constant-function qualification in the Smy71 inspection does not affect its strict theorem.
DTU17 identifies the kernel convention, and the proof establishes the required convergence directly.
The C926 comparison concerns a probability law, and its Fourier convention, the totient estimate in C901 and the approximation argument in C933 v77 are checked here at their stated uses.
The earlier findings corroborate the fixed interfaces checked above.
The reciprocal family has positive limiting logarithmic measure and the cyclotomic family has measure zero, leaving the uniform estimate in (2) undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and context](../../claims/Yin_C_G1023_v1.md#origin) | I checked the distinction between counting elements and comparing laws, and the two growth assertions for the cyclotomic family. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1023_v1.md#statement) | I checked the total measure, embedding multiplicities, cost functions, lattice conventions, hypotheses and quantifiers of (1) through (6). |
| [Finding](#finding) | [Order lattice](../../claims/Yin_C_G1023_v1.md#lattice) | I checked full rank, Gaussian summability, the finite group argument and the quadratic bound for its size. |
| [Finding](#finding) | [Powers and degree records](../../claims/Yin_C_G1023_v1.md#powers) | I checked the power bounds and the disjoint torsion orbits, the first strict decrease, the ancillary unit properties and the constant in (2). |
| [Finding](#finding) | [Reciprocal family](../../claims/Yin_C_G1023_v1.md#shallow) | I checked the root count, the inverse pairs, the range of powers and both estimates in (3). |
| [Finding](#finding) | [Cyclotomic family](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the power basis, orthogonality, exact count, zero removal and fixed-scale error in (4). |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G1023_v1.md#period) | I checked the compact convergence, unfolded coefficients, finite product approximation in (7) and the upper estimate in (6). |
| [Finding](#finding) | [Single factor](../../claims/Yin_C_G1023_v1.md#factor) | I checked every shift sign, (8), the two pointwise constants and the strict gain at the origin. |
| [Finding](#finding) | [Full lattice](../../claims/Yin_C_G1023_v1.md#fourier) | I checked the translated Gaussian majorant, transform domination and the lower bounds in (5) and (6). |
| [Finding](#finding) | [Limits of the comparisons](../../claims/Yin_C_G1023_v1.md#limits) | I checked the restriction to one orbit family, the absolute value loss and the remaining uniformity question. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the domain and normalization of the conditional implication with the common question. |
| [Finding](#finding) | [C926 v5 comparison](../../claims/Yin_C_G0926_v5.md#variation) | I checked that the contextual comparison is about displacement of a Gaussian law by an automorphism. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked the dual character and inverse covolume conventions used in periodization. |
| [Finding](#finding) | [C901 v273](../../claims/Yin_C_G0901_v273.md#size) | I checked the elementary prime-power estimate for the totient. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment among all competitors, the threshold reduction and the contradiction at lower degree. |
| [Finding](#finding) | [C231 v1 part D](../../claims/Yin_C_G0231_v1.md#statement) | I checked the degree drop hypothesis for a nontorsion unit and the total logarithmic measure conclusion. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) and (18), including the repeated embeddings and the possible equality of measures. |
| [Finding](#finding) | [C147 v179 family statement](../../claims/Yin_C_G0147_v179.md#concentration) | I checked the polynomial, dyadic range, unit, degrees, root bound and limiting multiplicative measure. |
| [Finding](#finding) | [C147 v179 algebra](../../claims/Yin_C_G0147_v179.md#family) | I checked translated irreducibility, the extremal root, separation of powered conjugates and the bound on radii. |
| [Finding](#finding) | [C147 v179 limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the circle factorization, damping and uniform summability needed for convergence to two. |
| [Finding](#finding) | [C933 v77](../../claims/Yin_C_G0933_v77.md#proof) | I checked the product kernel approximation for continuous functions at fixed dimension. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized logarithmic integral in Section 1 on pages 1–2. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation of the root sum with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification in Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pages 83–84 for primitive roots of orders $w_R$ and $2d$ over the rationals. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the excluded roots, monic irreducibility and strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the relevance of the coefficient lemma qualification to the reciprocity conclusion. |
| [Finding](#finding) | [DTU17 v3](../literature/DTU17/readme.md#edition) | I checked the index and angular normalization in Section 2.1 on page 15 for attribution. |
| [Finding](#finding) | [R1436](Yin_R_G1436_v1.md#finding) | I compared the earlier independent checks of the family, power degrees and uniform integral bound in C147 v179. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the earlier independent checks of the strict records and degree descent in C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the earlier self-review of the embedding product and multiplicity in C231 v1. |
