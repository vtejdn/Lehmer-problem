---
author: Yin
---

# Independent review of the restricted counts and logarithmic house bound in C0917 v125

<a id="finding"></a>
## Finding on the fixed proof

**I recommend rejection of this proof as written.**
The assertion at line 303 and the first moment over all rows at lines 309–313 are false.
The failure affects the passage from (14) to both counts of large rounded values in (4), hence the proposed proofs of (5), (6), (17) and (18).
It does not refute those conclusions.
The preceding argument actually locates the mass on a smaller set where the divisor estimate works.
The estimate for the size of \(\mathcal R_N(c,C)\) alone survives independently.

At 2026-12-13T10:25 UTC I completed my review of all 494 lines of [Yin_C_G0917_v125](../../claims/Yin_C_G0917_v125.md#statement) for Sheng Yin, the human record author.
The working candidate had SHA-256 `A0CD0F5925A887B60E2D556DB558903FA7C7194740493B52C70E10711E00E8D3`.
I was a separate Codex reviewer with no role in development or repair and no discussion with the proposer.
I received the fixed candidate and checking instructions without development summaries or defenses.
I reconstructed the required premises and formed my findings before reading the earlier project reviews.
I then compared [R1704](Yin_R_G1704_v1.md#finding), [R1720](Yin_R_G1720_v1.md#finding), [R1721](Yin_R_G1721_v1.md#finding) and the polygon part of [R1372](Yin_R_G1372_v1.md#finding) at their recorded scopes.
None covers the transfer in v125.
This is a mathematical proof review without a Claim selection or a Task decision.

### Failure of the unrestricted divisor estimate

In [the choice of starts](../../claims/Yin_C_G0917_v125.md#weights), a prime \(p>Y\) dividing \(q\) cannot divide an output \(l=n+quv\) from a retained start.
The weight \(w_0\) itself puts no restriction on such a prime.
In particular, \(Y<p\le D,\ p\mid q,\ p\nmid a\) allows \(p\mid l\) and \(p\nmid M\) in the sum at [lines 309–313](../../claims/Yin_C_G0917_v125.md#tails).
A term with this divisor can have exponential size in \(T/p\).

Let \(p\) tend to infinity through primes and take
\[
 a=1,\quad h=0,\quad g=e^{-p},\quad L=p,\quad
 T=p^{3/2}/\log p,\quad N=T/g .
\]
Use \(K'=\lfloor 1/(2g)\rfloor\) copies of each of the two bases
\(\exp(g\pm 2\pi\mathrm i/p)\).
Here \(M_0=1,\ m=2,\ B_0=0\) and any fixed \(0<\delta<1\) work.
The list is conjugation invariant, \(\mu_I=2K'g\le1,\ \mu_0=0\), and \(\mathcal H_1(D)=1/D\).
Both upper ranges of (4) hold eventually for every fixed \(c_*>0\), and \(T/L\to\infty\).
We have \(Y<p<D\) and \(\log M=O(Y)=o(L)\).
In the construction of v124 the center \(2\pi/p\) forces \(p\mid q_0\), since a nonzero residue has circular distance at least \(2\pi/p>2\pi e^{-4\sigma L}\).
In particular \(q_0=p\) works, \(p\mid q=Mq_0\) and \(p\nmid M\).

For every prime \(t\in[N/p^2,2N/p^2]\) put \(l=p^2t\).
Then \(t>X_1\) eventually and \(w_0(l)=1\) for **both** \(z=1\) and \(z=b\).
Only the divisor one is retained.
For the omitted squarefree divisors \(p,t,pt\) all phases equal one because \(l/d\) is a multiple of \(p\).
Writing \(F(x)=e^x-e^{-x}\), we get
\[
 R_I(l)-R_I^*(l)=\frac{2K'}l
       \big(-F(lg/p)-F(lg/t)+F(lg/(pt))\big).
\]
Since \(F\) increases, the magnitude is at least \(2K'F(T/p)/l\gg e^{T/p}/T\).
The prime estimate used in v123 gives \(\gg N/(p^2\log N)\) such primes by subtraction at the two endpoints.
Consequently the left side of the disputed display divided by \(N\) is
\[
 \gg \frac{\exp(\sqrt p/\log p)}{T p^2\log N}\longrightarrow\infty ,
\]
whereas \(W\le1\).
This counterexample is within the abstract list hypotheses of the claimed estimate.
It requires no polynomial realization.

**Scope needed for closure.**
The multiplicity argument before (14) gives the same lower bound with \(l\) restricted to outputs of the retained starts, hence also with \(p\nmid l\) for every \(p>Y\) dividing \(q\).
On this latter set and with \(w_0(l)>0\), every prime of a squarefree divisor \(d\le D\) of \(al\) is in \(M\), by lines 206–209.
Dropping the row restriction is legitimate after isolating \(d>D\) and taking nonnegative majorants.
Dropping it in the absolute difference itself is the failed step.
The small number of excluded rows alone cannot bound that difference.
A new fixed proof must keep a valid restriction or justify another transfer, with independent review of the changed argument and affected conclusions.
The following checks identify the unaffected estimates and the consequences conditional on that transfer.

### The common Taylor step

The cutoff \(h<g\) retains a maximizing occurrence and preserves conjugation, positive signs and the mass bound.
All angles of this sublist, including those of very small relative depth, must obey the powered arc condition.
One has \(G\le g^\delta,\ \log a\le(1-\delta)L/\delta,\ B=L+\log(2T)\sim L\) and \(\log(aX)=O_\delta(L)=o(T)\).
The proof must allow \(a>N\).
For example, one positive exterior base with \(g=2^{-4j},\ a=2^{3j},\ \delta=1/4,\ h=0\) gives \(N=2^j T\) and \(a/N\to\infty\) for \(T=L^{3/2}/\log L\).
Only one prime divides this power and \(a\mu=2^{-j}\).
The cost \(\log M\ll Y+\omega(a)\log D\) is \(o(L)\) for bounded \(\omega(a)\).
The proof uses the stated \(\sigma L/2\) cap in general.
Also \(\mathcal H_a(D)\le A/D,\ J(a)\le A\), and the example in line 47 gives \(\mu_0e^{2aNh}J(a)\le\sqrt\mu J(a)\).

I checked v124 through its final pair count.
Its box argument gives \(q=Mq_0\le e^{L/4}\) since \((4m+1/2)\sigma<1/4\).
The residuals \(q\Phi_i-2\pi M l_i\) have size at most \(e^{-3\sigma L}\), are opposite on conjugate pairs and vanish on real bases.
For \(d\mid M\), both \(d\mid an\) and the phase lift are respected at integer shifts.
The original phase uses \(an/d\) before reduction.
The integral in v124 (4) has prefactor \(1/a\) and supplies \(1/(n+qs)\) on integration.
This gives a real Taylor section, \(qH^2=o(N)\) and the absolute remainder \(O(e^{-3T})\), since the circle bound is \(O((1+\log D)e^{T+o(1)})\) and \((\sigma-2h_0)Lk\ge8T\).

The differences from the least index in a common one of \(24^m\) boxes leave \(\gg N\) aligned starts after the lower cutoff and selection of one fixed ratio interval.
In v124 (5), \(2/3\le B_*\le1/\sigma\) gives \(\gg k\) orders, each \(\gg k\).
The maximum of \((n/N)t_i-(\alpha_i-h_0)jL/T\) lies within \(\zeta x_0\) of zero by the maximizing ratio.
For \(t_i<\sigma/4\) its individual terms are below \(-\sigma x_0/2\).
Their aggregate normalized error is \(O(na\mu_I e^{-\sigma x_0T/3})=o(1)\), even for arbitrarily many occurrences.
On the other labels the log cost of replacing the largest mass by their sum is at most \(\log(4M_0/(\sigma g))=o(T)\).
Integration by parts at \(d=1\) costs relatively \(e^{-2nU_i}+j/(nU_i)=o(1)\) or less, and the other retained divisors cost at most \(\sum_{d\ge2}d^{-j}=o(1)\).

For the normalized masses the derivative of the mean depth is \(T\operatorname{Var}(t)\), giving integrated variance at most \(1/T\) and total variation at most \(\sqrt T\).
The cell comparison of products costs \(e^{2G}\).
Summing on the whole interval before using alignment costs \(O_{m,B_0}((1+\sqrt T)/L^{7/8})=o(1)\) between components.
Within a component both representatives of the residual difference are \(o(1)\) and congruent modulo \(2\pi\).
The squared orientation error averages to \(O_{m,B_0}(T/L^2+L^{-1/4})=o(1)\).
The aligned component squares contribute at least \(1/(2m)\) before this error, by positivity and total mass one.
Boundedness of the normalized sum and counting pairs now give \(\gg N\) starts with \(\gg k\) qualifying orders each.
Indeed \(\zeta=h_0/100,\ Lj\ge2x_0T/3\) and \(\log(an)+\log(j!)=o(T)\) put the coefficients inside both endpoints of the window.
This supplies a fixed \(\rho_1>0\) and a common step only for the retained sum.

### Residue boxes and the two moments

For \(\xi=\rho_1/24\), v115 permits \(s=k(1+\lceil2k\log(1/\xi)\rceil)\le C_s k^2\) with \(C_s=1+2\log(1/\xi)\).
In its induction the central binomial estimate supplies \(2k^3\) primes in the large range, while at most \(k^2(k-1)\) can divide the product of nonzero differences.
The squared cover size and the tuples with fewer than \(k\) distinct entries fit the stated per-step loss.
After translation the free variables supply moduli \(p^j\).
There are at most \(p^{k(k-1)/2}\) extensions of the prescribed sums to modulus \(p^k\), at most \(k!\) orders modulo \(p\), and a unique lift for each by the invertible power-sum Jacobian since \(p>k\).
The remaining interval has length at most \(\lceil X'/p\rceil\) for induction length \(X'\).
The net prime exponent is \(2s+k(k-1)/2-k^2-(2s-K+\Delta_s)=-\Delta_s\).
Thus the defect falls by the factor \(1-1/(2k)\).
Taking a maximum with the small-range threshold \((2k)^{20kK}\) charges it once and leaves logarithmic loss \(O_{\rho_1}(k^3\log(2k))\).

Each restricted difference count is bounded by the unrestricted Fourier coefficient in absolute value, hence by \(J_s(H)\).
Its total is the corresponding class size to power \(2s\).
Convexity first in \(v\), then with weights \(R_{\mathcal U}/U_0^{2s}\), gives exactly \((U_0V_0)^{-2s}\) after expansion and cancels the constant phase.
For every \(w\) the inner sum is a nonnegative absolute moment, including when \(R_{\mathcal U}(w)=0\).
Thus the first replacement fills a box of step one.
The second replacement comes after summing over that box and taking moduli.
This proves (7) for arbitrary classes, including zero residues, with cost at most \((2r_0)^{4s}\).

For \(v=sH^j,\ \alpha=|a_j(n)|\) in the window, grouping by nearest integer costs
\(O(\alpha+\log(2v)/v+\log(2v)/(\alpha v^2))\) relative to the trivial square.
Spacing on either side handles exact hits and ties, and \(1/(\alpha v^2)\le H^{-j/2}/s^2\).
The ratio is at most \(H^{-j/3}\) uniformly.
The two mean values cancel the box power \(H^{2K}\) after normalization.
The remaining exponent is \((2\xi-\rho_1/3)k^2=-\rho_1k^2/4\).
Both \(4s\log(2r_0)\) and \(O_{\rho_1}(k^3\log(2k))\) are \(o(k^2\log H)\), leaving the stated eighth.
Taking the \(4s^2\)-th root allows
\[
 c_2=\rho_1 h_0\sigma^2/(64\cdot121 C_s^2)
\]
using \(\log H\ge h_0L/2\) and \(k\le11T/(\sigma L)\).
It suffices to take \(c_*\le\sigma\sqrt{h_0/2}/11\) and \(c_*^2\le c_2/12\), decreasing it further for the fixed tolerance at \(z=1\).
This handles the ceiling in \(k\) and gives \(\mathcal E\le L^{-12}\) in the second range.

### Weights, truncation and the two transfers

For \(j\le\max(2N,q)\), there are at most \(\log j/\log Y\) prime divisors above \(Y\), giving (10) with \(O(1/\sqrt{\log L})\).
The resulting \(o(N)\) loss of starts is admissible before averaging.
Since \(\log D\asymp\log Y\asymp\log L\), the reciprocal mass of \(\mathcal P_0\) is bounded.
The mass of \(\mathcal P\) is \(V+O(\log(2V))\), giving (9).
For \(p\nmid q\), a nonzero product has \(p-1\) pairs and zero has \(2p-1\).
Thus \(r_p=1/p-1/p^2+\mathbf1_{p\mid n}/p\).
The extra sum is \(o(1)\) by (10), and the quadratic log errors are \(O(\sum_{p>Y}p^{-2})\).
This gives both sides needed in (11), uniformly in the chosen starts.

Reduction modulo the distinct primes is injective on classes modulo their product, hence bijective by cardinality, separately in both variables.
Each marginal has total absolute error \(O(r_0/H)\), and conditioning on both classes gives the actual probabilities in (12), also for \(r_0=1\).
Thus (8) costs no additional factor counting pairs.
Through order \(K_0+1\), \(\log R_0=O(L/\log^2 L)=o(\log H)\) uniformly, and summing over distinct integer products gives \(O(R_0^2/H)=o(L^{-20})\).
For \(j>K_0\) successes the absolute alternating error \(\binom{j-1}{K_0}\le\binom j{K_0+1}\) bounds even the complex weighted error after taking modulus.
The expectation bound uses the untwisted line of (12).
The factorial estimate saves at least \(L^{-40\log(20/e)}\), with \(40\log(20/e)>79\).
The absolute expansion costs \(O(W^{-1})\), so for \(z=b\) the relative error in the twisted estimate is \(O(L^{-12}W^{-2}+L^{-20}W^{-1})=o(1)\).
For \(z=1\) the bounds on the two products in (11) are fixed, so \(e^{-c_2/c_*^2}\) can meet the quarter tolerance independently of \(T\).

If \(f\) is the fraction of weight at distance at least \(1/6\), the normalized real part is at least \(1/2-3f/2\), whence \(f\ge1/6\).
The Taylor error is eventually below \(1/42\).
Each pair gives at most one start for a fixed output, canceling the factor \(H^{-2}\).
This proves (14), including the output restriction described above.

In v123 (7) the Euler product for the harmonic bound has a uniform higher-power error because \(\sum_p\sum_{r\ge2}e^{r/4}/p^r\) converges.
For the logarithmic sum the higher powers cost \(O((1+\log x)^2x^{1/2+1/(4\log 2)})=O(x)\).
Extracting exact prime powers, using positivity and splitting at \(\sqrt x\) gives the ordinary mean.
For \(t\ge\sqrt X>X_1\) the prime exponential divided by \(\log(2t)\) is \(O(W)\).
Since \(w(jl)\le w(l)\), this proves (15), using the trivial count above \(\sqrt X\).

On the valid row set each omitted \(d>D\) costs at most \(2\mu_Ie^{2T/d}/d\le2e\mu_I/d\).
In \(d=\ell v\) take \(\ell=\gcd(d,r)\), so \(v\mid l,\ (v,a)=1\) even if \(a,l\) share arbitrarily high prime powers.
For \(v\le\sqrt X\) use \(\ell^{-1}\sum_{v>D/\ell}v^{-2}\ll1/\max(D,\ell)\), including \(\ell>D\).
The rest costs \(O(\mu_I\sqrt X J(a))\), negligible since \(J(a)\le1+\log a\) and \(W^{-1}=L^{1-z+o(1)}\).
This verifies the proposed loss under (2) on that set.
The omitted-depth bound holds on all rows, since (15) gives \(\sum_{l\le X}w(l)\sum_{v\mid l}1/v\ll XW+\sqrt X\).
Its multiplier \(2\mu_0e^{2aNh}J(a)\) tends to zero under (3).
For a unit the sum of absolute log moduli is \(2\mu\), so the angular comparison at frequency \(j\) costs at most \(2j\mu\).
After inversion the same weighted estimate applies with multiplier \(2\mu J(a)\) when transferring the full-list count.
These are errors before rounding.
The distance to the integers is one-Lipschitz even at ties, so a combined cutoff \(1/14\) leaves \(\epsilon=1/14\) and costs \(o(NW)\) on the required rows.
The unrestricted count then uses \(w=1\).

### Tilts and population

The primes through \(D\) and beyond \(X_1\) up to \(X\) cost \(O(\log(2V))\) in reciprocal sum, uniformly also at shorter cutoffs.
In (16) the first tilt counts prime factors with multiplicity and the second counts distinct primes in \(\mathcal P\).
Both meet the \(e^{s/4}\) prime-power cap.
The centered exponents are \((e^u-1-u)S(t)\) and \((e^{-u}-1+u)S_1\), each \(O(u^2V)\).
With the indicated \(\gamma\), \(C\gamma/2-C_1\gamma^2>0\).
The loss over \(O(1+V)\) grid points still tends to zero relative to \(NW\).
Monotonicity toward the next grid point costs at most \(b\) in the deterministic comparison term.
Together with \(O(\log(2V))\) this fits in the remaining half allowance for every fixed \(C>0\).

The surviving weight per row is at most \(b^{bV-CV^{3/4}}\).
Division therefore gives exponent \(b-1-b\log b=-\eta\) from a mass \(\gg NW\).
At line 385 the indicator is that of membership in \(\mathcal R_N(c,C)\) on \(l\le X\).
The total constraint and v123 (7) with \(b^{\Omega(l)}\) do give the reverse population bound independently.
The single-base example meets the hypotheses and \(e^LL^{3/2}/\log L\) increases continuously to infinity eventually.
For the population lower bound alone, (14) already supplies \(\gg NW\) under \(w_0\le w\) in the required interval.
The exceptional weight in (16) is \(o(NW)\) even under \(w\).
Thus the division above applies directly to the rows of (14) for the single-base example, without passing from \(R_I^*\) to \(R_I\).
This supplies the population for the conditional comparison in v123 at the selected \(c\).
That example in v123 uses one common scalar for one weighting, with energy exponents \(y^2-2b\log(1+y)=b-1-b\log b=-\eta\).
The squarefree signs agree, the two local terms sum to at least \(1+y\), and the extra indicator covers \(\omega(n)<bV\).
Thus \(4|g_n|\ge2\) covers full periods of at least half the length, giving probability at least \(3/10\) for distance at least \(1/5\).
There is no polynomial realization or population premise supplied by that scaling argument.

### The upper count, the energy and the degree

The two functions defining \(\eta\) have derivatives \(\log b\) and \(2\log(1+y)\), so their endpoint values give one crossing.
For a numerical check, \(1-y+b\log(y/(1+y))\) has signs \(+,-\) at \(0.35530405613,0.35530405614\).
I used rational arithmetic for \(\log t\) with \(r'=(t-1)/(t+1)\), taking the first 50 terms \(2(r')^{2j+1}/(2j+1)\) from \(j=0\) and bounding the remainder by \(2|r'|^{101}/(101(1-(r')^2))\).
This gives \(0.4815450284<b<0.4815450285\), \(0.1665632765<\eta<0.1665632768\) and confirms \(1-\eta/2\simeq0.91671836\).

Removing successive integral binomial factors of the reversal gives integral exponents \(f_j\), since the next exponent is minus the residual coefficient.
Logarithmic differentiation gives \(t_j=\sum_{i\mid j}i f_i\).
Subtracting this integer transform at the actual index \(an\) gives \(\rho(-R_{\rm all}(n))\), with the minus inside and ties at \(-1/2\).
A prescribed initial segment alone cannot guarantee this at later indices in unbounded degree.
In the rational example of v123 all roots have modulus one and the first negative-log coefficient is \(-1/2\) at the arbitrarily late index \(l\), where (3) of v123 gives zero on the right.

The same unique squarefree split gives the exact transform in v123 (4) with denominator \(an\).
It inverts v120 (3) over divisors prime to \(a\).
After dropping restrictions by positivity, Cauchy–Schwarz pairs \(Z_j^{(a)}/\sqrt j\) with \(\sqrt j A_j\) and costs \(1/(acN)\).
For \(j\le\sqrt X\) the total constraint with \(y\) on both factors and the harmonic mean with prime value \(y^2\) give exponent \(y^2+2y-2-2b\log y=-\eta\) in the squared bound.
For \(j>\sqrt X\), set \(u=\sqrt b,\ v=y/u,\ x=X/j\).
All prime factors of the cofactor are counted at \(x\), hence its combined weight is \(y^{\Omega}\).
Lowering the cutoff on \(j\) in a bin of \(\log(2x)\) to \(e^{T_0}/2\) increases the majorant.
The \(O(T_0)\) dyadic intervals give harmonic cost \(O(B^{u^2-1}T_0^{1+y^2-u^2})\).
After squaring the cofactor estimate the powers are \(u^2-1-2b\log u=-\eta\) and \(1+y^2-u^2+2(y-1-b\log v)=0\), including the bin at \(x=1\).
The \(O(1+V)\) bins and \(\exp(O_C(V^{3/4}))\) cost \(B^{o(1)}\).
This verifies the upper count for arbitrary real lists, uniformly in \(a\).
With the lower count it gives (5) after squaring, retaining \(a^2\).

For each selected power \(i=a/\ell\), distinctness gives a full orbit of size \(d\).
The houses \(e^{ig}\) for these integer exponents are different, excluding common roots between different minima.
The smoothed Gram series converges absolutely and uses real reflected sums.
For \(|z|\le1\) the squared radial difference is
\(|1-\rho_0 z|^2-\rho_0|1-z|^2=(1-\rho_0)(1-\rho_0|z|^2)\ge0\).
The normalized original distance equals the folded factor on opposite sides and is bounded by it on the same side.
This gives \(d\) separate diagonal terms, \(d(d-1)\) ordered terms for each discriminant and \(d^2\) terms for each resultant, with smoothing loss \(1/(2R)\) per distance.
The two sign groups give the factor \(2e\) in v123 (10) and leave only positive coefficients of the upper bounds.
At \(R=\max(Ad,X)\) the inverse-radius terms inside the parentheses total at most \(A^2d^2/(2R)\le Ad/2\).
The separate diagonal cost is at most \(Ad\log(2R)\), and \(\sum_i i=aJ(a)\) bounds the measure cost by \(2Ad\,a\mu J(a)\).
The nonzero integer invariants have modulus at least one.
No uniform bound on the number of powers is required for (17).

At \(a=1,\ X\le d/4\), the polygon estimate applies to distinct roots alone.
Its Poisson minorant has nonnegative positive-frequency coefficients through \(d-2\), with constant in the ordered sum fixed at \(-d\log d\) by the regular polygon.
For \(q'=d-j\ge2\) the last \(\lceil q'/2\rceil\) triangular weights carry at least \((q'/d)^2/8\) of the mass even after the increasing tilt.
Integration over \(\rho=e^{-t/j},\ 1\le t\le2\) gains another factor \(\gg q'/d\) and measure \(1/(2j)\).
Thus removing \((1-j/d)^3\) costs at most \(64/27\) beyond the absolute constant, proving the claimed implication for \(\Delta_1\).
The order-index refinement of v123 is unnecessary here.

In (17) one has \(aN=T/g\).
For (6), bounded \(\omega(a)\) and \(a\mu=O(\log(2d))\) give the asserted \(O(d(\log(2d)+B))\).
If \(N\ge d\), even after dropping \(a^2\) this would imply \(N\ll B^{1+\eta+o(1)}\).
Thus \(N<d\) eventually and \(d\to\infty\).
For \(g>d^{-1/3}\) one already has \(g\sqrt d>d^{1/6}\).
Otherwise \((\delta/3)\log d\le L<B\le\log(2d)\), so \(T^2=L^{3+o(1)}\) gives \(g^2d\ge(\log d)^{2-\eta-o(1)}\).
This allows arbitrarily high exponents on a bounded number of primes, which may themselves vary, subject to the given size, distinctness and measure conditions.
The real exterior case uses two centers, \(a=1,\ h=0\), separability and the standing mass bound.
The claimed obstruction for \(\gamma<1-\eta/2\) follows by multiplication, and bounded degree gives only finitely many polynomials since the coefficient of order \(j\) in the reversal has modulus at most \(\binom dj e^\mu\).

### The shallow remainder without (3)

Restoring the omitted exterior differences to \(s\) gives a single real list \(\widetilde s\) at all frequencies.
Its difference from the ordinary traces has precisely the retained labels, so its rounded values equal \(\theta^I\).
The real-list upper count would give the energy lower bound for \(\widetilde s\).
Only the original reflected energy uses the polynomial upper bound.

For same-side pairs the normalized distance contains the additional factor \(|w_i-w_l|/|1-w_i\bar w_l|\le1\).
In the product of folded factors one can conjugate individual factors inside moduli to obtain a polynomial in each variable in turn.
Maximization on the circle and the Vandermonde row norms \(\sqrt d\) bound the squared product by \(d^d\).
The log discriminant already counts ordered pairs, so dropping other nonnegative losses gives \(\sum_{i\ne l}\mathcal G_{il}\le\Delta_\lambda\) on the omitted labels, without assuming matching interior labels.
Distinctness is required at every selected \(\lambda\).
Since \(v_i\le ah\le G\to0\), the numerator of \(1-e^{-2\mathcal G_{il}}\) is \(\gg v_i v_l\) and its denominator is at most \((v_i+v_l)^2+x_{il}^2\).
Use \(1-e^{-2\mathcal G_{il}}\le2\mathcal G_{il}\) and
\[
 \frac{(v_i+v_l)^2+x_{il}^2}{1+Y_1^2x_{il}^2}
 \le4a^2h^2+Y_1^{-2}.
\]
The diagonal costs \(\lambda^2 h\mu_0\) or less, proving (19), including coincident angles and the empty remainder.

The cutoff exponential is supported in \([-2Y_1,2Y_1]\) and its second derivative is bounded by \(O(Y_1^{-2}e^{4Y_1ah}(1+Y_1ah)^2)\).
Integrating twice for second differences gives the stated absolute sum.
Combining with the trivial estimate covers \(x=0\) as well.
Bound \(j\) by \(Y_1\) in \(j|B_{\lambda,j}/j|^2\) before extending the integral expression through zero and negative indices.
Expansion gives \(t+t'\) in the real exponential and integration volume \(4v_i v_l\).
The kernel contributes the second \(Y_1\) and (19) contributes the second quadratic factor, giving exactly the loss in (18).
Cauchy–Schwarz costs at most \(2E_a(Y_1)+2A\sum_\lambda\sum_{j\le Y_1}|B_{\lambda,j}|^2/j\) for the modified energy.
Here \(A\) is bounded and \(\Delta_\lambda\le d\log d+2da\mu\).

For bounded \(aNh\), the diagonal term is \(O(aN\mu_0)\), negligible compared with the lower bound even for growing \(a\).
The same degree argument applies with the additional measure and \(T\) conditions.
For \(a=1,\ g=d^{-\alpha+o(1)}\) and the given \(T\), the exponential costs at most \(N^{8\kappa}\), the fourth power costs \(N^{o(1)}\), and the bracket costs at most \(N^{\max(1,1/\alpha)+o(1)}\).
The strict condition on \(8\kappa\) makes the total exponent less than two.
The last limitation should be read at the actual frequency scale \(aN=T/g\).
For growing \(a\), \(d\gg N^2\) alone does not ensure compatibility with (17).
The argument needs the bounded arc cover and leaves both alternatives of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract) unresolved.

### Dependency status and source completeness

I checked the mathematical bodies behind the [v123 decision](../../claims/Yin_C_G0917_v123.md#decision-restricted-row-count) and [v124 decision](../../claims/Yin_C_G0917_v124.md#decision-taylor-orders-at-short-arcs).
The v124 text through line 306 matches R1721.
The only change within the v123 proof since the input to R1720 makes the population hypothesis explicit at lines 287–288.
It agrees with the conditional reading above.
Neither the earlier order selection of v119 nor the bounded-list conclusions of v120 supply a tail estimate here.
There is no circular use of v125 in these premises.

I found no unresolved source premise at the uses checked.
I checked and accept [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) in the Spring 2007 original with modulus and residue one, \(A=3\) and source \(\epsilon=1\).
Partial summation integrates the error against \(dt/t^2\) with bounded cost and gives the reciprocal-prime formula down to bounded cutoffs by changing the constant.
The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) uses the total monic log measure, without the degree division needed for normalized height.
For the entire Taylor integral and the separate disk polynomials I checked and accept Shapiro's [Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88) on the indicated disks, with constant polynomials immediate.
The boundary determinant agrees with the [Vandermonde argument for Smy08 (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation).

I checked the simultaneous approximation comparison in [EPF26, slide 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) in turns before the factor \(M\).
[MV25, Lemma 24.4 and Theorem 24.5, pp. 45–46](../../literature/pdf/MV25.pdf#page=53) identify the local residue method and give a comparable mean estimate with moment parameter \(s/k\) in Theorem 24.5.
[KMS22 v4, Lemma 2.5, pp. 6–7](https://arxiv.org/pdf/2001.03380v4#page=6) treats a weighted product phase with rational approximants.
The residue-box estimate above uses v115's direct moments and coefficient sizes.
[BMT21 v4, p. 2](https://arxiv.org/pdf/1906.12203v4#page=2), [equation (2.1)](https://arxiv.org/pdf/1906.12203v4#page=7) and [equations (2.9)–(2.11)](https://arxiv.org/pdf/1906.12203v4#page=9) identify the constants and local counting method, with different weights and a prescribed total count there.
The pointwise truncation is the binomial identity in [Ford, Spring 2023, Lemma 1.4 and Theorem 1.5, pp. 12–13](https://ford126.web.illinois.edu/sieve2023.pdf#page=12) applied to the number of successes before expectation.
These method comparisons supply no missing estimate for the discarded rows.
I checked the indicated passages and applications without a full external proof audit, a novelty assessment or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v125 data](../../claims/Yin_C_G0917_v125.md#data) | Full and retained lists, scales, restrictions (1)–(3), powers, angles and cutoff example. |
| [Finding](#finding) | [v125 statement](../../claims/Yin_C_G0917_v125.md#statement) | Both counts and all hypotheses, (5)–(6), constants, real exteriors and the measure obstruction, subject to the failed transfer. |
| [Finding](#finding) | [v125 residues](../../claims/Yin_C_G0917_v125.md#residues) | Both restricted moments, complete boxes, geometric factors, uniform losses and parameter choices in (7)–(8). |
| [Finding](#finding) | [v125 weights](../../claims/Yin_C_G0917_v125.md#weights) | Prime sets, (9)–(10), excluded starts and the precise support of the small-divisor assertion. |
| [Finding](#finding) | [v125 sieve](../../claims/Yin_C_G0917_v125.md#sieve) | Residue probabilities, endpoints, truncation, phase mass and output multiplicities in (11)–(14). |
| [Finding](#finding) | [v125 tails](../../claims/Yin_C_G0917_v125.md#tails) | (15), counterexample to line 303 and lines 309–313, restricted loss, omitted depths, angular comparison and distance transfer. |
| [Finding](#finding) | [v125 tilt](../../claims/Yin_C_G0917_v125.md#tilt) | (16), both tails, simultaneous cutoffs, exponent, independent population bounds and dependence of large rounded values on the transfer. |
| [Finding](#finding) | [v125 degree](../../claims/Yin_C_G0917_v125.md#degree) | Conditional deductions (5), (17), (6), powered degree requirements, deficit and prefix limitation. |
| [Finding](#finding) | [v125 shallow](../../claims/Yin_C_G0917_v125.md#shallow) | Modified list, conditional lower bound, ordered pairs, (19), kernel, (18), growth examples and final limits. |
| [Finding](#finding) | [v124 data](../../claims/Yin_C_G0917_v124.md#data) | Full hypotheses on the sublist, actual angle lifts and divisor sets. |
| [Finding](#finding) | [v124 statement](../../claims/Yin_C_G0917_v124.md#statement) | Both conclusions of (2) for the retained sum, uniformity and common step. |
| [Finding](#finding) | [v124 shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Box approximation, common multiple, reality, integral normalization and Taylor error. |
| [Finding](#finding) | [v124 interval](../../claims/Yin_C_G0917_v124.md#interval) | Aligned starts, common orders, maxima and depth cutoff. |
| [Finding](#finding) | [v124 normalization](../../claims/Yin_C_G0917_v124.md#normalization) | Sum of masses, endpoint estimates and multiplicities in (7). |
| [Finding](#finding) | [v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Integrated and discrete variance bounds. |
| [Finding](#finding) | [v124 components](../../claims/Yin_C_G0917_v124.md#components) | Between-arc summation, within-component directions and mean square. |
| [Finding](#finding) | [v124 orders](../../claims/Yin_C_G0917_v124.md#orders) | Density, weight and logarithmic window at growing orders. |
| [Finding](#finding) | [v123 rows](../../claims/Yin_C_G0917_v123.md#rows) | Defining crossing, numerical constants and restrictions at every cutoff. |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Real transform, Euler integrality, reflected sums, powers, ties and rational example. |
| [Finding](#finding) | [v123 statement](../../claims/Yin_C_G0917_v123.md#statement) | Arbitrary-list (4), reduction (6) and hypotheses of polynomial (5). |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Prime estimates and both uniform multiplicative means (7). |
| [Finding](#finding) | [v123 divisors](../../claims/Yin_C_G0917_v123.md#divisors) | Both divisor ranges, endpoints, logarithmic losses and exponents. |
| [Finding](#finding) | [v123 products](../../claims/Yin_C_G0917_v123.md#products) | Distinct powers, signed Gram matrix, (9)–(10), total loss and polygon alternative. |
| [Finding](#finding) | [v123 sharpness](../../claims/Yin_C_G0917_v123.md#sharpness) | Real-list example and conditional comparison for a supplied population. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Coefficient window, degree range and method attribution. |
| [Finding](#finding) | [v115 mean](../../claims/Yin_C_G0917_v115.md#mean) | Prescribed differences, cover and moment parameters. |
| [Finding](#finding) | [v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | Congruences, induction and loss in (2). |
| [Finding](#finding) | [v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Positivity, box expansion and geometric savings used in (7) of v125. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Same remainder at the original index, including ties. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Ordinary, reflected and angular trace differences only. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Phase lifts and normalization in (2) only. |
| [Finding](#finding) | [v120 inversion](../../claims/Yin_C_G0917_v120.md#consequences) | Forward divisor identity (3) without corrections. |
| [Finding](#finding) | [v119 orders](../../claims/Yin_C_G0917_v119.md#orders) | Comparison of the earlier maximum and order selection only. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral ordinary trace identity only. |
| [Finding](#finding) | [v22 Euler factors](../../claims/Yin_C_G0917_v22.md#euler) | Integral successive removal in the reversal. |
| [Finding](#finding) | [v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | Ordered reflected distances and radial loss only. |
| [Finding](#finding) | [C0147 v119 polygon](../../claims/Yin_C_G0147_v119.md#polygon) | Proof of (3) for distinct roots at the quarter-degree cutoff. |
| [Finding](#finding) | [C0345 v401 collision](../../claims/Yin_C_G0345_v401.md#collision) | Folded distances and disk determinant argument only, without paired interior collisions. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, prime upper and reciprocal bounds and dyadic prime count. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure of the monic minimum. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Determinant estimate (33) at boundary points only. |
