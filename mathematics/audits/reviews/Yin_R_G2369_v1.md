---
author: Yin
---

# Independent review of the permuted cyclotomic product in C946 v1

## Finding

At 2026-12-27T19:40 UTC I completed my independent review for Sheng Yin of the entire [working candidate](../../claims/Yin_C_G0946_v1.md#statement) with SHA-256 `11FC389605C1615F6B0CD4A1BA6EA0A61F26C003ECB9311B19DF59BC993A1EB9`.
I worked in a separate context and had no role in developing the construction or its proof.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the applicable input decisions, review passages and source evidence.
I used no development dialogue or author defense.

I found no mathematical gap in the proposition, the prefix estimate (4), the four-offset bound (15) or the conditional deductions following (16).
The conclusions hold for all sufficiently large \(k\) with the uniformities stated, without any smallness assumption on the measure of the whole polynomial.
This finding covers the intermediate claim at the specified hash and gives no Task verdict.

### Exponents, signs and prefixes

In C219 v9 the contribution of each prime to the central binomial coefficient is bounded by \(2n\) for \(\binom{2n}{n}\), since each prime power contributes at most one to the valuation sum.
The lower bound \(4^n/(2n+1)\) thus gives the lower prime count, and summing the upper log product bounds on dyadic intervals gives the upper count after separating primes below the square root.
Consequently a fixed sufficiently large \(Q\) works in \((Y,QY]\), and \(Qh^{12}<h^{24}\) eventually.
Uniformly in that full allowed prime range, \(D\le h^5+h^3<N/2\), \(q\sim N\beta/M\) and \(1\le q<N\).
The exponents \(a,b_i\) all lie in \([1,N-1]\) and are units modulo \(N\).
The even number of factors gives monicity and reciprocity, and multiplication by \(q\) commutes with negation on nonzero residues.
At an \(N\)-th root of unity the endpoints both contribute one and each interior power equals the corresponding power after substitution by \(z^q\).
At one the product vanishes.

Complementation gives \(b_I\) and \(N-b_I\) the same sign since \(h+1\) is even.
The error from the floor and offsets is at most \(D/N+\beta h^3/M=O(k/h^2)=o(1/h)\).
The odd multiplier \(A\) permutes the nonzero residues modulo \(2^k\), and reflection preserves their parity.
Thus every center occurs, all contributions there have the prescribed sign and the length is \(2^{h+1}\) even with collisions.
The disjoint copies in \(R\) give the coefficients at \(n-r\) and \(n+r\), and the value at one fixes the center as \(-2-2\sum_r c_r\).
The first copy includes every interior group, giving at least \((h-1)/2\) entries of each sign, and the extra binomial has measure zero.
The converse identity of C941 v2 applies for this \(n=N+1\) without its later assumptions on strict records.

For fixed cardinality the common integer part makes a unit decrement of an admissible index strictly decrease the residue.
Decreasing the indices from left to right to their minima produces \(\sum_\nu(i_\nu-\nu)\) distinct earlier occupied positions, all in the prefix.
Reversing and complementing the index list gives the same bound for the reflected exponents.
For each orientation the center fixes the cardinality, so padding the partition with initial zeros recovers the nondecreasing list of index differences and hence the indices.
Counting compositions gives at most \(1+\sum_{d=1}^{s-1}2^{d-1}=2^{s-1}\) lists per orientation, hence \(\ell(V)\le2+2s\,2^{s-1}\).
For \(L\le N\) the complete groups and the constant term give \(s\ge\max(1,\lfloor(h+1)L/N\rfloor)\), and \(L>N\) includes all groups.
Thus \(h/(1+N/L)\ll s\), and \(\|L_{P_q}\|_1\le2\log\ell(P_q)\) follows from nonnegative total measure.
This proves (4) directly.

### Character coefficients and positivity

On the quotient by sign the character sums are half the full even sums, and the substitution \(w\mapsto vw\) in (5) gives the factor \(\sum_v c_v\overline{\chi(v)}\).
The principal full sum is \(\log N\).
For a nonreal even character the additive transform is \(\overline{\chi(m)}\tau(\chi)\) also at multiples of \(N\), where both sides vanish.
Summing its squared modulus gives \((N-1)|\tau(\chi)|^2=N(N-1)\).
Evenness combines the two exponential terms of the cosine expansion with the same coefficient.
Bounded period sums give uniform tails \(O_N(1/m_0)\) for the radial series and \(O_N(\log(m_0)/m_0)\) for the derivative on \(1\le s\le2\) for \(m_0\ge3\).
Thus the radial limit is \(-\tau(\chi)L(1,\bar\chi)\), and a zero at one would give two distinct conjugate factors of order \(O_N(s-1)\).
The principal factor costs at most \(1+1/(s-1)\) and the other factors stay bounded.
This would send the product to zero, although its absolutely convergent Euler logarithm for real \(s>1\) has inner sums zero or \(N-1\).
All limits here are for a fixed prime.

For a real nonprincipal even character, opposite residues give positive paired factors, so a vanishing log sum forces the product to equal one.
The character sum zero permits division of every base by \(1-\zeta\).
After cross multiplication, reduction by \(1-\zeta\) gives \(\mathbb Z[\zeta]/(1-\zeta)\simeq\mathbb Z[t]/(\Phi_N(t),1-t)\simeq\mathbb Z/(N)\) because \(\Phi_N(1)=N\).
The map \(\zeta\mapsto1\) sends each geometric sum to a unit \(v\).
The kernel product squares to one by inversion, and the product of all units is \(-1\) since only \(1,-1\) are self-inverse.
Their resulting ratio \(-1\) contradicts the identity in odd characteristic.
This checks every coefficient needed for Fourier inversion.

If the measure vanished, Kronecker's theorem with multiplicities would give the indicated cyclotomic product.
Reciprocity gives \(2P'_q(1)=NP_q(1)=0\), so two degrees are already needed at one.
An order divisible by \(N\) costs at least \(N-1\) more.
All evaluations in the divisor inversion are therefore nonzero.
By (5) each distinct \(0<qb_i<N/2\) must occur up to sign modulo \(N\) among the divisors, even if \(qa\) increases one multiplicity.

In \(\log(d/\varphi(d))\) the inverse prime squares have bounded sum, and primes above \(\log(2d)\) cost \(O(1)\) since there are at most \(\log d/\log 2\) distinct prime factors.
The two reduced classes modulo six bound the remaining reciprocal sum apart from \(2,3\) by \(\tfrac13\log\log(2d)+O(1)\).
The prime power factors \(p^{2-j}/(p-1)^2\) in \(d/\varphi(d)^2\) give \(d\le2N^2\), so \(\log(2d)=O(k)\) and \(\sum d\ll Nk^{1/3}\).
Counting complementary divisors bounds the number of divisors at least \(N/2\) by \(2\sum d/N\).
Each can serve only one of the distinct classes.
For the remaining indices the exact divisor must be \(qb_i\).
Serving two would cost at least \(qM^2/h^2\gg khN\) since the common divisor of the two \(b_i\) divides their nonzero difference.
Serving them separately costs at least \((h-O(k^{1/3}))qM\gg kN\).
Both costs violate (7), proving positivity.

### Interpolation and the two circle variables

Each binomial contributes \(\log N\) to the sum over nonzero grid points and every sampled factor has modulus at least \(4/N\).
Thus the shared replacement at zero is a minimum, both lists have mean zero, and the permutation holds there too.
For ordinary cells the distance to the root is bounded below by a constant times the angular distance \(\delta\) in turns by minimizing over the radius.
Within \(2/N\) of the root direction, integration of \(\log(1+C/(N\delta))\) costs \(O(1/N)\).
Farther away the whole cell stays at distance at least \(\delta/2\) in angle, so the integrated second derivative error is \(O(N^{-2}\int_{2/N}^{1/2}\delta^{-2}\,d\delta)=O(1/N)\).
On either exceptional cell the interpolant is at most the finite endpoint log of the whole polynomial.
Subtracting the interior log before taking positive parts permits the same chord estimate for each root, with a bounded integrand on the far part of that cell.
This proves \(\int(Iv_F-L_F)_+\ll1\) for \(N\) roots with multiplicity.
The integral of \(L_F-Iv_F\) is \(m(F)\), giving (8) with the stated sign.

For opposite endpoint signs the absolute linear integral on a unit interval is at least one quarter of the sum of magnitudes, giving the factor two on return from the interpolant to the discrete mean.
Translation by whole cells commutes with interpolation and \(d_1v_{P_q}(j)=d_qv_X(qj)\).
In C933 v183 the positive part of the second difference for a circle root integrates to \(O(|y|)\) by the sine ratio bound and the integral of \(\log(a/x)\) on \((0,a)\).
Zero mean doubles this bound for the absolute integral.
Rotation, Poisson averaging for interior radii and reflection of exterior roots preserve the bound since constants disappear.
Converting turns to radians costs only \(2\pi\), so the step \(1/N\) costs \(O(1)\) over all roots.
Applying (8) twice with difference operator norm at most four and \(m(X)=0\) proves (9).

The \(a\)-term costs at most \(4\|f\|_1\) by Haar invariance.
In (10) the far region costs \(O(\epsilon\log(2/\epsilon))\) by integrating the reciprocal distance.
On the near region the affine change has derivative between \(1/2\) and \(3/2\) and its image meets only boundedly many integer neighborhoods of radius \(3\epsilon\).
The absolute logarithms therefore cost the same order uniformly in the translate.
The bound \(b_i/N+\beta h^2/M=O(k/h^3)\) then costs \(O(k^2/h^2)\) in total.
For \(x=(r+v)/M\) the common term is \(v\) modulo one.
With \(r,w\) fixed the change from \(v+t_i(r+w)/M\) to \(v+t_i(r+v)/M\) has displacement and displacement derivative at most \(h^{-2}\) in absolute value.
The three logarithms with absolute weights summing to four cost \(O(\log h/h)\) over all offsets.
The new variables \(v,(r+w)/M\) have joint Haar law by independence and the uniform mixture of the \(M\) cells.
The difference of the absolute integrals is bounded by these errors, proving the upper estimate for \(\mathcal E_\beta(T)\).

### Moments, progressions and random pairs

Translation gives zero mean for \(K_\beta\).
For \(p=1,2,4\) the scaled logarithms at \(0,\pm1\) have finite \(p\)-th absolute integrals on \([-2,2]\), and integrating \((\beta/|v|)^{2p}\) on the tail costs \(O_p(\beta)\).
On \([\beta/8,\beta/4]\) the squared sine ratio is at least \(64/\pi^2\), giving the matching lower bounds.
The radial logarithm for \(1/2\le r<1\) is bounded above by \(\log 2\) and below by \(f-\tfrac12\log 2\).
Dominated convergence and the second difference multiplier give exactly \((1-\cos(2\pi n\beta))/|n|\).
Distinct offsets give a map with nonzero integer determinant onto the two-torus, so the two forms are independent and (12) follows.

Translating and rescaling a progression by integers with nonzero step likewise preserves Haar probability.
On the stated interval about a reduced fraction every phase in the exponential sum differs from an integer by at most \(1/12\) in turns.
The sum of two radii is \((n+m)/(12Hnm)<1/(nm)\), so the coefficient lower bounds integrate over disjoint arcs including the arc at zero.
This gives (13) with \(\varphi(n)\) arcs of length \(1/(6nH)\).
For \(J\beta\ge8\) and \(\beta<1/8\), the count \((J\beta-2)(1/(2\beta)-1)\ge9J/32\) is uniform even at dyadic rational steps.
On this subset \(1-\cos(2\pi n\beta)\ge1\).
Expanding \(n/\varphi(n)\) over squarefree divisors gives the stated \(O(J)\) sum since \(\sum_p1/(p(p-1))<\infty\).
Cauchy–Schwarz gives a lower bound of order \(J\) for the subset sum of \(\varphi(n)/n\).
There are \(\log_2(H\beta)+O(1)\) complete dyadic blocks in range.
With \(h\le H\le Ch\), (2) therefore gives \(m(P_q)\gg_C\log k\) once the additive constant is absorbed.

For the prescribed pairs, pairwise independence suffices for \(\int W=2h\|K_\beta\|_2^2\) and for the off-diagonal terms after bounding \(W^2\) by \(4(\sum_{i,j}Y_{i,j}^2)^2\).
The diagonal costs \(O(h\beta)\) and the other terms cost \(O(h^2\beta^2)\).
Applying \(\|U\|_2^3\le\|U\|_1\|U\|_4^2\) to \(U=\sqrt W\) gives the claimed lower bound since \(h\beta\asymp k\).
For fixed circle variables, pairing opposite choices of all signs removes the deterministic part in the lower bound and retains half the expected absolute signed sum.
The independent signs leave exactly \(3W^2-2\sum_i Z_i^4\) in the fourth moment.
The same norm inequality gives the lower bound \(\sqrt{W/3}\) for the expected absolute signed sum, including the zero case.
Thus the expected integral is \(\gg\sqrt{h\beta}\).
Coupling the unrevealed choices identically bounds each conditional increment by \(2\|K_\beta\|_1=O(\beta)\).
Orthogonality of those increments gives variance \(O(h\beta^2)\), so the probability of falling below half the mean is \(O(\beta)\).
The uniform comparison (2) gives (3) for the entire polynomial.

### Four distinct offsets and the remaining question

The modulated squared geometric sum has absolute integral one and triangular Fourier weights supported on \(J<n<3J\).
Since \(J\beta\to1/8\), the middle half of the band keeps \(n\beta\) uniformly away from integers and \(d_n\gg1/J\) there.
All \(d_n\ll1/J\) and the frequencies are distinct.
Orthogonality gives \(\|V\|_2^2\asymp h/J\), and the ordered quadruples in (14) bound the fourth moment by \(O(J^{-4}\mathcal N)\).
The same norm inequality and convolution contraction yield \(\mathcal E_\beta(T)^2\mathcal N\gg h^3J\).

Rearranging (14) equates two ordered differences, giving the same energy as for ordered sums.
A nonzero same-offset pair vector fixes its slope and has \(O(J)\) representations with that slope.
There are \(O(hJ)\) such vectors, and zero contributes only for differences with \(h|I|\) representations.
Thus \(\sum b_\pm^2\ll hJ^3+h^2J^2\ll h^2J^2\) since \(J=o(h)\).
The two same-side and four opposite-side coincidences each cost \(O(hJ\sqrt{\mathcal N})\) by Cauchy–Schwarz.
Absorbing \(\mathcal N/2\) proves (15).

Failure of (16) gives bounded integrals along a subsequence by finiteness of the choices at each \(k\).
Then \(h^2J^2=o(h^3J)\) forces \(\mathcal N_*(T,J)\gg h^3J\), and (13) excludes every fixed progression length ratio.
Deleting \(O(h/k)\) offsets costs \(O((h/k)\beta)=O(1)\) in absolute mean and leaves cardinality asymptotic to \(h\), so both conclusions persist at the original \(\beta,J\).
For fixed \(R\) the second moment below magnitude \(R\) is at most \(R\mathcal E_\beta(T)=O_R(1)\) against the full order \(k\).
These necessary conditions leave (16) unresolved.
The estimate in (2) supplies no upper bound for the whole measure, and the proof exhibits no sequence of positive measures tending to zero.

### Source scope and follow-up

I checked the cited C decisions and their review evidence only at the interfaces below.
The single-direction and matrix results give context, and the prefix comparison and earlier finite transform supply no premise about these offsets.
I checked the prime interval, reciprocal expansion, interpolation and linear-factor estimates directly at the indicated versions.

I accept the classical statements used here at the scope of the cited units.
Den09 v1 (Section 1, pages 1–2) supplies the total measure convention and Jensen formula with integrable circle zeros.
The questioned height normalization has no role here.
Con26c (Theorem A.6, page 8) covers the multiplicative group of the prime field.
Bel17 (pages 3 and 6–8) supplies cyclotomic factorization, the minimal polynomial and the prime value at one.
The source unit accepts irreducibility as a standard input, and the quotient argument needs only \(\mathbb Z[\zeta]\).
Smy08 v2 (printed page 322) supplies the measure-one characterization with the product and multiplicity precision recorded in the unit.
The separate resultant issue does not enter the proof.
Sut21b (Lecture 19, Theorem 19.16, page 12) covers nonprincipal characters and serves as attribution here.
The local proof establishes the required nonvanishing at prime modulus.

I checked the recorded source passages and their applicability through those units without reopening the original documents or independently auditing their foundational proofs.
I found no outstanding mathematical or citation requirement for this proposition within that scope.
Any use for the unrestricted question still requires a further argument and independent review of the complete chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C946 v1 context](../../claims/Yin_C_G0946_v1.md#origin) | I checked the scope of the two introductory mathematical comparisons. |
| [Finding](#finding) | [C946 v1 statement](../../claims/Yin_C_G0946_v1.md#statement) | I checked the quantifiers, allowed primes and offsets, total measure, positivity, estimates (2) and (3), and the reference to (15). |
| [Finding](#finding) | [C946 v1 coefficients](../../claims/Yin_C_G0946_v1.md#groups) | I checked the grid values, reciprocity, signed groups, all multiplicities, centering and the prefix estimate (4). |
| [Finding](#finding) | [C946 v1 characters](../../claims/Yin_C_G0946_v1.md#characters) | I checked (5) for every even character, including the radial limits, Euler product and real character reduction. |
| [Finding](#finding) | [C946 v1 degree](../../claims/Yin_C_G0946_v1.md#degree) | I checked the cyclotomic contradiction, inversion in (6), the estimates (7) and the cost of distinct orders. |
| [Finding](#finding) | [C946 v1 interpolation](../../claims/Yin_C_G0946_v1.md#grid) | I checked the artificial value, both adjacent cells, all root errors, the list comparison and (8)–(9). |
| [Finding](#finding) | [C946 v1 substitution](../../claims/Yin_C_G0946_v1.md#torus) | I checked (10), both accumulated errors and the joint law of the two new circle variables. |
| [Finding](#finding) | [C946 v1 moments](../../claims/Yin_C_G0946_v1.md#moments) | I checked the sine bounds, radial convergence, Fourier normalization, pairwise independence and (11)–(12). |
| [Finding](#finding) | [C946 v1 progressions](../../claims/Yin_C_G0946_v1.md#progressions) | I checked disjoint arcs, (13), the uniform dyadic counts and the lower bound for each fixed progression length ratio. |
| [Finding](#finding) | [C946 v1 random choices](../../claims/Yin_C_G0946_v1.md#pairs) | I checked the two probability spaces, moment inequalities, conditional increments and the exceptional probability in (3). |
| [Finding](#finding) | [C946 v1 quadruples](../../claims/Yin_C_G0946_v1.md#offsets) | I checked the frequency weights, ordered solutions in (14), all six coincidences and the absorption giving (15). |
| [Finding](#finding) | [C946 v1 limits](../../claims/Yin_C_G0946_v1.md#limits) | I checked the consequences of failure of (16), deletion, concentration and the direction of the measure comparison. |
| [Finding](#finding) | [C219 v9 prime interval](../../claims/Yin_C_G0219_v9.md#selection) | I checked the binomial estimates for a fixed interval ratio and the substitution of the twelfth power of the offset count. |
| [Finding](#finding) | [C941 v2 hypotheses](../../claims/Yin_C_G0941_v2.md#statement) | I checked the odd parameter and nonnegative coefficient restriction in the comparison. |
| [Finding](#finding) | [C941 v2 one direction](../../claims/Yin_C_G0941_v2.md#direction) | I matched the introductory gap statement to its restricted family only. |
| [Finding](#finding) | [C941 v2 reciprocal identity](../../claims/Yin_C_G0941_v2.md#mixed) | I checked the converse expansion for arbitrary even degree and the separate strict record assumptions. |
| [Finding](#finding) | [C942 v1 equality case](../../claims/Yin_C_G0942_v1.md#statement) | I matched the matrix comparison to (3) for monic reciprocal targets of positive even degree after the stated power substitution. |
| [Finding](#finding) | [C917 v240 prefix comparison](../../claims/Yin_C_G0917_v240.md#statement) | I matched the left side of (1) with denominator polynomial one, root exponent one and prefix length as in (4). |
| [Finding](#finding) | [C901 v23 transform](../../claims/Yin_C_G0901_v23.md#finite) | I checked the character analogy and distinguished its additive Fourier coefficient from the direct logarithmic coefficient in (5). |
| [Finding](#finding) | [C147 v202 grid hypotheses](../../claims/Yin_C_G0147_v202.md#grid) | I checked the finite sample requirement of the original comparison. |
| [Finding](#finding) | [C147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | I checked the one-sided linear-factor estimate on ordinary cells and the scope of the adaptation at zero. |
| [Finding](#finding) | [C933 v183 second differences](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked the proof of (14) through the uniform linear-factor bound, including circle roots and conversion to turns. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm, the leading term and Jensen normalization at circle zeros. |
| [Finding](#finding) | [Con26c U001](../literature/Con26c/Yin_U001.md#con26c-u001) | I checked cyclicity at an odd prime for the character basis on the quotient by sign. |
| [Finding](#finding) | [Sut21b U001](../literature/Sut21b/Yin_U001.md#sut21b-u001) | I checked Theorem 19.16 as attribution for nonvanishing at one for nonprincipal Dirichlet characters. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the divisor factorization, degrees, minimal polynomial and prime value at one used in reduction and inversion. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked Kronecker’s characterization for an integral polynomial of multiplicative measure one, allowing repeated factors. |
