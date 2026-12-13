---
author: Yin
---

# Independent review of Fourier stability and integral extensions in C917 v89

<a id="finding"></a>
## Finding on Fourier stability and extensions

At 2026-12-13T04:28 UTC I completed the independent mathematical inspection for Yin of [C917 v89](../../claims/Yin_C_G0917_v89.md#statement), lines 1–352, SHA-256 `CF74EE63884423E961C37FA2BD82F33836BF4ED61AF594826BBF4FF80844D72F`.
I was the separate Codex reviewer, took no part in proof development or repair and had no proposer discussion.
I received the fixed candidate and the review instructions, read the local rules and reconstructed the argument from the claims and source inputs before consulting prior project findings.
I checked the required parts of v88 directly, including their proofs.

**I support adoption of the whole fixed v89 argument at its stated scope.**
I found no failed implication, circular dependence or unresolved mathematical premise.
In particular (1) controls the sum of all absolute integer coefficients for each fixed finite \(q\ge2\).
In (3) the proof gives
\[
  \|w\|_{\ell^q}\ll_{p,q}\sqrt C+C+D^2+D\qquad(2<p<q<\infty).
\]
The extension equivalence holds separately for \(L^1\) and \(L^2\), with (4) for every bounded-cost extension.
The comparison for arbitrary corrections has its additional hypotheses on the boundary data.
This finding makes no adoption decision.

The proof supplies no bound at \(q=p\) in (3), no general uniform bound for (10) or (11) from (2) alone and no assertion that the two function norms are equivalent.
It requires finite integral corrections and gives no bound on their largest index.
It settles neither alternative in the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).
I reviewed no subsequent application or Task completion.

### Fourier conventions and the norm

The coefficient of dilation by \(d\) in either \(JK\) or \(KJ\) is \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
All input indices are at most the output index, so the inverse also holds on each prefix.
The series for \(\mathcal F\) converges in \(L^2\) by orthogonality and completeness, with coefficients \(f_n\) at both signs and zero mean.
Thus the squared norm doubles.
For [C147 v130, (2)](../../claims/Yin_C_G0147_v130.md#coordinates), taking real parts of the radial logarithm gives coefficients \(-r^l/(2l)\) at \(\pm l\).
Their quadratic convergence and the pointwise radial limit off the zero identify the boundary logarithm.
Dilation by \(j\) and multiplication by \(-2c_j\) give \(c_j/l\) at \(jl\).
Factoring \(1-z^j\) by exact root orders and inverting over divisors give both directions of the cyclotomic description, with the sign chosen for constant term one, including \(1-z\) at order one.
Empty lists and common factors cause no exception.

Every decomposition bounds the supremum of the coefficients by its cost, which gives definiteness of the infimum norm.
Combining decompositions gives the triangle inequality.
Subtracting the mass times arclength costs at most another copy of the variation, and reflection multiplies the error norm by \(2^{1/q}\).
Averaging a character over the \(l\) preimages gives zero unless \(l\mid n\), then the character at \(n/l\).
Averaging rotations instead retains just multiples of \(l\).
Both maps preserve real even symmetry and contract variation and the respective list norms.
The measure term of (5) integrates \(\overline P\), and Hölder handles the other term before taking the infimum.

### Witnesses and recovery on the entire frequency set

Each simultaneous projection in the random selection keeps index \(n\) with probability \(t^{|C(n)|}\).
The deleted part of degree above \(d\) costs at most \(2^{-d}W\le1\) on the stated interval by its absolute coefficient sum.
The substitution has first derivative zero and second derivative \(1/4\) at zero.
The cosine coefficients of the truncation have norm \(O(U)\), so \(4\sum_{k\le d}O(U)k^2=O(Ud^3)\) bounds the singleton list.

At \(Q_i\) every other witness vanishes modulo \(Q_i\), and neither \(n_i\) nor \(2n_i\) vanishes there.
Thus differences of signed sums distinguish all sign choices and each sum fails exactly its used conditions.
For \(r>0\), \(1<q'\le2\) gives \(r\lambda^2\le1\) and \(2r(\lambda/2)^{q'}=2^{1-q'}\le1\).
These give the two product bounds, including the constant Fourier term.
The two linear frequencies per witness together contribute \(-\mathrm i\lambda|b_{n_i}|\) in (5), and all other terms contribute zero.
This proves (6) with an absolute constant, also trivially for \(r=0\).
For the polynomial observation at line 141 one can keep its actual constant coefficient in the projection argument.
It disappears on differentiation, so the original density gives \(U\le1+M_1\) even if the polynomial has nonzero mean.
One should not infer that subtracting the mean contracts \(X_q\).

Now let \(t>0\) count the occupied positive indices of \(c\), set \(A=\max|c_j|\) and use \(L=\log(2+t),\ L_1=1+\log(2L)\).
The positive list \(b=Jc\) has \(\|b\|_\infty\le M\) and \(\|b\|_2\le\sqrt{\zeta(2)}tA\).
Distinct inverse inputs and \(\sum_{l>64t^2}l^{-2}\le1/(64t^2)\) give the absorbable \(\sqrt{\zeta(2)}A/8\).
The remaining cost is at most \(M(1+\log(64t^2))\), hence \(A\ll ML\).
The least occupied index forces \(M\ge1\).
The empty case is immediate.

In (7) the multiplier \(l\) gets the factor \(\sum_{d\mid(l,\prod_{p\le Z}p)}\mu_{\rm M}(d)\), independently of any primes in \(n/l\).
The operator cost is at most \(\prod_{p\le Z}(1+1/p)\ll\log(2Z)\).
For \(Z=t^6\) every surviving \(l>1\) exceeds \(Z\), so the reflected quadratic error is \(O(tA/\sqrt Z)=O(A/t^2)\).
It is an admissible \(X_q\) error for \(q\ge2\).
Thus \(U\ll_{M,q}L\) for the reflected \(c\), and \(W\le2tA\) gives \(\log(2+W)\ll_M L\).
Equation (6) gives \(r\ll_{M,q} L^{4q}\).

With \(Z=L^{10q+30}\), work at **any** \(n>0\).
At most \(t\) nonzero terms have \(l>t^3\), at total cost at most \(A/t^2\).
In a maximal pairwise coprime family of contributing rough multipliers \(1<l_i\le t^3\), choose \(p_i\mid l_i\).
The index \(n/l_i\) loses at least one factor \(p_i\) and retains the full power of every other selected prime in \(n\).
Thus it fails exactly the condition for \(p_i^{v_{p_i}(n)}\), with all \(p_i\) odd for large \(t\).
Integrality gives witness magnitude at least one.
There are \(O(L)\) prime factors per selected multiplier.
Maximality makes their full union meet every contributing short multiplier, including the selected ones.
Each prime costs at most \((1+3\log t)/p\).
This also covers an empty selection and gives (8) with error
\[
 O_{M,q}\big(L/t^2+L^{-6q-27}\big).
\]
Reflection and the zero constant extend it to all integers, including those outside the support.
For sufficiently large \(t\), nearest-integer rounding therefore recovers every signed coordinate.

### The convolution and the quantitative gap

The multipliers \(l\le t\) cost \(O(\sqrt t\,A L)\) in quadratic norm and the remaining tails cost \(O(tA/\sqrt t)\).
The second prime cutoff costs \(O_q(L_1)\), giving \(\|u\|_2\ll_{M,q}\sqrt t\,L^2L_1\) and \(\|u\|_{X_q}\ll_{M,q}L_1\).
Choose a decomposition of cost at most \(\|u\|_{X_q}+1\).
Only finitely many coefficients exceed \(\delta=1/(64j)\), \(j=\lceil q/2\rceil\), in absolute value in its error list.
Their density has variation at most \(\delta^{1-q}\|v\|_q^q\), preserving reality and evenness when moved together.
The new variation is \(O_{M,q}(L_1^q)\).
Once (8) costs at most \(\delta\), every coefficient of \(\rho'\) differs from its integer by at most \(2\delta\), including at zero.

Convolution raises the coefficients to power \(j\).
Their moduli on the \(2t\) signed indices are at least \(1-2j\delta=31/32\), and elsewhere at most \((2\delta)^j\le1/32\).
The signs need not survive this power.
Since \(2j\ge q\), splitting \(u-v'\) gives
\[
 \sum_n|\widehat{\rho'}(n)|^{2j}
 \ll_j \|u\|_\infty^{2j-2}\|u\|_2^2+\delta^{2j-q}\|v'\|_q^q
 \ll_{M,q} tL^4 L_1^{2j}.
\]
For \(q=2\) one has \(j=1\) and both zero powers are factors of one.
The square-summable coefficients produce an \(L^2\) function in the closed span of the exponentials by [Keh25, Lemma 5.27, p. 55](../../literature/pdf/Keh25.pdf#page=55) and the Cauchy criterion.
Its difference from the convolution annihilates all trigonometric polynomials, hence all continuous functions by uniform approximation.
Indeed the mass-one Fejér kernels are \(O_\eta(1/J)\) at distance at least \(\eta>0\) from zero, so convolution approximates continuous functions uniformly.
This proves equality of the measures and gives the variation bound \(\|\rho'\|_{\rm TV}^j\) for the first norm.

I checked the following chain in [C147 v208](../../claims/Yin_C_G0147_v208.md#statement).
Write \(N\) for the large-set size there and \(M_*,D_*\) for the bounds on the first norm and on the second norm divided by \(\sqrt N\).
The phase-matched polynomial has fourth power integral at most the ordered additive energy.
Interpolation at \(4/3\) therefore gives energy at least \((7/8)^4 N^3/(M_*^2D_*^2)\), enough for \(K=4M_*^2D_*^2+2\).
Popular sums at threshold \(N/(2K)\) carry at least half the required energy, giving graph density at least \(\beta=1/(2K)\).
The neighborhood in v208 has size at least \(\beta N/\sqrt2\) and bad-pair fraction at most \(1/50\) by the displayed expectation difference.
Deleting vertices with more than a quarter bad partners removes at most \(4/50\) of it.
Each surviving pair admits at least \((|B|/2)(\beta^2 N/100)^2\) walks.
Four consecutive sums recover a walk from its first vertex and determine its endpoint difference.
With at most \(2KN\) popular sums this yields \(|A-A|\ll K^9N\) and \(|A|\gg N/K\).
Minimizing growth over subsets of \(-A\) bounds the growth factor by \(O(K^{10})\).
If \(X_0+c\) is the overlap of a new translate of the minimizer \(X\) with the old union, the enlarged union already contains \(X_0+A+c\) of size at least \((|X+A|/|X|)|X_0|\).
Summing the increments gives doubling \(O(K^{20})\).

A Fejér order \(J>7\max_{n\in S}|n|\) retains the \(3/4\) lower threshold.
A sufficiently large prime \(p_0>4J\) preserves the sums, makes the mean modulus of the transferred coefficient list less than \(1/8\) and gives algebra norm at most \(2M_*\) by Riemann sums of the fixed polynomial on the circle.
The normalized finite transform is \(f_J(-h/p_0)/p_0\).
Put \(\ell=\log(2K)\), \(V=\log(2M_*\ell)\).
[San20, arXiv v5](../literature/San20/Yin_U001.md#local-regularity), Proposition 8.1, gives initial dimension and log covering cost \(O(\ell^3V^4)\) and mass at least \(\exp(-C\ell\log(2\ell))\) for a suitable translate against each eligible law.
Choose \(a=1+C\ell\log(2\ell)/\log 4\) as norm exponent, so this mass exceeds \(4^{-a}\).
With both scale and accuracy \(1/(128M_*)\), Proposition 7.1 and Lemma 4.2 cost \(1/64\) each in the translated estimate and oscillation.
Some support point attains error at most the resulting \(1/32\) norm bound at each translate.
This puts the smoothed moduli in \([0,5/32]\cup[23/32,\infty)\), so allowed shifts preserve the high set.
The reflected law is eligible by symmetry and nesting.
If the smoothed value at the specified translate had modulus below \(1/2\), the local error would exceed \(1/16\) in \(L^a\).
The mean modulus remains below \(1/8\).
The high set is thus nonempty and proper, forcing the small Bohr set to be trivial in the prime group.
For \(d_0=\max(1,\dim B)\), Proposition 7.1 adds \(O(aM_*^2 V^2)\) to the dimension bound and \(O(M_*d_0 V+aM_*^3 V^3)\) to the log covering bound.
Lemma 3.8 costs at most another \(O((d_0+aM_*^2 V^2)V)\) after taking logs.
Using \(a\ll\ell V\) and \(N\ll K|A|\) gives
\[
 \log(2N)\ll M_*\ell^3V^5+M_*^3\ell V^4.
\]
No diameter or near-integrality assumption enters this estimate.

Here \(N=2t\) and one may choose \(M_*\asymp_{M,q} L_1^{qj}\) with \(M_*\ge1\) and \(D_*\asymp_{M,q}L^2L_1^j\).
Both \(\ell,V\ll_{M,q}L_1\).
Thus \(L\ll_{M,q}L_1^{qj+8}+L_1^{3qj+5}\), impossible along unbounded \(t\) for fixed \(M,q\).
Together with \(\sum|c_n|\le tA\) this proves (1).

### Required prefix estimates in v88

I checked [v88](../../claims/Yin_C_G0917_v88.md#statement) first at SHA-256 `C820ED769AEE8A9F065D088EF5DDBCF850AF6294CFD30AD2F507BC1600C8A404`.
During the review it acquired the Williams and Hoeffding citations and an assessment selecting [R1636](Yin_R_G1636_v1.md#finding).
Taking lines 1–422 of SHA-256 `F0A9F58BCD8FD62A6A83A0DCCA69CD8CFD2EC59BBA569E58ADE8FA776559B2B3` and omitting only lines 84 and 276 in memory reproduces the first hash.
The required argument is unchanged.

**Harmonic estimate (5).**
[Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus and residue one, exponent three and auxiliary parameter one gives the prime-count error \(O(x/\log^3 x)\).
Partial summation gives \(\sum_{p\le x}1/p=\log\log x+c+O((\log x)^{-2})\) by integrating the error against \(dx/x^2\).
Convergence to the same constant gives the difference \(\log(3/2)+o(1)\).
A bounded remainder alone would not give that difference.
The log product differs from the reciprocal sum by \(O(1)\), and at most \(Y\) added primes above \(Y\) cost at most one in reciprocal sum.

Let \(D=|D_1|\), \(U=B^{1/4}\).
For \(D>U/2\) the term at one suffices since \(B^{-1/8}D>B^{1/8}/2\gg\log B\), and \(D=0\) is immediate.
Otherwise for \(D\ge1\) factoring each integer through \(U\) into its excluded prime part, a square and an eligible squarefree part bounds the harmonic sum by \(O((\log(2Y)+\log(2+D))Z)\).
Here \(Z\) is the eligible reciprocal mass and the reciprocal sum over squares is \(\zeta(2)\).
After any history of the prime tests, deleting \(p\) injects continuations containing it into omissions with \(p\) times the weight.
Inclusion thus has probability at most \(1/(p+1)\).
The initial cap retains \(D^2\).
For \(|D_{m_0}|\le p/2\) this integer has least magnitude in its residue class, and above that threshold the omission branch contributes at least \((1-1/p)(p+1)^2/4\ge p^2/4\) by integrality and oddness.
The next parameter is at least \(p+1\), even at the last test.
Thus the expected terminal capped square is at least \(D^2\), also when there are no eligible primes, giving the weighted lower bound \(ZD^2\).

For \(|D_m|\le\sqrt B/2\) the prime appended in \((\sqrt B,B^{3/4}]\) preserves the magnitude lower bound, is uniquely recoverable and puts \(mp\) in \((\sqrt B,B]\).
The exclusions cost at most \(Y/\sqrt B\le Y^{-3}\) from a positive limiting reciprocal mass.
Otherwise \(B^{-1/8}D_m^2>B^{7/8}/4\) dominates the terminal cap.
The two sums cover \(\gg ZD^2\), giving (5) since \(\log(2Y)+\log(2+D)\ll D\log(2Y)\).

**Characters and conditioning in (6)–(8).**
In \(z=K_{\mathcal P}Je^0\) prime cancellation leaves just the rough divisors of each index.
The smooth geometric series gives \(J_{\mathcal P}K_{\mathcal P}=I\) coefficientwise, hence \(y=J_{\mathcal P}z\).
On the uniform group of order \(v\), \(W_1\) has mean \(z_N\) and value \(e_N^0\) on units.
The new divisors in \(W_{ap}\) carry a multiple of \(p\) for \(p\nmid a\), so differences at two points satisfy (5).
An order \(k\) character averages to \(\mathbf1_{k\mid m}\) on multiples of \(m\mid v\), whose mass is \(1/m\).
For \((a,k)=1\), reducing \(a/(kl)\) gives \(s=a/d,\ m=kl/d\) with \(d=(a,l)\).
Since \(l\mid av/k\) and \((l/d,a/d)=1\), \(l/d\mid v/k\).
The inverse \(l=(a/s)(m/k)\) gives the bijection even for repeated primes.
Each term has coefficient \(s/m=a/(kl)\), proving \(w_a(k)=(a/k)z_{aN/k}\) in (7).
For general \(a=a'b\), \(k\mid m\) forces \((s,k)=1\) and removes the part \(b\) supported on primes of \(k\).
There are \(\varphi(k)\) characters of order \(k\) and the sum of \(1/b\) on all such prime powers and their products is \(k/\varphi(k)\).
Enlarging the \(b\)-sum therefore gives weight
\[
  \frac{\varphi(k)}{a'}\frac{k}{\varphi(k)}
       \left(\frac{a'}k\right)^2=\frac{a'}k .
\]
This checks the exact multiplicity in (8).

The case \(v=1\) has no change.
Initially, the independent-copy difference is integral, so its absolute moment is bounded by twice the variance of \(W_1\).
Conditioning costs \(O(\log(2P_0))=O_\alpha(\log(2Y))\) and \(a=1\) suffices.
At later steps prime-power coordinates are independent by the Chinese remainder theorem.
Given \(A_{P^2}\) for \(X\), sharing the components through \(P\) and resampling the rest gives \(X'\) the law conditioned on \(A_P\).
The mean change costs \(O(\log P)\) times the unconditional first absolute difference.
Applying (5) pointwise with \(B=P^\alpha\ge Y^8\) permits averaging squared differences.
Conditional independence given the retained coordinates gives twice the expected conditional variance.
Averaging over the later coordinates deletes precisely the characters whose orders contain a prime above \(P\), so only their squared coefficients enter that variance.
Here \(a\le B<k^\alpha\), \(\log P/\log B=1/\alpha\), the large strips are disjoint and the small weights sum to \(\sum_{i\ge0}Y^{-2^i}\).
Telescoping and (8) prove (6).
Every input \(aN/k\le Nk^{\alpha-1}\le H\) because \(k>Y\).

**Rows, simultaneous tests and recovery.**
Conjugating by the square roots of the weights gives the positive majorant \(d_b(l)/\sqrt l\), also for restricted matrices.
For each fixed rough part the series for \(V_b\) converges absolutely and its product with the test polynomial projects to exactly the transpose sum over \(u=dl\).
Hölder with \(2s_0,2s_0/(s_0-1)\) costs \(s^{1/(2s_0)}\) by the supremum bound.
The log summands are centered by the power series and bounded by \(2/(\sqrt p-1)\le7/\sqrt p\) for both \(b=1,2\).
Endpoint convexity, the series of \(\cosh\) and independence give \(\log\|V_b\|_{2s_0}\le49s_0\sum_{p\in\mathcal P}1/p\).
For \(F=1+\log\log(3Y)\) the choice \(s_0=\max(2,\sqrt{\log(3s)/F})\) gives total log cost \(O(\sqrt{F\log(3s)}+F)\), including \(s=1\).
Summing squares over the rough parts proves (9).

At most \(\binom{s}{2}\le Y\) extra primes separate all target smooth parts by valuations.
Reduced fractions give distinct indices for each target, and their rough numerators and denominators preserve its smooth part.
Thus multiplying (6) by \(N/H\) charges each \(m=aN/k\) just once with weight \(m/H\).
The \(b=1\) case of (9) on \(K_{\mathcal P}\) proves (10) with the inherited \(\alpha\) dependence.
For \(X=2Rt\) there are at most \(X\) distinct targets \(M=N/l>H\) from \(N\in S\), since \(l\le2R\).
These multipliers are smooth for \(Y\ge X^2\), and \(l=1\) includes all of \(S\) among the targets.
Each column on \(S\) has norm \(O(\sqrt{M/(RH)})\ll (M/H)/\sqrt R\), also for \(RH/M<1\).
For \(M\le H\) the two operators with the intervening cutoff give at most \(\tau(l)\) factorizations, each costing at most \(1/l\).
Thus the \(b=2\) bound followed by \(N>RH\) costs \(\mathcal B\sqrt{C/R}\) in the unperturbed case.
The other part costs \(O(C\log(2Y)\mathcal B^2/\sqrt R)\) by (10).

At \(\alpha=1/2,\ Y\asymp X^2\) with a large absolute multiplier, the log loss is \(O(g(\log(3Rt)))\) for \(g(u)=\sqrt{u(1+\log u)}\).
This gives v88 (2) with either loss.
For whole octaves \(t\le2RH\) the log loss is \(O(g(\log(3H))+g(1+\log R))\).
Squaring and summing over dyadic \(R\) preserves the stated dependence on \(H\) since \(g(u)=o(u)\).
The rank summation below gives v88 (3) for all finite \(q>2\) when the majorant is zero.
No occupancy estimate, earlier-prefix hypothesis or example of v88 enters v89.

### The perturbation and its exponents

In v89 take \(0<\alpha<1/(p-1)<1\).
Choose \(Y=A X^\gamma\) with sufficiently large \(A,\gamma\) depending only on \(p,\alpha\) so that \(Y\ge X^2\) and \(Y^{1-\alpha}\ge2R\).
The loss \(\log(2Y)\mathcal B(|\mathcal N|,Y)^2\) is \(O_{p,\alpha,\epsilon}(X^\epsilon)\) for every \(\epsilon>0\) by the preceding calculation.
On each target \(e_M^0=0\).
On its input indices \(m\le H\), \(z_m^*=z_m^x+z_m^r\) by triangularity.
Splitting the square costs a factor two.
Disjointness and the \(b=1\) matrix estimate bound the \(x\) contribution by \(O_{p,\alpha,\epsilon}(CX^\epsilon)\) using just \(\sum m|x_m|^2\le CH\).
Applying the integral estimate directly to \(x\) or \(r\) as separate Euler data would be unjustified.

The octave norm of \(z^r\) costs at most \(D\prod_{p'\in\mathcal P}(1+1/p')\ll D\log(2Y)\) since \(I_T\) pulls back to \(I_{T/l}\) or the empty set.
For fixed \(M\) and \(B<k\le2B\), the \(O_\alpha(B^{1+\alpha})\) distinct inputs lie between \(M/(2B)\) and \(MB^{\alpha-1}\), through \(H\).
They fit in \(O_\alpha(\log(2B))\) octaves ending at or below \(H\), even if the lower endpoint is below one.
Hölder contributes the count to power \(1-2/p\) and the octave count to power \(2/p\).
Including the maximum weight \(B^{\alpha-1}\) gives exponent
\[
  \alpha-1+(1+\alpha)(1-2/p)
  =-\kappa,\qquad \kappa=2(1-(p-1)\alpha)/p>0 .
\]
Summing \(B=Y2^j\) and including the outer logarithm costs
\(O_{p,\alpha}(D^2Y^{-\kappa}\log^{3+2/p}(2Y))\ll_{p,\alpha} D^2Y^{-\kappa/2}\).
The total target weight is at most \(2RX\le X^2\).
Consequently \(\gamma\ge6/\kappa\) leaves a factor at most \(X^{-1}\), proving (9).
For example \(\alpha=1/(2(p-1))\), \(\kappa=1/p\), \(\gamma=6p\) meet all requirements.

The columns from \(M>H\) cost \(O(R^{-1/2})\) times (9).
The shorter \(x\) part costs \(O_{p,\alpha,\epsilon}(\sqrt{C/R}\,X^\epsilon)\) by the two-factor matrix bound.
For the shorter \(r\) part, dropping smoothness and the intermediate restriction after taking absolute values gives precisely the stated domination by \(U\).
Put \(\eta=(1/p-1/q)/2>0\), \(1/s=1-2\eta\).
Then \(1<s<q,\ p<q\), and \(1/p+1/s=1+1/q\).
Only multipliers \(l>H/T\) can take inputs in \(I_T\) above \(H\).
For each prime \(P\) with \(P^\eta<2\), the supremum of \((a+1)P^{-a\eta}\) over \(a\ge0\) is finite.
For all other primes \(a+1\le2^a\le P^{a\eta}\), hence \(\tau(l)\ll_\eta l^\eta\).
Since \(s(1-\eta)=1+s\eta\), the restricted kernel has \(\ell^s\) norm \(O_{p,q}((T/H)^\eta)\).
[Mor20, Theorem 1.1, p. 108](https://www.emis.de/ft/50526#page=2) applies with exponents \(p,s,q\) on the discrete abelian group of positive rationals with counting measure.
In [C909 v7, (10)](../../claims/Yin_C_G0909_v7.md#integers) the reciprocal Hölder exponents \(1/q,1/p-1/q,1/s-1/q\) sum to one and summing the product term counts each factorization once.
This proves the same inequality directly for the nonnegative majorant.
The input octaves \(T=H2^{-i}\ge1\) cover through one, giving \(\|U\|_q\ll_{p,q}D\sum_{i\ge0}2^{-i\eta}\).

The list \((|w|-U)_+\) is independent of \(S\) and its auxiliary primes.
At rank \(t\) the largest \(t\) terms have quadratic norm at least \(\sqrt t\) times that magnitude.
The estimate thus gives
\[
  O_{p,\alpha,\epsilon}\big((\sqrt C+C+D^2)(Rt)^{-1/2+\epsilon}\big)
\]
for each rank.
Taking \(\epsilon=(1/2-1/q)/2\) makes \(q(1/2-\epsilon)>1\), summable over ranks and dyadic \(R\).
Since \(|w|\le U+(|w|-U)_+\), this proves (3) with the asserted dependence and without a global \(\ell^p\) bound on \(r\).
This includes \(C=0\) or \(D=0\), with both zero forcing \(e=0\).

### Both extension tests and the unrestricted correction

For a finite extension, \(c=e^{\rm ext}-e^0\) is zero throughout the prescribed prefix, so \(Jc\) equals the difference of the two tail lists on **all** positive indices.
The first tail function is a real even density of variation at most \(M_0\) in either test, by probability normalization.
Use (3) at \(q=2p\) for the negative of \(w\).
Equation (1) gives (4) with only \(p,C,D,M_0\) as parameters.
The column norm \(\sqrt{2\zeta(2)}\) bounds the change in either function norm per unit of coefficient mass.
The converse takes \(e^0\), and choices within one handle bounded infima without assuming minimizers.

On the positive list the inner product of columns \(j,k\) is \(jk\sum_{m\ge1}(m[j,k])^{-2}=\zeta(2)(j,k)^2/(jk)\).
This is half the two-sided normalization of [C917 v46, (5)](../../claims/Yin_C_G0917_v46.md#signs) with all positive indices.
Subtracting the prefix leaves exactly (10), namely \(\|w\|_2^2=\|\mathcal F(w)\|_2^2/2\).
Removing the real Fourier polynomial of the prefix from the logarithm with factor \(-2\) gives (11) exactly.
For \(H\ge2,\ h=\lfloor H/2\rfloor\), the restricted hypotheses hold with \(CH/h\le3C\) and unchanged \(D\).
The criterion then charges every index above \(h\).
This is a new cutoff and gives no free interval of changes between \(h\) and \(H\).

For the last comparison restore the full list \(x_n=\widehat f(n)\).
The residual has coefficients \(-r\) through \(H\) and \(x-w\) thereafter.
A fixed real even smooth cutoff on \(-\sigma\) has bounded variation cost because the sampled symbol has absolute second differences summing to \(O(1/H)\).
The kernel is bounded by \(O(\min(H,1/(H\|x\|_{\mathbb T}^2)))\), hence has bounded integral even at \(H=1\).
After removing the constant, the discrepancy is confined to the terminal octave and its reflection, with \(\ell^p\) norm \(O(D)\), hence the same bound in \(\ell^{2p}\).
The measure for the high part represents the list **including its zeros through \(H\)**.
A uniform quadratic bound there suffices by the real even Fourier series and Cauchy–Schwarz.
With (3) this bounds the residual in \(X_{2p}\).

Subtracting the residual from \(f+\mathcal F(Jk)\) gives \(\mathcal F(J(k+e^0))\) at every frequency.
Thus (1) bounds \(\sum_n|k_n+e_n^0|\) in terms of \(p,C,D\), the two measure bounds and the cost bound.
The column estimate and choices within one give the forward comparison, and \(k=-e^0\) gives the reverse.
No agreement of \(k\) with any prefix was used.
For a unit mass at zero the octave norm is \(|I_T|^{1/p}\), confirming the stated limitation of interpolation alone.

### Source completeness and prior findings

I accept the stated prime-count and finite-group inputs at statement and application scope.
I checked the relevant original passages and found no outstanding source issue for v89.
This does not certify the complete external proofs, supply effective numerical thresholds, establish priority or constitute proof-assistant verification.

* The prime product agrees with [Wil74, (1.1), p. 353](../../literature/pdf/Wil74.pdf#page=1) and Theorem 1 at modulus one.
  The centered moment bound agrees with [Hoe63, (4.12)–(4.16), p. 22](../literature/Hoe63/Yin_U001.md#independent-sum) at width \(2h\).
  [ABS15, arXiv v5, (23), p. 11](https://arxiv.org/pdf/1210.0741#page=11) gives the comparison by monomials against a product Poisson kernel.
  [C147 v212, (5)](../../claims/Yin_C_G0147_v212.md#rough) uses the same Hölder exponent.
  [LR17b, Theorem 5](../literature/LR17b/Yin_U001.md#lr17b-u001) concerns a different normalization.
  The finite matrix bound above uses neither a maximal theorem nor an infinite product at exponent \(1/2\).
* The graph and minimizer arguments agree with [Tao08, arXiv v3, pp. 13–16](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13), Lemma 5.1 and the proof of Theorem 5.2 with both sets equal, and [Pet12, arXiv v3, Proposition 2.1, pp. 5–6](https://arxiv.org/pdf/1101.3507#page=5) with second set \(A\).
  The current v208 includes these attributions.
  The private-witness extraction and prime covering in [C147 v209](../../claims/Yin_C_G0147_v209.md#witnesses) are adapted locally.
  Its signed-binomial bound is never assumed for an input with an additional sequence error.
* I checked the [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) and the four statements on pp. 27, 22, 15 and 12 of arXiv v5.
  After forming my findings I compared [R1516](Yin_R_G1516_v1.md#finding) and [R1517](Yin_R_G1517_v1.md#finding) and checked the specific source issues against pp. 25–37.
  At equal scale and accuracy the disjoint increments have total Fourier mass fraction at most one, so their squares sum to at most one and there are \(O(\delta^{-1})\) steps.
  The dilation cost uses the dimension before dilation.
  In (8.5) using the upper growth bound \(K^{2r_{i+1}}\) in the choice of \(m_i\) gives the required lower size of \(m_i\) without presuming equality of growth ratios.
  The final \(m\asymp sr\log(2K)\) in Sanders's notation makes even \(K^{6(m^2+1)r}\) cost \(\exp(O(m^3/s))\), by [Pet12, Theorem 1.2, p. 2](https://arxiv.org/pdf/1101.3507#page=2).
  The spectrum threshold needed on p. 35 uses \(m_G(lX)\) in place of the printed \(m_G((l+1)X)\) on p. 34.
  Lemma 5.4 then uses \((l-1)X,X\) with growth at most \(3/2\), the first width \(\sqrt{3\epsilon}/2<1/(512d)\) suffices in (8.6), and Parseval gives the complement bound with \(k\) of order \(d^3\log(2d)\).
  The averaging uses \(J+1\) scales.
  The translated \(S\) on p. 29 need not lie inside the smaller Bohr set.
  The restriction step on p. 37 uses only \(\mu(S)>0\) because \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\).
  The inclusion in \((2r+2)(A-A)\subseteq4r(A-A)\) and growth bound \(K^{8r+1}\) suffice for (8.1).
  These points preserve the quoted estimates, with no invocation of Sanders's Lemma 10.2.
* I compared the corresponding bindings in R1636 and the relevant passages or bindings in [R1383](Yin_R_G1383_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1552](Yin_R_G1552_v1.md#finding) and [R1569](Yin_R_G1569_v1.md#finding).
  They agree with the uses below.
  No prior verdict is extended to v89.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v89 Stability and extensions](../../claims/Yin_C_G0917_v89.md#statement) | Whole fixed statement, (1)–(4), signed data, all parameter ranges, family quantifiers and limitations. |
| [Finding](#finding) | [C917 v89 Fourier conventions](../../claims/Yin_C_G0917_v89.md#conventions) | Probability circle, zero mean, reflection, square norm, logarithm and both cyclotomic directions. |
| [Finding](#finding) | [C917 v89 Fourier list norm](../../claims/Yin_C_G0917_v89.md#norm) | Definition and positivity, mass removal, dilation, projection and complex pairing (5). |
| [Finding](#finding) | [C917 v89 Private witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Complete proof of (6), differentiation, odd prime powers, all signed sums, both test norms and polynomial specialization. |
| [Finding](#finding) | [C917 v89 Stability proof](../../claims/Yin_C_G0917_v89.md#stability) | All of (1), (7)–(8), both prime cutoffs, every frequency, large errors, convolution power, density and gap substitution including \(q=2\). |
| [Finding](#finding) | [C917 v89 Perturbed extension](../../claims/Yin_C_G0917_v89.md#perturbation) | Entire deduction of (9) and (3), prefix hypotheses, target-dependent choices, octave loss, exponents, uniform majorant and rank summation. |
| [Finding](#finding) | [C917 v89 Zero extension criteria](../../claims/Yin_C_G0917_v89.md#equivalence) | Both implications for each norm, (4), infima, exact normalizations in (10)–(11) and the shorter charged cutoff. |
| [Finding](#finding) | [C917 v89 Boundary correction](../../claims/Yin_C_G0917_v89.md#correction) | All hypotheses, low and high measure representations, terminal octave, both directions, all coefficients of the correction and point mass example. |
| [Finding](#finding) | [C917 v88 Unperturbed estimates](../../claims/Yin_C_G0917_v88.md#statement) | (2)–(3), both quantitative losses and scope of the quadratic bound at one cutoff. |
| [Finding](#finding) | [C917 v88 Prefix notation](../../claims/Yin_C_G0917_v88.md#notation) | Positive indices, operators, real octave endpoints, weights and integer zero extension. |
| [Finding](#finding) | [C917 v88 Harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Prime estimates with extra primes and complete proof of (5), including caps and conditional probabilities. |
| [Finding](#finding) | [C917 v88 Cyclic group](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough expansion, admissible targets, congruences, exact orders and all multiplicities in (6)–(8). |
| [Finding](#finding) | [C917 v88 Conditioning](../../claims/Yin_C_G0917_v88.md#conditioning) | Initial change, coupling, character projection, strip weights and conclusion of (6) for \(0<\alpha<1\). |
| [Finding](#finding) | [C917 v88 Restricted rows](../../claims/Yin_C_G0917_v88.md#rows) | Full weighted estimate (9) for both kernel bounds with arbitrary deletions, moment and size dependence. |
| [Finding](#finding) | [C917 v88 Target separation](../../claims/Yin_C_G0917_v88.md#simultaneous) | Distinct smooth parts, disjoint reduced inputs and derivation of (10) through its prefix restriction. |
| [Finding](#finding) | [C917 v88 Tail recovery](../../claims/Yin_C_G0917_v88.md#tail) | Target set, two-factor prefix, columns, exponential refinement, dyadic quadratic loss and all ranks in (2)–(3). |
| [Finding](#finding) | [C147 v130 Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed products, radial logarithm, (2), signs and inversion only. |
| [Finding](#finding) | [C147 v208 Circle gap](../../claims/Yin_C_G0147_v208.md#statement) | Exact thresholds, large-set size, quantitative (2) and quadratic criterion. |
| [Finding](#finding) | [C147 v208 Energy extraction](../../claims/Yin_C_G0147_v208.md#energy) | Dual pairing, ordered energy, walks, minimal growth and doubling exponent. |
| [Finding](#finding) | [C147 v208 Transfer](../../claims/Yin_C_G0147_v208.md#transfer) | Fejér multiplier, prime sampling, algebra norm, mean and separation. |
| [Finding](#finding) | [C147 v208 Smoothing](../../claims/Yin_C_G0147_v208.md#regularity) | Two propositions, oscillation, high set, covering and all logarithmic powers. |
| [Finding](#finding) | [C147 v209 Size estimates](../../claims/Yin_C_G0147_v209.md#sizes) | Inverse absorption and split column bounds as adapted in v89. |
| [Finding](#finding) | [C147 v209 Witness method](../../claims/Yin_C_G0147_v209.md#witnesses) | Projection and polynomial extraction only, with the new test verified in v89. |
| [Finding](#finding) | [C147 v209 Prime covering](../../claims/Yin_C_G0147_v209.md#sieve) | Harmonic cancellation, full powers and maximal coprime covering only. |
| [Finding](#finding) | [C909 v7 Divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients) | Exact definitions of \(J\) and \(K\) and prefix applicability. |
| [Finding](#finding) | [C909 v7 Convolution](../../claims/Yin_C_G0909_v7.md#integers) | Direct Hölder proof in (10) and the Mor20 attribution with the kernel and exponents of v89. |
| [Finding](#finding) | [C917 v25 Cutoff](../../claims/Yin_C_G0917_v25.md#interpolation) | Uniform kernel bound following (7) for a fixed smooth symbol. |
| [Finding](#finding) | [C917 v26 Lifts](../../claims/Yin_C_G0917_v26.md#primes) | Uniform lifting and rotation averaging for finite real even measures. |
| [Finding](#finding) | [C917 v33 Divisor bound](../../claims/Yin_C_G0917_v33.md#extension) | Prime-power proof of the divisor estimate in (7) only. |
| [Finding](#finding) | [C917 v46 Column products](../../claims/Yin_C_G0917_v46.md#signs) | Integer case of (5) and conversion to positive-list normalization. |
| [Finding](#finding) | [C147 v134 Prime summation](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation in (3) and the sharper difference required in v88. |
| [Finding](#finding) | [C147 v212 Torus comparison](../../claims/Yin_C_G0147_v212.md#rough) | Finite monomials and Hölder exponents in (5) only. |
| [Finding](#finding) | [Ked07 Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, modulus one and exponent three. |
| [Finding](#finding) | [Wil74 Prime product](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one, product order and attribution. |
| [Finding](#finding) | [Hoe63 Centered moment](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric width in (4.12)–(4.16) for the local proof of v88 (9). |
| [Finding](#finding) | [LR17b Matrix comparison](../literature/LR17b/Yin_U001.md#lr17b-u001) | Exponent-one normalization compared with v88 (9) only. |
| [Finding](#finding) | [San20 Fourier algebra](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Finite probability normalization and sum over characters. |
| [Finding](#finding) | [San20 Finite regularity](../literature/San20/Yin_U001.md#local-regularity) | arXiv v5 Propositions 8.1 and 7.1, Lemmas 4.2 and 3.8, hypotheses, parameters and selected source issues as specified above. |
