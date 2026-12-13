---
author: Yin
---

# Independent review of primitive multiplicities and trace divergence in C0917 v103

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [v103](../../claims/Yin_C_G0917_v103.md#statement) at its stated scope.**
I found no mathematical gap, incorrect quantitative loss or unresolved source premise.
This covers (1)–(8), the examples, both arithmetic specializations, the choice of cutoff under degree preservation and the conditional sufficiency assertion.
The argument gives necessary divergence along the specified sequences.
It leaves open the construction of corrections with bounded cost and both alternatives of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

At 2026-12-13T07:17 UTC I made this review as a separate Codex agent for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and assignment without proposer discussion, defense or a prior verdict on it.
I formed my findings from the proofs, the necessary mathematical inputs and the external estimates before consulting the earlier project findings discussed below.
The candidate itself identifies v96 as adopted.
I reconstructed the proofs needed from v101 and v102 directly, without relying on any verdict on either.
The inspected inputs are the following complete working texts of `Yin_C_G0917`.

| Version | Lines | SHA-256 |
| --- | ---: | --- |
| [v103](../../claims/Yin_C_G0917_v103.md#statement) | 1–299 | 404FBF1A98A390DB3B128B2191A4EE1BBA81559F2815FD3527DB1FC35606784D |
| [v101](../../claims/Yin_C_G0917_v101.md#statement) | 1–316 | 31BE2E29866882E95C799F71DFB94EB89320BD388712F243A72143BB1B384FC1 |
| [v102](../../claims/Yin_C_G0917_v102.md#statement) | 1–284 | EC65B340FAC3B9BF7428953A76505BB3627C954634FA7CDA90D27A0792AD0231 |

### The finite problem and its dependencies

The first application of Parseval uses v101's \(O_C(R^{-1/2})\) octave estimate to control high frequencies.
The additive version and (7)–(8) also need the quadratic prefix of v102.
In v102 only the first-moment version of the stopping estimate is available until the prefix has been recovered.
The resulting order of inference is acyclic.
Neither input uses the primitive degree bound.

#### The estimates from v88

I checked [v88](../../claims/Yin_C_G0917_v88.md#statement) at (2), (3), (5)–(10) and the two examples.
For the [divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients) the coefficient at dilation \(l\) in the inverse composition is \(l^{-1}\sum_{h\mid l}\mu_{\rm M}(h)\).
Removing only the primes of \(\mathcal P\) thus leaves the rough divisors in \(z\).
All inversions are finite at each index.

* In v88 (5), \(D=0\) is immediate and \(D>B^{1/4}/2\) is covered by \(B^{-1/8}D^2\) at one.
  Otherwise factor each integer through \(B^{1/4}\) into its excluded prime part, a square and an eligible squarefree part.
  Summing reciprocals gives \(Z\gg\log B/(\log(2Y)+\log(2+D))\).
  Conditional on any previous tests, deleting the next prime \(p\) from a continuation containing it gives an admissible continuation of \(p\) times the original mass.
  Inclusion thus has probability at most \(1/(p+1)\).
  Below the cap, congruence precludes any decrease in absolute value.
  Above it, oddness gives magnitude at least \((p+1)/2\), and \((1-1/p)(p+1)^2\ge p^2\) suffices on the omission branch.
  The initial capped square is \(D^2\), including when no prime is eligible and the terminal cap applies immediately.
  Attaching a prime in \((\sqrt B,B^{3/4}]\) to each small terminal value preserves the lower bound and has unique inverse.
  These primes have reciprocal sum \(\log(3/2)+o(1)\) before the additional exclusions, which cost at most \(Y/\sqrt B\).
  For \(|D_m|>\sqrt B/2\), the penalty \(B^{-1/8}D_m^2>B^{7/8}/4\) covers the terminal cap.
  Thus the two sums cover \(\gg ZD^2\), enough since \(D\ge1\) and \(\log(2+D)\ll D\).

* On the uniform group of order \(v\), the multiples of \(m\mid v\) give coefficient \(\mathbf1_{k\mid m}/m\) at each character of order \(k\).
  For \((a,k)=1\), put \(d=(a,l)\) for \(l\mid av/k\).
  Then \(s=a/d,\ m=kl/d\) yield \(s\mid a,\ k\mid m\mid v,\ (s,m)=1\), with inverse \(l=am/(ks)\).
  This gives \(w_a(k)=(a/k)z_{aN/k}\).
  Removing the part of \(a\) supported on the primes of \(k\) leaves \(w_a(k)\) unchanged.
  For the coprime part \(a'\), extending the reciprocal sum over the removed part to infinity costs \(k/\varphi(k)\).
  The resulting weight in (8) is \((\varphi(k)/a')(k/\varphi(k))(a'/k)^2=a'/k\).

* The change from the ordinary mean \(z_N\) to the mean on units \(e_N^0\) vanishes for \(v=1\).
  Indeed each indicator of multiples of \(m\) has mean \(1/m\), while on units only \(m=1\) contributes.
  At \(P_0=Y^{8/\alpha}\), the expected absolute difference from an independent copy is at most twice the variance by integrality.
  Conditioning costs at most \(\prod_{p\mid v,\,p\le P_0}(1-1/p)^{-1}\ll_\alpha\log(2Y)\).
  At \(P\) keep the prime-power components through \(P\) and resample the rest.
  Conditioning the original point on avoidance through \(P^2\) gives the copy exactly the law conditioned through \(P\).
  Removing the event costs \(O(\log P)\).
  The integer differences of \(W_a\) satisfy the congruence of (5) because the new terms for \(ap\) are multiples of \(p\).
  Apply (5) before averaging with \(B=P^\alpha\).
  The squared difference averages to twice the energy of orders having a prime above \(P\), by conditional independence and finite orthogonality.
  These permit \(a\le B<k^\alpha\).
  The large strips are disjoint, the other weights sum to at most \(\sum_{i\ge0}Y^{-2^i}\), and \(\log P/\log B=1/\alpha\).
  This proves (6) with only the stated logarithm.
  Each index \(m=aN/k\) is at most \(H\) since \(k>Y\) and \(N/H\le Y^{1-\alpha}\).

* For (9) fix the rough part and conjugate by the square root of the index.
  The absolute majorant has entries \(d_b(l)/\sqrt l\), even after arbitrary restrictions.
  Its transpose is multiplication by \(V_b\) on the finite prime torus followed by projection onto nonnegative exponents, since exactly the monomials \(u=dl\) contribute at \(d\).
  Hölder and the supremum bound on \(s\) monomials cost \(s^{1/(2s_0)}\).
  The independent centered log factors are bounded by \(7/\sqrt p\) for \(b=1,2\).
  Endpoint interpolation gives \(\log\|V_b\|_{2s_0}\le49s_0\sum_{p\in\mathcal P}1/p\).
  With \(L_0=1+\log\log(3Y)\), taking \(s_0=\max(2,\sqrt{\log(3s)/L_0})\) yields log loss \(O(\sqrt{L_0\log(3s)}+L_0)\), uniform over the allowed extra primes.
  Squaring and summing over rough parts preserves the operator bound.

* At most one extra prime per pair separates the smooth parts.
  The reduced fractions distinguish the tests for each \(N\), and the unchanged smooth parts distinguish different \(N\).
  Multiplication by \(N/H\) leaves \(m/H\), so (9) on the prefix gives (10).
  For \(s\) outputs in \((RH,2RH]\), the targets \(N/l>H\) number at most \(2Rs\) and \(l\le2R\).
  With \(Y\) a sufficiently large constant times \((2Rs)^2\) and \(\alpha=1/2\), the part through \(H\) has at most \(\tau(l)\) factorizations per multiplier, costing \(\mathcal B\sqrt{C/R}\) by (9).
  Each remaining column from \(m>H\) costs \(O(\sqrt{m/(RH)})\ll(m/H)/\sqrt R\), also for \(m>RH\).
  Here \(e_m^0=0\), so (10) costs \(O(C\log(2Y)\mathcal B^2/\sqrt R)\) in total.
  The log loss is \(o(\log(3Rs))\) as \(Rs\to\infty\), giving v88 (2).
  Testing the \(j\) largest outputs bounds the \(j\)-th by \(O_\xi((\sqrt C+C)(Rj)^{-1/2+\xi})\).
  Summing fourth powers with \(0<\xi<1/4\) over ranks and dyadic octaves gives the uniform fourth moment needed below.

#### The restricted matrix and stopping argument of v101

In (3), taking absolute majorants before restricting rows permits the fixed small primes and the extra primes to act on the input first.
For \(\lambda\le1/8\) the small-prime ratios are at most \(e^{1/100}2^{-3/8}<1\).
The extra ratios sum to at most \(t^{L'-B/4}\) for large \(t\), bounding the product of \((1-a_\ell)^{-2}\).
On the remaining primes \(a_\ell\le e^{B+1/100}/\sqrt\ell\).
Subtracting the prime reciprocal sums gives (4) from \(\log(Bu)+O(1)\), or from \(\log t<u\log2\) if the lower endpoint is below two.

For each fixed outside part the row Gram entry at valuation distance \(j\) is bounded locally by
\((j+1)a_\ell^j\sum_{h\ge0}(h+1)^2a_\ell^{2h}\le(2a_\ell)^j(1+O(a_\ell^2))\).
The sum extends the range of common inputs.
With \(r=2a_\ell\), the equal and opposite parity blocks have row and column sums at most \((1+r^2)/(1-r^2)\) and \(2r/(1-r^2)\), respectively.
Applying the bounds in successive coordinates and using class norms preserves squared mass and leaves at most \(t^L\) classes.
The products of the scalar losses cost \(\exp(O_B(\log(2u)))\).
The dyadic majorants \(q_\ell=C_B X^{-1/2}<1\) can be chosen after removing a fixed initial interval, with \(\sum q_\ell^2\ll_B\log(2u)\).

For two fibers the variable part under simultaneous sorting is proportional to the product of their differences, with coefficient proportional to \(1-q_\ell\) or \(1-q_\ell^2\).
In the two-coordinate sort the interactions with \(00,11\) are invariant because the weights agree.
Every change strictly decreases the coefficient-weighted sum of ranks on a finite permutation set.
The resulting support is closed under deletions and the indicated replacements.
Deletion bounds its members' sizes by \(L\log t/\log2\).
The early primes cost \(O_B(\sum_X X^{-1/4})=O_B(1)\).
If \(t^{1/u}\le2(\log t)^{16}\), then \(s=\log t/u\) satisfies \(s\le\log2+16\log u+16\log s\), giving \(s\ll\log(2u)\).
Otherwise \(X>(\log t)^{16}\) and \(\lfloor X^{1/4}\rfloor/h_X\ge X^{1/8}\) for \(h_X>0\) by the deletion bound.
After deleting the early primes, replacements in each band give independent choices, so \(\sum_X h_X\log X\le8L\log t\).
Since \(\log X\ge(\log t)/(2u)\), this case gives \(\sum h_X\le16Lu\).
Thus the Schur weights \(1,\sqrt u\,q_\ell\) cost \(O_B(1)+\sqrt u\sum q_\ell^2+O_L(u\log(2u))/\sqrt u\) in the logarithm.
Symmetry gives the form bound and the Gram square root gives (3), uniformly even for growing \(u\).

For (5), \(Y=t^B\) with \(B\ge\max(2F,2)\) suffices for the v88 simultaneous test at \(\alpha=1/2\).
Its loss and the restricted square norm of \(z\) through \(H\) are \(t^{o(1)}\) since \(F,B\) are fixed.
The occupied weight is at most \(W\) by integrality, so discrepancy and Cauchy–Schwarz give \(W\le t^{o(1)}(1+\sqrt W)\).
Solving this inequality and using discrepancy again proves (5), including targets beyond \(H\).

For (7) only (5) is assumed.
The test set of divisors \(n/l\) with \(l\le t^\delta\) has size at most \(t^{L+\delta}\).
With \(F=L+\delta+1\), the choice \(B>8F+4\) covers \(L'=2F\) in (3).
The threshold increments sum to \(\delta\), so an unstopped multiplier is at most \(t^\delta\).
The inequality \(w_t(n)/l\le e^2(n/l)/H\) follows from \(n\le Ht\).
At most \(t^\delta\) such multipliers per input give (8).
A first stop fixes the product \(h\) independently of all later primes.
Summing the latter cancels their inverse exactly, leaving \(K_Py\) in (9).
For \(k=hj\) each squarefree inverse term costs \(1/k\) before conjugation and \(k^{-1/2+1/\log t}\) after it, with at most \(\tau(k)\) choices.
All inputs are in \(\mathcal D_{\delta/2}(S)\).
The initial band costs (3) at \(u=2\).
For \(i\ge1\) the preceding product is at most \(t^{b_{i-1}}\), so \(l_i>t^{d_i}\).
Its prime factors are at most \(t^{2^{-i}}\), forcing \(\Omega(k)>2^i d_i\), and every prime dividing \(k\) is above \(t^{2^{-i-1}}\).
Thus the log norm is bounded by \(O_{L,B}(2^{i/2}(i+1))-2^i\delta/(200i(i+1))\).
The norms sum uniformly.
Pairing with the output costs \(t^{\delta-\rho+o(1)}\) on the unstopped part, and absorbing half the squared output norm proves (7).

The fourth moment gives \(|S_t|\ll_C t^8\).
With \(\rho=1,\delta=1/2\) the stopping inputs are at most \(Ht^{-1/8}\).
For fixed \(m\), sum \(w_{t_j}(m)/(m/H)=\exp(-2\log(H/m)/\log t_j)\) backwards from the last \(j\) with \(m\le Ht_j^{-b}\), if any.
Halving \(\log t_j\) at each step bounds this sum by \(\sum_{h\ge0}e^{-2b2^h}\).
This proves (10) and sums (7) to (11).
Adjacent amplitude bands share a boundary value, assigned only to the smaller-amplitude band.
Apart from \(O_C(1)\) large entries, any remaining nonzero entry on the octave has \(t<(2R)^8\) and magnitude \(>(2R)^{-16}\), giving \(O_C((2R)^{64})\) entries by the fourth moment.
Squaring v88 (2) costs \(R^{-1+130\xi}\), since \(2(1+64)=130\).
The choices \(1/260\) and \(\epsilon/130\) give both asserted powers, and the former sums over dyadic \(R\).
The zero-energy case follows by triangular inversion.

#### Recovery from the additive error in v102

For (3)–(4) the extensions of \(x,r\) are used separately, and \(z=z^x+z^r\) is needed only through \(H\).
Hölder with weights \(1/l\) costs the smooth reciprocal sum to power \(p-2\), bounded by \(O_p((\log(2Y))^{p-2})\) including the extra primes.
Converting to \(g_n=(n/H)^{(\gamma-1)/2}|r_n|^{p/2}\) leaves \(l^{(\gamma-1)/2}\le1\) inside the square and \(\sum(n/H)|g_n|^2\le D^p\).
Thus v88 (9) applies with \(b=1\) in both cases.

Choose \(0<\alpha<(1-\gamma)/(p-1-\gamma)\).
Then \(\kappa>0\) in (5).
Take \(B\ge2F,\ B(1-\alpha)\ge1,\ B\kappa>F+2\), enlarging it for any stopping requirement.
In (6) the \(x\)-cost sums once by separation.
For one target and \(K<k\le2K\), the count \(O(K^{1+\alpha})\) and weight \(m/H\le tK^{\alpha-1}\) give the exponent
\[
 (1+\alpha)(1-2/p)+(\alpha-1)(1-2\gamma/p)=-\kappa .
\]
The single-part estimate (4) contributes \(\mathcal B(1,Y)^{4/p}\) and the stated log power.
After the geometric sum, the outside logarithm and all targets, the error is at most \(t^{F+1-B\kappa+o(1)}\).
On occupied indices \(m/H\le(m/H)^\gamma\) since \(m\le H\).
The two Hölder costs are \(W^{1/2}\) and \(W^{1-1/p}\) times subpower factors.
For \(W\ge1\) division by the latter power of \(W\) leaves only a fixed \(p\)-th power loss.
This proves (8) even with zero entries or empty tests and establishes v101 (5) before any use of its quadratic conclusion.

In (9), if \(|x_n|<|y_n|/2\), then \(|y_n|^2\le4|r_n|^2\) and \(|r_n|>h/2\).
Thus a fixed large-amplitude range has bounded energy.
At small indices the error is \(O_p(D^p t^{2(p-2)-B_0(1-\gamma)})\), summable by the choice of \(B_0\), and the \(x\)-charges are disjoint.
The remaining class count is bounded by \(4Ct^{4+B_0}+2^pD^pt^{2p+B_0\gamma}\).
Fix \(L\) accordingly.
Applying v101 (7) with \(\rho=1,\delta=1/2\) costs \(t^{-1/2+o(1)}\) in addition to the divisor energy on \(\mathcal U_t(1/4)\).

In the octave ending at \(H/U\), each original \(n\) supplies at most \(2U\) divisors.
Hölder on those divisors costs \(O_p(D^2 t^{L(1-2/p)}U^{-2(1-\gamma)/p})\).
Starting at \(U=t^A\) therefore gives \(B_t(A)\le2X_t+O(t^{-1})\) with the stated strict inequality on \(A\).
For \(a\ge1/4\) the large entries cost \(4X_t+O_p(D^pt^{-3(1-\gamma)/16})\) since \(\rho_1=(1-\gamma)/(16p)\).
Above \(Ht^{-A}\) the remaining divisors number at most \(t^{L+A+1}\) throughout the recursion.
Stopping with \(\delta=\rho_1/2\) increases \(a\) by at least \(\rho_1/4\) and costs \(t^{-\rho_1/2+o(1)}\).
Divisibility refers back to the original class, so the size exponent stays fixed.
At most \(\lceil4(A-1/4)/\rho_1\rceil\) iterations suffice and \(\varepsilon_0=\rho_1/4\) works.
On \(S_t\) one loses at most \(e^{2B_0}\) on returning to \(n/H\).
Equation (10) of v101 sums \(X_t\) with \(b=1/4\).
This gives the prefix and only now the tail in v102 (2).
No constant here is required to remain bounded as \(\gamma\uparrow1\) or \(p\) varies.

I also checked the comparisons.
The [v89 octave assumption](../../claims/Yin_C_G0917_v89.md#statement) costs \(D_0^p/(1-2^{-\gamma})\) for \(0<\gamma<1\).
In [v89 (10)–(11)](../../claims/Yin_C_G0917_v89.md#equivalence) the real function satisfies \(\|\mathcal F(w)\|_1\le\|\mathcal F(w)\|_2=\sqrt2\|w\|_2\) on the probability circle.
Other extensions retain their own assumptions.
In the v102 example with \(H=D_0^2\), grouping \(k=\lceil p\rceil\) divisors by their lcm costs at most \(\tau(m)^k\) per \(m\le(2L)^k\).
The [elementary prime-power bound](../../claims/Yin_C_G0917_v33.md#extension) with exponent \(\xi/k^2\) gives \(\sum\tau(m)^k/m\ll_{k,\xi}L^\xi\) in this range.
The dyadic weighted \(p\)-th powers cost \(O(L^{2-p+\xi})\), with summable roots for \(0<\xi<p-2\).
The lower count of \(H/(2[i,j])\) multiples and \(n^{-2}\ge1/(4H^2)\) give \(1/(8H)\) times the gcd sum.
Using \(\lfloor D_0/d\rfloor\ge D_0/(2d)\) and summing \(\sum_{d\mid n}\varphi(d)=n\) after division by \(n^2\) gives the lower bound
\[
 \frac1{32}\sum_{d\le D_0}\frac{\varphi(d)}{d^2}
 \ge\frac1{32\zeta(2)}\sum_{n\le D_0}\frac1n .
\]
Thus \(\gamma=1\) fails for the tail and consequently for the prefix.

### Primitive degree, overlaps and Fourier normalization in v103

Factoring each \(1-z^i\) by exact order gives the multiplicity \(m_d\) with the sign at order one absorbed in \(1-z\).
Orders have disjoint root sets, so the two reduced degrees add to \(A\).
Integrality gives \(A\le M\) and \(\sum_{q\in\mathcal E}\varphi(q)\le M\).
Summing the inverse \(n\)-th powers of all \(i\)-th roots of unity gives \(i\mathbf1_{i\mid n}\), hence \(T_n=ny_n\).
Distinct reduced fractions, including zero at order one, are distinct characters on any common period, giving mean square \(M\).
If \(M=0\) this already gives the conclusions.

I checked Koukoulopoulos, Maynard and Yang, KMY25, arXiv:2404.14628v2, against the [PDF](https://arxiv.org/pdf/2404.14628v2) and the [HTML formulas](https://arxiv.org/html/2404.14628v2).
I accept the following established estimates at the cited statement and application scope.

* On [p. 3, (2.1)–(2.2)](https://arxiv.org/pdf/2404.14628v2#page=3), \(\psi(q)=q/N\) on the support gives exactly the chosen radius.
  Since \(N\ge2H\), intervals at a common denominator have no overlapping interiors.
  At \(q=1\) the two endpoint pieces form one circle arc up to a null set.
  Thus \(\nu(A_q)=2\mu_q\) and \(\Psi(H)=2\sum\mu_q\le2M/N\).
  The zero weights off the support disappear and setting \(\psi=1/2\) above \(H\) meets the divergence convention.
  For \(H=1\) the off-diagonal sum is empty.

* In [p. 7, (5.1)–(5.2) and Lemma 5.1](https://arxiv.org/pdf/2404.14628v2#page=7), \(D=[q,r]/N\) and only primes dividing \(qr/(q,r)^2\) enter.
  For \(q\ne r\) spacing excludes intersection even at \(D=1/2\) for open arcs.
  For \(1/2\le D<1\), \(t=1\) gives \(\omega_t=0\) and bounded \(\log(4D)/D\).
  For \(D\ge1\), [Lemma 5.2, p. 9](https://arxiv.org/pdf/2404.14628v2#page=9) bounds the intersection by an absolute constant times the product of lengths times \(e^{L_D}\le e^{2L_D}\).
  The product of event lengths costs \(4\mu_q\mu_r\), absorbed in (3).
  This uses no prime cutoff below one.

* [Proposition 7.2, p. 10](https://arxiv.org/pdf/2404.14628v2#page=10) uses the single weights \(\varphi(q)\psi(q)/q=\mu_q\), nonnegative \(\psi\), \(0<\varepsilon<1\), \(C_1\ge1\) and \(y_0,t,s\ge1\).
  The finite estimate is uniform and requires no lower bound on \(\Psi(H)\).
  I also checked the exponent conversion in §9, since simply increasing \(\varepsilon\) in a bound for small \(\Psi(H)/y_0\) could lose uniformity.
  Write \(S=\Psi(H)/2\) and \(E\) for the selected pair mass.
  The [quality identity on p. 16](https://arxiv.org/pdf/2404.14628v2#page=16) and [(9.11) on p. 19](https://arxiv.org/pdf/2404.14628v2#page=19) with graph parameter \(C=8\) give \(E^{2+\tau}\ll y_0^2 e^{-8t/s} S^{2+2\tau}\) for fixed small positive \(\tau\) in the large \(t/s\) case.
  Multiplying by \(E^{2-\tau}\le S^{4-2\tau}\) and taking fourth roots gives precisely \(y_0^{1/2}e^{-2t/s} S^{3/2}\) up to a constant.
  For bounded \(t/s\) the trivial \(E\le S^2\) suffices here since \(S\le1/2\) and \(y_0\ge1\).
  This checks the actual parameters of (4) even at arbitrarily small positive mass.

On the band \(2^{j-1}\le D<2^j\), the sum removed in moving the cutoff to \(t=2^je^{k/4}\) is at most \(1+\log2+k/4\), including \(j=0\).
For \(L^*\ge k\) this leaves at least \(1/2\) for every integer \(k\ge3\).
Thus \(y_0=2^{j+1},s=2,\varepsilon=1/2,C_1=2\) cost \(O(2^{j/2}e^{-2^j e^{k/4}})\) by (2) and (4).
Factoring out \(e^{-e^{k/4}/2}\) leaves a summable majorant in \(j\).
Multiplication by \(e^{8(k+1)}\) still gives a summable series in \(k\).
The remaining bounded range costs at most a constant times \(S^2\le1/4\).
This proves (5) for ordered pairs.

Put \(x=M/N\).
Hölder on pair mass with exponents \(4,4/3\) takes the fourth root of (5) and leaves \((\sum\mu_q |m_q|^{4/3})^{3/2}\le x^{3/2}\).
The diagonal is \(2x\), and subtracting the squared mean costs at most \(4(A/N)^2\le4x^2\).
Consequently the centered norm squared is between \(x\) and \(3x\) as soon as the absolute error constant \(C_*\) in the off-diagonal bound satisfies \(C_*/\sqrt K+4/K\le1\) and \(N\ge K(H+M)\), \(K\ge2\).
This proves both directions of (6) for arbitrary signs with one absolute choice of \(K\).

At positive frequency \(n\), an arc centered at \(a/q\) contributes \(e^{-2\pi i na/q}\sin(2\pi n/N)/(\pi n)\).
Reality and removal of the constant give exactly
\[
 \left\|F_N-\int F_N\,d\nu\right\|_2^2
       =\frac{2}{\pi^2}\sum_{n\ge1}\sin^2(2\pi n/N)|y_n|^2 .
\]
This holds for real \(N\) and requires no averaging over a period of length \(N\).
Write \(U=N/H\).
The prefix costs \(O(CU^{-2})\).
The two dyadic sums cost \(O_C(U^{-2}\sum_{R\le U}R^{3/2}+\sum_{R>U}R^{-1/2})=O_C(U^{-1/2})\) by v101.
The lower bound of (6) at \(N=K(H+M)\) gives \((M/H)^2\ll_C1+M/H\), hence \(A\le M\ll_C H\).
Now \(N=K(H+M)+8RH\) satisfies \(8RH\le N\ll_C RH\).
On the entire octave \(0<2\pi n/N\le\pi/2\), so inversion loses at most \((N/(4RH))^2\) on squared sine weights.
The upper bound of (6) gives \(O(MN/(RH)^2)=O_C(R^{-1})\).
The additive version follows with the recovered prefix constant of v102.

For \(e_H=1\), the normalized prefix equals one and \(\sum_{d\mid H}\varphi(d)=H=A=M\).
There are between \(R/2\) and \(2R\) integers in \((R,2R]\), giving \(\sum_{R<k\le2R}k^{-2}\asymp R^{-1}\).
In the primorial example of v88 the absolute binomial charge divided by \(H\) is \(\prod_{p\le P}(1+1/p)\to\infty\), while the energy is bounded.
Indeed the formula at \(n=aH/b\) gives an upper bound for the normalized prefix of
\[
 (\varphi(H)/H)^2\prod_{p\le P}(1+p/(p-1)^2)
       \left(1+O\left(\sum_{p\le P}(\log p)/p\right)\right)=O(1).
\]
The real-list example in v88 has prefix energy \(N\) at \(H=N-1\) and omitted coefficient \(-\sqrt{\sum_{k\mid N,\,k>1}1/k}\) by removal of the inverse diagonal.
Here \(0<|e_1|<1\) eventually, so this example excludes a real-list extension of the tail estimate.

### The arithmetic conclusion

For the [v96 rank-one input](../../claims/Yin_C_G0917_v96.md#ranks) I checked the actual hypotheses and the inference from its boundary and contact estimates.
All powers have center value one.
Writing \(u\) for the boundary log modulus, reflection gives \(-2\widehat u(n)\) from the reflected bases and the exterior difference adds \(w(\beta^n-\bar\beta^{-n})/n\) for each signed weight \(w\).
The real even measure \(-2u\,d\nu\) works at every horizon if the norms stay bounded along a subsequence.
The [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) have main signs \(\pm1/b\) with unweighted depth at most \(M_0\), conjugation symmetry and the stipulated common powering before cancellation.
Additional depth is \(\sum_i m(P_i)\to0\) without the weights.
Eventually \(b\ge b_0,\log b>A_{\rm v95}\) and the small-depth threshold holds.
At each such input the shortened horizons tend to infinity, forcing finite absolute Euler mass.
An absolutely summable integral list has finite support, so the logarithmic derivative of its binomial product can have poles only at roots of unity, contradicting the surviving residue.
Hence \(\|u\|_1\to\infty\).

I checked the reciprocal loss in [v96 (6)](../../claims/Yin_C_G0917_v96.md#contact).
At contact order \(N\), [v94](../../claims/Yin_C_G0917_v94.md#discrepancy) charges the sum \(L\) of unweighted measures for distinct interior depths and \(5\log(1+V/N)\) for the logarithmic derivative.
The second moment is bounded by \(2N^2\int_0^1\log(1/r)r^{N-1}\,dr=2\).
The Green terms for the reflected logarithm cost the weighted measure \(M_1\).
Thus the [last-row bound](../../claims/Yin_C_G0917_v94.md#row) for either orientation is
\(\tfrac12\log2+\sqrt2+M_1+4(j-1)(1+L+5\log(1+V/N))/N\).
Combining equal irreducibles leaves disjoint sides with \(V'\le V,\ M'_1\le M_1\) and nonnegative log resultants.
At \(j=\max(1,\lceil V\rceil)\) the [v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) retains at least half the mean log Euclidean norm, itself at least \((\|u\|_1+M'_1)/2\).
Subtracting the appropriate denominator mean in each orientation and averaging gives \((\|u\|_1-M'_1)/4\).
Since \(j-1\le V\), the resulting constants are exactly \(2\log2+4\sqrt2+5M_1\) and \(16V/N\) times the parenthesis.
Thus bounded \(L,M_1\) and divergence force \(n_1=o(V)\) upon setting \(N=n_1\).

If (7) fails, the nonnegative infima are bounded on a subsequence and a cutoff within one in value exists at each input.
Successive removal of the integral binomials fixes the negative of the next residual coefficient as its exponent, uniquely and integrally even with negative powers.
Taking the negative formal log therefore gives \(\ell_n=(Je^0)_n\) for \(n\le H\).
Assigning each real coefficient to the cheaper term gives both v102 budgets, with \(C\) and \(D^p\) each bounded by the same objective bound.
The prefix and then (1) give \(A=O(H)\) uniformly.

The inverse product through \(H\) cancels precisely the first \(H\) exponents.
In reduced coordinates it adds \(|m_d|\) integral factors of weight \(-\operatorname{sgn}m_d\) at each occupied order, each of measure zero.
Inversion of integral series with constant term one preserves integrality.
The original exterior lists are untouched, and the added logarithmic derivatives have only torsion poles.
Thus the combined nontorsion residue survives, even with arbitrarily many added factors.
The actual presented degree is \(V_*=V+A\le(\eta^{-1}+O(1))H\).
The first remaining index exists and is \(>H\), incompatible with \(o(V_*)\).
Only rank one of each corrected input is used.
Both individual sums dominate the minimum pointwise, and \(X=Y=1\) with one weight-one factor meets the same assumptions for arbitrary \(b\to\infty\) under the stated residue condition.

### Full powers and the reflected trace

For \(a=2^k\), the reversed characteristic polynomials of the integral companion matrix powered to \(a,2a\) give \(F_a,F_{2a}\), retaining all multiplicities.
In [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) the modulus is \(2^{k+1}\).
The [closed-walk proof](../../claims/Yin_C_G0345_v206.md#congruence) gives this for each exterior-power trace, since walks of length \(2^{k+1}\) outside the repetitions have full orbit.
Dividing by a series of constant one preserves the congruence in either orientation.
For \(1+2^{k+1}W\), \(W\in z\mathbb Z[[z]]\), the multiplier of \(W^l\) in the \(a\)-th root has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At odd primes coefficient recursion divides by a unit.
This checks the [integral root test](../../claims/Yin_C_G0858_v4.md#root-test) for both the quotient and its reciprocal without any degree assumption.

Both degrees are \(d\) since all bases are nonzero.
The measures \(2a\mu,a\mu\) count the full lists, the common power is two, and a quotient supported on torsion with constant one would have mean log modulus zero.
Thus the residue survives taking the root and \(V=2d/a\), also for collisions.
The coefficient of the negative log is \((t_{2an}-t_{an})/(an)\).
Reflection commutes with powering and conjugation, giving the real \(x_n,r_n\) in (8) with precisely this sum.
If \(H\ge c d/a\), take \(\eta=c/2\).
A bounded subsequence of (8) would give the actual v102 decomposition, hence bounded normalized quadratic cost for \(\ell\), contradicting (7).
If a cutoff in (8) is read as real, taking its floor halves the available lower bound in the worst case and costs factors at most \(2\) and \(2^\gamma\) in the two normalized budgets.

The specified ceiling requires distinct conjugates within each of the two powered lists.
The discriminant calculation uses no other power.
For either \(j=a,2a\), set \(D_*=\max(d,H)\) and \(\rho=e^{-1/D_*}\).
In the [v32 pair estimate](../../claims/Yin_C_G0917_v32.md#energy), squaring gives the first comparison with factor \(\sqrt\rho\).
The second follows from \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\) on the disk, reflecting both exterior points or taking equality on opposite sides after normalization.
The ordered off-diagonal log distances sum to the log absolute discriminant, nonnegative by distinctness and integrality.
The diagonal and the two losses therefore give
\[
 \sum_{n\le H}\frac{|s_{jn}|^2}{n}
 \le e\left(d\log\frac1{1-\rho}+\frac{d(d-1)}{2D_*}+2(d-1)j\mu\right).
\]
Here \(\rho^n\ge e^{-1}\) and the damped series is absolutely convergent.
This uses all positive frequencies before any parity restriction.
The difference costs a factor \(2/a^2\) on the sum of the two bounds.
The ceiling is \(O(d\log(2d))\) and dominates both \(d/a\) and \(d\log(2d)/a^2\), as needed.

For \(0<u<(\log2)/48\) the first dyadic crossing on a shrinking sequence has \(a\to\infty\), \(u\le a\mu<2u\) eventually and \(3a\mu<6u<(\log2)/8\).
For total positive log measure below \(\log2\), removing zero roots and factoring leaves a positive-measure irreducible factor of no greater measure with both end coefficients of modulus one.
Indeed nontrivial content or an end coefficient of modulus at least two would already cost \(\log2\) by the root formula in the two orientations.
This gives a nontorsion unit minimum as in [C911 v1](../../claims/Yin_C_G0911_v1.md#digits).
A bounded-cost subsequence as proposed would contradict (7) for any such shrinking family.
No construction of that subsequence follows from the discriminant estimate.

### Source completeness, earlier reviews and limits

I find the source evidence adequate for the mathematics used here.
In addition to KMY25 above, I used the following sources at their recorded statement and application scope.

* [Williams, Theorem 1 at modulus one](../literature/Wil74/Yin_U001.md#prime-product) gives the product estimate and hence (4) of v101 by taking logs with summable quadratic remainder.
  For the prime interval in v88, [Kedlaya, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus and residue one with exponent three gives a convergent error integral under partial summation, with tail \(O((\log x)^{-2})\).
  The constant in the reciprocal sum thus cancels between \(B^{1/2}\) and \(B^{3/4}\).
  The elementary moment calculation in v88 agrees with [Hoeffding (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum) at width \(2h\).
* I checked [Bondarenko and Seip, arXiv:1402.0249v4, Lemmas 2–3, pp. 8–10](https://arxiv.org/pdf/1402.0249#page=8).
  Their completeness and index estimates motivate the sorting argument, which v101 proves for its own coefficients.
  The final symmetric form inequality there is the [weighted Schur test, Tec24, Exercise 7.2, Lemma 0.1](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1).
  I checked the attribution noted in R1665 with counting measure, \(p=2\) and \(w(S,T)=(v(T)/v(S))^2\).
  Symmetry identifies the two suprema, and the proof in v101 supplies the inequality directly.
* I used [Tao09, §2, Theorem 21 and Corollary 22](../../claims/Yin_C_G0174_v1.md#narrow-contact-source-interface) for probability-circle Parseval, [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) for total log measure and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for centered Jensen with boundary zeros.
  The matrix congruence and witness-one root calculation agree with the source identifications at [MP10, Theorem 1.1(ii)](../../claims/Yin_C_G0345_v206.md#congruence) and [PS24 v1, Theorem 1.1 and Proposition 1.2](../../claims/Yin_C_G0858_v4.md#root-test).

I compared the independent bindings of [R1636](Yin_R_G1636_v1.md#finding) for [v88](../../claims/Yin_C_G0917_v88.md#decision-signed-prefix) and [R1649](Yin_R_G1649_v1.md#finding) for [v96](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections).
The v96 proof through line 268 matches the R1649 digest.
Omitting only the Williams and Hoeffding attribution lines 84 and 276 from v88 through line 422 in memory reproduces the R1636 digest.
Reversing only the locator changes at v95 lines 84 and 340 in memory through line 435 reproduces the digest in [R1648](Yin_R_G1648_v1.md#finding) and R1649.
The changes preserve the mathematical inputs.
I rely on the unchanged independent coverage of the [v95 infinite consequence](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list), including the older interpolation and transfer results, and of the v94 and v87 inputs to v96 in [R1647](Yin_R_G1647_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding).
I checked the interfaces afresh above.
I compared the binding for Euler recursion in [R1522](Yin_R_G1522_v1.md#finding), the full-power uses in [R1544](Yin_R_G1544_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding), and the discriminant and trace inputs in [R1551](Yin_R_G1551_v1.md#finding) and [R1638](Yin_R_G1638_v1.md#finding).
After the independent derivations I also compared [R1665](Yin_R_G1665_v1.md#finding) and [R1666](Yin_R_G1666_v1.md#finding) at the v101 and v102 digests above.
Their conclusions agree at the required scopes.

For adoption of v103 the responsible decision should cover all seven v103 targets below and retain v101 (2), v102 (2), v96 (3) at rank one, the full-power root and the distinct-list estimate at their actual uses.
The direct external estimates are those identified in v103 under the finite overlaps.
The proofs of v101 and v102 have been checked as dependencies here, and their assessment decisions remain separate.
The v88 primorial example is a comparison.
The v90 notation imports no measure-interpolation hypothesis.
I checked KMY25 at the stated depth and did not audit its complete proofs or the original Pollington–Vaughan proof.
I made no priority determination, proof-assistant verification, adoption or Task decision.
This review covers the fixed mathematics only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v103 statement](../../claims/Yin_C_G0917_v103.md#statement) | Entire candidate (1)–(8), parameters, examples, arithmetic consequences, conditional sufficiency and limits. |
| [Finding](#finding) | [v103 multiplicities](../../claims/Yin_C_G0917_v103.md#multiplicities) | Signed lists, factorization, reduced degrees, (1), sharpness, Ramanujan sums and periodic mean. |
| [Finding](#finding) | [v103 sources](../../claims/Yin_C_G0917_v103.md#sources) | All of (2)–(4), circle events, KMY25 v2 statements, small mass and both overlap cutoffs. |
| [Finding](#finding) | [v103 moment](../../claims/Yin_C_G0917_v103.md#moment) | Bands, exponential moment (5), ordered pairs, both signs, mean loss and absolute constants in (6). |
| [Finding](#finding) | [v103 Fourier comparison](../../claims/Yin_C_G0917_v103.md#fourier) | Positive and negative modes, two lengths, dyadic sums, quadratic inequality, sine inversion and binomial comparison. |
| [Finding](#finding) | [v103 arithmetic](../../claims/Yin_C_G0917_v103.md#arithmetic) | Complete (7), infimum, decomposition, corrected integral germ and degree, surviving residue, fixed rank and specializations. |
| [Finding](#finding) | [v103 powers](../../claims/Yin_C_G0917_v103.md#powers) | Full multiplicities, integral root, reflection, (8), explicit cutoff, strict window and final reduction. |
| [Finding](#finding) | [v101 statement](../../claims/Yin_C_G0917_v101.md#statement) | Single-cutoff theorem (1)–(2), both octave powers, tail and uniformity. |
| [Finding](#finding) | [v101 notation](../../claims/Yin_C_G0917_v101.md#notation) | Divisor transform, zero extension, signed integers and weighted energy. |
| [Finding](#finding) | [v101 matrix](../../claims/Yin_C_G0917_v101.md#matrix) | (3)–(4), restricted entries, varying prime range, small and additional primes. |
| [Finding](#finding) | [v101 parity](../../claims/Yin_C_G0917_v101.md#parity) | Gram and parity block bounds, class norms and majorization. |
| [Finding](#finding) | [v101 compression](../../claims/Yin_C_G0917_v101.md#compression) | Both sorts, termination, deletion, replacements, support counts and weighted form. |
| [Finding](#finding) | [v101 tests](../../claims/Yin_C_G0917_v101.md#test) | Quantifiers and proof of (5) from (1), including separating primes and occupancy. |
| [Finding](#finding) | [v101 stopping](../../claims/Yin_C_G0917_v101.md#stopping) | Full (6)–(9) under (5) alone, inverse cancellation, summable norms and residual. |
| [Finding](#finding) | [v101 summation](../../claims/Yin_C_G0917_v101.md#summation) | (10) at both depths, (11), fourth moment, amplitude boundaries, loss and tail. |
| [Finding](#finding) | [v101 limits](../../claims/Yin_C_G0917_v101.md#limits) | Sharpness, two comparisons and integrality. |
| [Finding](#finding) | [v102 statement](../../claims/Yin_C_G0917_v102.md#statement) | Real decompositions (1), both bounds in (2), octave comparison and endpoint. |
| [Finding](#finding) | [v102 sieve](../../claims/Yin_C_G0917_v102.md#sieve) | Weighted estimates (3)–(4), power conversion and smooth product. |
| [Finding](#finding) | [v102 discrepancy](../../claims/Yin_C_G0917_v102.md#discrepancy) | (5)–(8), prefix range, decay, cardinalities and first moment before recovery. |
| [Finding](#finding) | [v102 classes](../../claims/Yin_C_G0917_v102.md#classes) | (9), disjointness, small indices, size exponents and initial stopping. |
| [Finding](#finding) | [v102 recursion](../../claims/Yin_C_G0917_v102.md#recursion) | Base bound, fixed number of steps, divisor count, exponents and (10). |
| [Finding](#finding) | [v102 conclusion](../../claims/Yin_C_G0917_v102.md#conclusion) | Weight inversion and summation, then the v101 tail. |
| [Finding](#finding) | [v102 counterexample](../../claims/Yin_C_G0917_v102.md#counterexample) | (11), both moments, floor bounds and prefix failure. |
| [Finding](#finding) | [v88 estimates](../../claims/Yin_C_G0917_v88.md#statement) | Restricted octave bound (2) and (3) at exponent four. |
| [Finding](#finding) | [v88 harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Prime ranges, congruences, harmonic weights and caps in (5). |
| [Finding](#finding) | [v88 characters](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough divisors, integer differences, exact orders and multiplicity in (6)–(8). |
| [Finding](#finding) | [v88 conditional means](../../claims/Yin_C_G0917_v88.md#conditioning) | Coupling, conditional variance, strips and cyclic bound. |
| [Finding](#finding) | [v88 rows](../../claims/Yin_C_G0917_v88.md#rows) | Both majorants, square-root conjugation, torus projection and loss in (9). |
| [Finding](#finding) | [v88 simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Separation, disjointness and (10). |
| [Finding](#finding) | [v88 tail](../../claims/Yin_C_G0917_v88.md#tail) | Restricted norm and fourth moment from ordered magnitudes. |
| [Finding](#finding) | [v88 examples](../../claims/Yin_C_G0917_v88.md#examples) | Primorial weight and bounded prefix, omitted real coefficient. |
| [Finding](#finding) | [v96 statement](../../claims/Yin_C_G0917_v96.md#statement) | Exact sequence hypotheses and rank one of (3) only. |
| [Finding](#finding) | [v96 costs](../../claims/Yin_C_G0917_v96.md#costs) | Weighted degree, unweighted measure condition and infinite support. |
| [Finding](#finding) | [v96 boundary](../../claims/Yin_C_G0917_v96.md#boundary) | Reflection, sign, infinite interpolation and divergence. |
| [Finding](#finding) | [v96 contact](../../claims/Yin_C_G0917_v96.md#contact) | (6) for the corrected lists, two measures, both orientations and constants. |
| [Finding](#finding) | [v96 ranks](../../claims/Yin_C_G0917_v96.md#ranks) | First nonzero Euler index after varying torsion corrections. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Labelled depths, signs, power hypothesis and infinite consequence of (2). |
| [Finding](#finding) | [v94 domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | Real-weight domain and bounds (4), (7) used in v96. |
| [Finding](#finding) | [v94 row](../../claims/Yin_C_G0917_v94.md#row) | Last coefficient estimate with no approximant for both orientations. |
| [Finding](#finding) | [v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) | (2) with positive weights after cancellation, including denominator loss. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and exact prefix removal. |
| [Finding](#finding) | [v25 full powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) with prime two, full lists and integral inverse root. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Power orientation, measures, surviving pole and first dyadic crossing. |
| [Finding](#finding) | [v90 coordinates](../../claims/Yin_C_G0917_v90.md#orbit) | Reflected trace and exterior difference for the unrotated ratio. |
| [Finding](#finding) | [v32 discriminants](../../claims/Yin_C_G0917_v32.md#energy) | Each individual smoothed sum in (8) before restricting frequencies. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Cyclotomic factorization, normalization and binomial coordinates. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Reduction below log two to a shrinking sequence of unit minima. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence for integral companion matrices. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one at a power of two and recursion at the other primes. |
| [Finding](#finding) | [v89 comparison](../../claims/Yin_C_G0917_v89.md#equivalence) | Function norms in (10)–(11) for the zero extension only. |
| [Finding](#finding) | [v33 divisor count](../../claims/Yin_C_G0917_v33.md#extension) | Subpower bound after (7) in the endpoint counterexample. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Prefix conventions, signed exponents and normalization for the restricted bound. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Coefficientwise inverse divisor operators. |
| [Finding](#finding) | [v96 decision](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections) | Applicability of the adopted first-rank result to the varying corrected inputs. |
| [Finding](#finding) | [v94 moments](../../claims/Yin_C_G0917_v94.md#green) | Second moment and logarithmic derivative constants used in the contact bound. |
| [Finding](#finding) | [v94 transfer](../../claims/Yin_C_G0917_v94.md#transfer) | Weighted Green terms under reflection without an approximant. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one, prime product and reciprocal sums. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and the partial summation error for the prime interval. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric exponential moment identification. |
| [Finding](#finding) | [Tao09 in C174](../../claims/Yin_C_G0174_v1.md#narrow-contact-source-interface) | Circle Parseval with normalized length. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure on probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, multiplicities and boundary zeros. |
