---
author: Yin
---

# Independent whole-proof review of C917 v129 at the final cutoff

## Finding

**I recommend accepting [v129 (3)](../../claims/Yin_C_G0917_v129.md#statement) and its stated consequences under (1) and (2).**
I found no mathematical gap or unresolved necessary premise.
For each input and either projection chosen throughout, one \(0\le a\le\lfloor\log_p m_0\rfloor\) works for every admissible list on that class.
The infimum of the interpolation cost for the weight \(n/M\) on this class is at least \(cL/4\) at \(M=\lfloor4N\rfloor\).
Both \(c>0\) in (3) and the threshold for \(g\) depend only on \(\alpha,\delta,m_0\).
The conclusion includes every \(j=p^u\) in range, with \(u\ge1\) unrestricted subject to that range.
This finding makes no adoption decision.

At 2026-12-13T10:46 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and checking instructions without proposer discussion or defenses.
I checked the following working files separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.

- [C917 v129](../../claims/Yin_C_G0917_v129.md#data), lines 1–311, SHA-256 `564556594B34751F7E0D46DA01DB0B9D619F938A41C8E996042DEC62B5447C82`.
- [C917 v128](../../claims/Yin_C_G0917_v128.md#data), lines 1–265, SHA-256 `D7688103BB5B46CF8A15FAD129448916E15986E2338CE09FAAFE18155B47D58F`.

I formed my findings from both arguments, the relevant mathematical passages and the original prime-counting statement before consulting the source unit and prior review conclusions.
I then compared [R1726](Yin_R_G1726_v1.md#finding) and its bindings on this same v128 input.
My reconstruction below includes the prime-pair result and the further steps needed for v129.

### Data, admissibility and quantifiers

Conjugation invariance with multiplicity gives real traces and Euler coordinates for either projection.
The product condition gives \(\sum_i|\log|\beta_i||=2\mu\).
A maximizer belongs to \(E\), equality at its threshold counts, and the argument uses no bound on the number of shallower occurrences.
If \(\mu\le B_*g\), then \(B_*\ge1\), \(B_*g\le\sqrt g\) eventually and each retained occurrence for \(\alpha=1/2\) costs at least \(g/16\).
This gives the advertised \(m_0\).

For the polynomial example, successive division of the integral reversal \(U(z)=\prod_i(1-\beta_i z)\) by the binomials already determined leaves an integral series with constant term one.
The negative of its next coefficient gives the next exponent \(e_k\) of \(1-z^k\), including negative exponents since the inverse binomial has integral coefficients.
Comparing \(-zU'/U\) gives \(t_l=\sum_{k\mid l}k e_k\), hence \(e_l=f_l\) by divisor inversion.
Only \(f_{jn}\in\mathbb Z\) through \(M\) is used for the general list.

For \(j=p^u\), the divisor test in [v122 (1)](../../claims/Yin_C_G0917_v122.md#statement) is \(p\nmid d\) and its denominator is \(p^{v_p(n)}\), independent of \(u\).
Every such \(n/d\) stays in \(I_a\).
The \(d=1\) coefficient is one, so one can recursively solve (2) even with zero discrepancy and combine choices independently.
For small \(g\), each class contains \(p^a\le m_0\).
The density \(\sum_{n\in I_a}nx_n\mathrm e(nt)\) against probability arclength supplies the required positive frequencies.
Scaling measures in both directions gives cost \(D_a/M\) at the final cutoff.

If each class admitted some choice strictly below \(cNL\), combining them would violate (3).
The converse follows by taking the maximum, and for \(p>m_0\) only \(a=0\) occurs.
Failure of common constants would give \(g\to0\) and simultaneous lists with \(\max_a D_a/(NL)\to0\) by taking both the proposed lower constant and the proposed smallness threshold to zero.
On any selected class a representing measure of cost at most \(D_a+1\) then has variation \(o(NL)\).
This uses neither attainment nor a consistent family of measures at smaller cutoffs.

### Reconstruction of the prime averages in v128

The argument for [v128 (2)](../../claims/Yin_C_G0917_v128.md#statement) allows any \(1\le j\le g^{-1+\delta}\) and a separately specified prime \(p\).
Writing \(h_0=\sigma/10\), I obtain
\[
 Le^{\delta L}\le N\le Le^L,\qquad
 \log H=h_0L/2+o(1),\qquad R/H\ge (L/b)e^{(\delta-h_0)L}.
\]
Thus for each fixed \(b\), both log lengths are comparable to \(L\) and eventually the ranges are disjoint.
For \(X=R,H\) the count on \(XJ\) in a fixed reduced class modulo \(w\) is asymptotic to \(|J|X/(\varphi(w)\log X)\) by subtracting (3) at its endpoints, with at most one extra endpoint atom.
Products give the count in line 96.
Excluding \(p\) deletes at most one row or column per variable, changing bounded averages by \(O(L/R+L/H)\).
Finite unions of compatible reduced class pairs can be treated separately.
Fixed subdivisions give the uniform probability limit and reduce (4) to unweighted subrectangles under the hypothesis \(RH\|d\gamma\|\to\infty\) for every fixed positive integer \(d\).
The same reasoning allows weights converging uniformly to a continuous limit.

For \(P_0=L^{12}\) and \(Q_0=\lfloor RH/P_0\rfloor\), the box difference and reduction give \((a,Q)=1\), \(1\le Q\le Q_0\) and
\[
 |\gamma-a/Q|=|\beta|\le1/(QQ_0)\le Q^{-2},\qquad
 |\beta|RH\le2P_0/Q.
\]
When \(Q>P_0\), Cauchy–Schwarz removes the first indicator at cost \(O(R)\) in the square, leaving the full integer \(r\)-interval.
The diagonal costs \(O(R^2H)\) and each nonzero difference of columns occurs \(O(H)\) times.
The geometric sum costs \(O(\min(R,\|l\gamma\|^{-1}))\), using \(R\) at integral frequencies.
In a block of length \(\lfloor Q/2\rfloor\), two distinct multiples are separated by at least \(1/Q-(Q/2)Q^{-2}=1/(2Q)\).
One closest point costs \(O(R)\) and the others together \(O(Q\log(2Q))\) by ordering distances on both sides of zero.
The \(O(1+H/Q)\) blocks give (5).
After division by the square of the pair count the four costs are
\[
 O(L^4/H),\quad O(L^{-8}),\quad O(L^5/R),\quad O(L^{-7}),
\]
all tending to zero.

For \(Q\le P_0\) the primes exceed \(W=\operatorname{lcm}(Q,w)\le wQ\) eventually.
Unit reduction onto any divisor of \(W\) is surjective by lifting at each prime power, with equal fibers even for noncoprime \(Q,w\).
There are \(\varphi(W)/\varphi(w)\) compatible classes.
The prime-count error with exponent 100 is \(O(XL^{-100})\) on every initial subinterval for each such class.
Dividing by a total of order \(X/L\) and summing the suprema of cumulative errors costs \(O_w(WL^{-99})\), including the \(O_w(L^{-99})\) change from normalizing at \(w\).
The rational character is fixed on each residue pair.
In either variable the remaining character has supremum plus variation \(O(1+|\beta|RH)\).
Partial summation twice, each time averaging against a probability in the other variable, costs \(O_w(WL^{-99}(1+2P_0/Q))=O_w(L^{-87})\).
The two rescaled logarithmic densities approach the uniform densities in supremum norm, at cost \(o(1)\) even for varying frequency.

Given a second unit \(y\bmod W\), the conditional character mean in the first variable restricted to \(u\bmod w\) is
\[
 \frac{\varphi(w)}{w}\sum_{l=0}^{w-1}\mathrm e(-lu/w)
      \frac{\mu_{\rm M}(D_l)}{\varphi(D_l)},\qquad
 D_l=\operatorname{den}(ay/Q+l/w)
\]
with reduced denominator.
This follows by expanding the first class indicator and reducing units to \(D_l\mid W\).
For a reduced numerator \(k\) modulo \(D\) the unnormalized unit sum is
\(\sum_{d\mid D}\mu_{\rm M}(d)(D/d)\mathbf1_{D/d\mid k}=\mu_{\rm M}(D)\), including \(D=1\).
As \(Q\mid wD_l\) and \(D/\varphi(D)\le1+\log_2D\) by telescoping over the ordered prime factors, the conditional mean is \(O_w((1+\log Q)/Q)\) and tends to zero as \(Q\to\infty\).
For bounded \(Q\), the finitely many possible tests \(RH\|Q\gamma\|\le Q|\beta|RH\) force \(|\beta|RH\to\infty\).
Integrating in \(r/R\) costs \(O(1/(|\beta|RH))\) since \(s/H>1\).
These alternatives on further subsequences suffice for (4).

### Phase groups, valuation and simultaneous choice of the rectangle

For v128, \(qjg=qL/N\le e^{-3\delta L/4}\) and
\[
 \alpha qL/(8N)\le|\lambda_i|\le e^{-2\sigma L}.
\]
Thus \(B_i\ge2\sigma\), with \(B_i\le1\) for any \(a_i=1\).
The slopes of \(F\) lie between \(\alpha/8\) and one.
The bounds at 1 and 3 give a unique \(t_0\) with \(t_0-1\ge4\sigma-2h_0\) and \(3-t_0\ge2h_0\).
The stated \(I\) lies in \((1,3)\), with \(F\) between \(-9h_0/4\) and \(-7h_0/4\).

Pass to a subsequence with a fixed label count, \(p\) constant or tending to infinity, and \(t_0\) convergent.
Each affine log ratio in v128 (6) has convergent coefficients after extraction or has diverging coefficient norm and a nonzero affine limit after normalization.
Avoiding the finitely many zeros of the latter limits inside the limiting \(I\) gives uniform signed divergence there on a smaller compact interval of positive length.
Taking the maximum of the log ratios against each label, including zero, proves uniform convergence of each \(A_i\) to zero or to a continuous function bounded away from zero.
At least one survives since the maximum is one.
Ties and repeated labels are allowed.

Extract limits in \([0,\infty]\) of \(N\|d(\tau_i-\tau_l)\|\) for all pairs and positive integers \(d\).
The existence of a bounded test for a pair defines an equivalence relation by passing to common multiples and using the triangle inequality.
Within a group fix the nearest numerator modulo a witnessing denominator and extract the signed scaled error.
This gives \(\tau_i-\tau_l=\rho_i+\Delta_i\bmod1\), where \(N\Delta_i\to\xi_i\).
The denominator of \(q\rho_i\) divides a fixed integer and its distance to an integer is \(O(e^{-3\sigma L}+q/N)\), so \(q\rho_i\) is eventually integral.
The small representatives give \(\phi_i-\phi_l=2\pi q\Delta_i\).
Their difference is \(O(q/N)\), so the modulus ratios are bounded both ways by the real-part bounds.
For retained labels the affine log ratio has finite limiting coefficients, hence \(L(a_i-a_l)\to c_i\).
Consequently \(\lambda_i-\lambda_l=O(q/N)\) and \(\lambda_i/\lambda_l=1+O(1/L)\).
The exact ratio of summands is \(e^{L(a_i-a_l)t}(\lambda_i/\lambda_l)^2\mathrm e(n\rho_i+n\Delta_i)\) for \(t=n/N\), which gives the uniform expansion (8) of v128.

Take one nonempty surviving group.
For \(p\to\infty\), a single common denominator over all groups is eventually prime to \(p\) and makes the chosen sum at zero equal to its size.
For fixed \(p\), clear all prime-to-\(p\) parts by \(b_0\) and write \(b_0\rho_i=u_i/p^A\bmod1\).
If \(A\le a_*\), \(a=A\) and unit \(v=1\) suffice, including \(A=0\).
Otherwise put \(B=a_*+1\le A\).
The frequencies \(p^av\) for \(a\le a_*\) and units \(v\) exhaust the complement of the multiples of \(p^B\) modulo \(p^A\).
Vanishing of all tests in v128 (9) would make the multiplicity function invariant under addition of \(p^{A-B}\) by finite Fourier inversion.
Each occupied orbit would then require at least \(p^B>m_0\) labels.
This rules out vanishing also when \(B=A\) or \(p=2\).

For fixed \(p\) take \(b=b_0p^a\), so \(v_p(b)=a\) and the classes \(r\equiv1,\ s\equiv v\bmod p^A\) fix the rational phases of all groups at once.
The chosen entire exponential sum is nonzero at zero and cannot vanish on an interval.
Shrinking again gives a positive minimum of its modulus on a closed interval of positive length.
A rectangle about \((2t/3,3/2)\) for interior \(t\) has all products strictly inside that interval, giving a fixed margin in the moving \(I\).
For different groups,
\[
 RH\|db(\tau_i-\tau_l)\|=b^{-1}N\|(db)(\tau_i-\tau_l)\|\longrightarrow\infty
\]
for each fixed \(d\).
Thus v128 (4) applies to the cross terms with uniformly converging amplitudes \(A_i(xy)A_l(xy)\) and constant unit factors.
The chosen group has uniformly positive squared modulus and other group squares are nonnegative.
A resulting mean square at least \(\eta>0\) gives a proportion at least \(\eta/(2m_0^2)\) above or at \(\sqrt{\eta/2}\), since \(|S|\le m_0\).
Decreasing the constant to cover the count as well gives v128 (2) on the same rectangle, also after lifting the residue restrictions.

### The quadratic approximation in v129

Apply the box argument in turns with \(K=\lceil e^{4\sigma L}\rceil\).
A positive difference at most \(K^{|E|}\) has coordinate errors at most \(1/K\).
Multiplying the difference and the approximating integers by \(D!\) gives
\[
 q\le D!K^{m_0}\le e^{\delta L/4},\qquad
 |\phi_i|\le2\pi D!/K\le e^{-3\sigma L}
\]
eventually, since \(4\sigma m_0<\delta/4\).
The small lifts are opposite on conjugate pairs and zero for integral or half-integral turns.
For negative real bases \(d\mid jn\) gives the real sign \((-1)^{jn/d}\).
Thus the coefficients in (4) are real.
For every retained \(d\), divisibility is unchanged by the shift and \(d\mid l_i\), giving exactly the phase change \(\phi_i w/d\) in radians at integral \(w\).

We have \(qH^3/N\le L^{-1}\exp((-3\delta/4+3\sigma/20)L)\), so \(k=j(n+qw)\) satisfies \(N\le k/j\le4N\) throughout the stated range for fixed \(C\).
At exterior log radius \(u_i\), the reflected difference divided by \(k\) costs at most \(2u_i e^{ku_i/d}/d\).
Either \(u_i<\alpha g/8\) or \(d>D\) gives \(ku_i/d\le\alpha L/2\).
Each omitted portion therefore costs at most \(2\mu e^{\alpha L/2}(1+\log(4jN))=O(Le^{-\alpha L/2})\).
The reflected radius of every occurrence is \(e^{-|\log|\beta_i||}\).
The angular comparison uses \(1-e^{-x}\le x\), costing at most \(2\mu(1+\log(4jN))\) even with arbitrarily many interior bases.

For \(t=n/N\), \(jn=tLe^L\), so \(B(n)/(jn)=e^{LF(t)}/(tL)\), yielding (6) including the floor in \(H\).
Writing \(z=\lambda_i^\pm/d\), twice the quadratic coefficient of \(e^{zw}/(1+qw/n)\) is \(z^2-2(q/n)z+2(q/n)^2\).
The two signs have equal modulus of \(\lambda_i^\pm\) and \(q/(n|\lambda_i|)\le8/(\alpha L)\).
After normalization, the denominator corrections cost \(O_{\alpha,m_0}(1/L)\).
Except for \(d=1\) with positive exponent the growth loss is at least \(jnga_i/2\ge\alpha L/16\).
The remaining contribution is exactly \(S(n)\).
In each term put \(h=|\lambda_i|\,|w|\le CH^{-37}\) using \(|\lambda_i|\le H^{-40}\).
After removing the initial exponential and prefactor, the absolute product tail is at most \(\sum_{k\ge3}(k+1)h^k=O(h^3)\) since \(q/n\le|\lambda_i|\) eventually.
Summing costs \(O_{\alpha,m_0,C}(H^{-31}B(n)/(jn))\), proving both parts of (5).

### Rows, columns and the exact coefficients

All hypotheses of v128 now hold.
Take its fixed \(b,J_1,J_2\) and margin, and set \(a=v_p(b)\).
The \(H^2\) shifts per good pair give \(\gg RH^3/L^2\) triples.
Since \(qH^2/R=bqH^3/N=o(1)\), the \(O(R)\) possible \(r_0\) are positive and comparable to \(R\).
Some \(r_0\) therefore supports \(\gg H^3/L^2\) triples, each determined uniquely by \(v,s\) at that \(r_0\).
Their image lies in \(\mathcal V\times\mathcal S\), so repeated columns cause no overcount in (7).
Only one witness per \(s\) is needed, with no requirement that all columns share a good row.
From that witness the change in \(n/N\) is at most \(2bqH^3/N\), the phase changes by at most \(2bH^3 e^{-3\sigma L}\) in radians, and the log of every numerator defining \(A_i\) changes by at most \(2bH^3qjg=o(1)\).
The same log bound holds for their maximum.
Thus \(n_s/N\in I\) and \(|S(n_s)|\gg1\) uniformly.

With \(w=bsv\) one may take \(C=2b\) for all \(1\le v\le H^2\).
Equations (5)–(6) give \(A_s^*=b^3s^2[w^2]C_{n_s}(w)\) with \(H^{-5/2}/L\ll|A_s^*|\ll H^{-3/2}/L\).
Since \(H^{0.1}/L\to\infty\), (8) follows.
This approximation also holds on composite rows.
Only the prime rectangle requires (2), and there \(r,s\) are distinct, exceed \(b,D\), avoid \(p\) and give \(brs/N\in I\) by the full product margin.

### How many columns can have nearly the same coefficient

For prime \(s>D\), \(d\le D\) divides \(jbr_0s\) precisely when it divides \(jbr_0\), even if \(s\mid r_0\).
Multiplication of the exact quadratic coefficient by \(b^3s^3\) leaves the scalar \(b^2\mu_{\rm M}(d)\epsilon/(2jr_0)\) times
\[
 (s\lambda_i^\epsilon/d)^2-2(q/(br_0))(s\lambda_i^\epsilon/d)+2(q/(br_0))^2
\]
and the base power in lines 184–186.
Thus \(G(s)=sA_s^*\) there, with at most \(2Dm_0\) polynomials of degree at most two and
\(\big|\log|z|\big|=(r_0/R)(a_i/d)L/H\asymp L/H\).
No assertion on divisors off the selected columns is necessary.
Using the asymptotic formula (5) alone here would give insufficient precision.

On a cluster in (9), \(|G(s)-sA_*|\le2H^{-2}\).
For \(K\) points the positive differences count \(K(K-1)/2\) pairs.
Discarding increments shorter than \(H^{1-\epsilon'}\) loses at most \(KH^{1-\epsilon'}\).
Averaging over at most \(H\) increments gives an intersection of size at least \(K^2/(4H)\) whenever \(K/H^{1-\epsilon'}\) is sufficiently large.
Starting above \(H^{1-\epsilon_1}\) and iterating gives the lower bound \(c_iH^{1-2^i\epsilon_1}\) with \(c_0=1,\ c_{i+1}=c_i^2/4\).
There are at most \(2Dm_0\) terms, so three increments per term and one final increment give \(J\le J_0=6Dm_0+1\).
The inequality \(2^{J_0}\epsilon_1<\epsilon'/2\) permits every step.
Membership in the last intersection gives all subset translates, whether or not some coincide.

On \(Q(x)z^x\) the operator \(T_l-z^l\) gives \(z^{x+l}(Q(x+l)-Q(x))\).
Three such operators kill that term.
Commutation handles repeated bases, and applying \(T_{l_J}-1\) first to \(xA_*\) leaves \(l_J A_*\).
Expansion at the subset translates costs at most \(4H^{-2}\prod_{i<J}(1+|z_i|^{l_i})\) in the error.
For each factor,
\[
 \frac{|1-z_i^{l_i}|}{1+|z_i|^{l_i}}
 \ge\tanh\!\left(l_i\big|\log|z_i|\big|/2\right)
 \gg\min(1,LH^{-\epsilon'})\gg H^{-\epsilon'}.
\]
Division and \(l_J\ge H^{1-\epsilon'}\) give \(|A_*|\ll H^{-3+J\epsilon'}\), impossible since \(J\epsilon'<1/10\) and \(|A_*|\ge H^{-2.6}\).
This proves (9) including coincident coefficients, without angular separation.

### Polynomial means with arbitrary row and column amplitudes

Cauchy–Schwarz costs \(\sum_v|u_v|^2\le H^2\).
Expanding the remaining square and using \(|w_s\overline{w_t}|\le1\) bounds the squared left side of (10) by \(H^{-2}\) times the sum of absolute normalized correlations.
The diagonal and all other close pairs together cost \(O(H^{-\epsilon_1})\) by (9) and \(|\mathcal S|\le H+1\).
Otherwise the real difference polynomial has absolute second derivative \(2\lambda\) with \(H^{-3}<\lambda\le2H^{-1.4}\).
Its linear coefficient may be arbitrary, including the twist \(\xi(s-t)\).

The successive increments form a monotone progression with absolute step \(2\lambda\).
Their range meets \(O(1+H^2\lambda)\) integer neighborhoods of radius \(\sqrt\lambda\), each containing \(O(\lambda^{-1/2})\) increments.
On each remaining piece, the reciprocal of \(\mathrm e(x)-1\) has size and variation \(O(\lambda^{-1/2})\), the latter by integrating \(O(\|x\|^{-2})\).
Summation by parts against the forward differences of the unit exponentials gives that same cost per piece, with at most one final endpoint to add.
Hence the mean is
\[
 O(\sqrt\lambda+H^{-2}/\sqrt\lambda)=O(H^{-1/2}).
\]
Taking square roots proves (10) with \(c_1=\tfrac12\min(\epsilon_1,1/2)>0\).
It allows arbitrary bounded complex row and column factors, including indicators.
It gives no such estimate for an unrestricted joint array of amplitudes.

### Earlier divisor terms and the final contradiction

Use one measure for the entire selected \(I_a\).
At \(n=brs\) on the prime rectangle, \(v_p(n)=a\) and \(1\le n\le M\).
Writing \(B_l=l x_l\), we have \(x_{n/d}/d=B_{n/d}/n\).
Every squarefree divisor allowed in (2) has a part dividing \(b\) prime to \(p\) and an independent subset of \(\{r,s\}\).
The four signs are \(+,-,-,+\) and \(b/n=1/(rs)\).
All four arguments in (11) lie in \(I_a\), including \(b/d\), with no division by the \(p\)-part of \(b\).
In particular no earlier moment is discarded or assumed small.

On other rows (11) with Fourier coefficients simply defines an extension.
For each \(d\mid b\) the mixed character splits as
\(\mathrm e(-br_0st/d)\mathrm e(-(bq/d)t\,sv)\).
The earlier terms give a row character, a column character and a constant.
The Fourier indices against \(\nu\) are integers since \(b/d\) is integral, while the twist \(-(bq/d)t\) in (10) is real.
Throughout the extension \(R/r\le3\) eventually and \(H/s\le1\).
Factoring \(1/(rs)\) accordingly, the at most \(4b\) terms have total absolute weight bounded by
\[
 T\le 12b\,\|\nu\|_{\rm TV}/(RH)=12b^2\|\nu\|_{\rm TV}/N=o(L).
\]
Thus earlier terms are absorbed into the factors allowed in (10), even if they involve the same frequency in multiple cells.

Multiplying these functions multiplies their row and column factors and adds their real twists.
The degree \(l\) term of the exponential series therefore costs at most \((2\pi T)^l/l!\), including the constant term.
Each iterated integral is absolutely bounded using the finite total variations.
The summable majorant permits integration and the finite averages term by term, even if the extension is complex.
Insert the indicator of \(\mathcal V\) in the row factor.
The bound in (12) is at most a constant times \(\exp(-c_1h_0L/2+o(L))=o(L^{-2})\).

On the actual rectangle \(Z-b y_{jn}\in(b/p^a)\mathbb Z\) and \(b f_{jn}\in\mathbb Z\).
Thus \(Z+b(f_{jn}-y_{jn})\) is integral with the **plus** sign.
By (8) the normalized sum in (12) equals
\((1+o(1))|\mathcal V||\mathcal S|/H^3\), whose modulus is \(\gg L^{-2}\) by (7).
Uniformity of the error relative to the number of selected cells is essential here.
This contradiction rules out every sequence witnessing failure of (3).

### Scope and source completeness

In v129 line 307 the fixed choices from v128 are the output multiplier \(b\), rectangle, positive constants and any selected residue restrictions including their modulus.
The interval \(I\) may move, and auxiliary approximation denominators \(Q\) and moduli \(W\) in v128 need not stabilize.
Only the fixed output choices enter the uniformity argument.
The dependence of those choices on the extracted sequence is harmless because \(b\) is fixed before using \(o(NL)\) and the exponential saving.
The proof gives no effective threshold, prescribed class for general \(p\), assertion for \(j\) comparable to \(1/g\), or analogue of v121's error estimate.
The result places no degree bound and gives no conclusion about the existence of such sequences, subsequent applications or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

I found the source evidence sufficient at this scope.
The following checks distinguish theorem inputs from attribution.

- I inspected Kiran S. Kedlaya's spring 2007 MIT 18.785 lecture [Ked07, Theorem 4 and its definitions, printed p. 3](../../literature/pdf/Ked07.pdf#page=3) and compared [U001](../literature/Ked07/Yin_U001.md#siegel-walfisz).
  I accept the prime-count statement with \(\epsilon=1\), uniform absolute error in reduced classes and modulus, and \(A=100\) for the two replacements.
  It applies at large endpoints, with bounded \(x\ge2\) covered by enlarging the constant.
- I verified [EPF26, PDF p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) for simultaneous approximation before multiplying by \(D!\), and its one-variable form for v128.
  I checked [Keh25, Proposition 5.3, p. 49](../../literature/pdf/Keh25.pdf#page=49) for the finite complex inner products and [Remark 3.54, p. 39](../../literature/pdf/Keh25.pdf#page=39) for the first iterated equality on finite positive measures.
  The latter applies to the bounded products against total variations, with each variable integrated against its own measure.
- I compared [R1726's source checks](Yin_R_G1726_v1.md#source-completeness-and-limits) at the same parameters for Vau77, Lemma 1 (6)–(7), pp. 136–137, Tóth, arXiv:1104.1906v2, (1)–(2) and Lemmas 2–3, pp. 1 and 4, Sou07, p. 10, and Sha23, Theorem 7.16, p. 69.
  These cover the spacing comparison, unit sums and fibers, cyclic inversion and the identity theorem on the plane.
  The new proof needs no estimate for prime exponential sums from C345 v494.
- For [GK91, Theorem 2.2, printed p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) I used the publisher-page inspections in [R1502](Yin_R_G1502_v1.md#finding) and [R1501](Yin_R_G1501_v1.md#finding).
  I could not independently read the scanned formula from the web excerpt.
  The real quadratic phase has constant absolute curvature \(2\lambda\), ratio one, and can be summed on \((0,H^2]\).
  The estimate follows directly above even when the increments cross many integers, beyond the short range in [v18 (8)](../../claims/Yin_C_G0917_v18.md#curvature).
  GK91 supplies attribution only.
- I checked the Euler recursion and projections against [R1522](Yin_R_G1522_v1.md#finding) and [R1709](Yin_R_G1709_v1.md#finding), and the earlier scale, step and restricted divisor conventions against [R1710](Yin_R_G1710_v1.md#finding) and [R1713](Yin_R_G1713_v1.md#finding).
  [R1501](Yin_R_G1501_v1.md#finding) also identifies the divisor transform in BGW21, arXiv v4, §2.2, pp. 6–8, (2) and Lemma 2.6.
  I checked the current formulas directly.
  The maxima over prefixes in v121 and v122 do not imply this final-cutoff bound by themselves.

I did not audit the original external proofs or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v129 data](../../claims/Yin_C_G0917_v129.md#data) | All list, projection, depth, multiplicity, prime-power, finite integrality and scale hypotheses in (1), including both examples. |
| [Finding](#finding) | [v129 admissibility and norm](../../claims/Yin_C_G0917_v129.md#valuation-norm) | Congruence (2), full valuation, independence of classes, real entries, complex interpolation, free frequencies and Fourier sign. |
| [Finding](#finding) | [v129 statement](../../claims/Yin_C_G0917_v129.md#statement) | Entire (3), common constants, quantifier exchange, large prime case and the single final weight on one class. |
| [Finding](#finding) | [v129 phase](../../claims/Yin_C_G0917_v129.md#phases) | Contradiction sequence, simultaneous lifts, both projection errors, full trace divisors, reality, (4)–(6), exact quadratic coefficient and uniform degree-two remainder. |
| [Finding](#finding) | [v129 rectangle](../../claims/Yin_C_G0917_v129.md#rectangle) | Invocation of v128, triple count, shared columns, transfer to each start, composite rows, margin, (7) and both exponents in (8). |
| [Finding](#finding) | [v129 separation](../../claims/Yin_C_G0917_v129.md#separation) | Exact exponential polynomial, repeated bases, intersection bounds, all difference factors and uniform cluster estimate (9). |
| [Finding](#finding) | [v129 cancellation](../../claims/Yin_C_G0917_v129.md#cancellation) | Full (10), pair correlations, near and far costs, quadratic mean with arbitrary linear twist and separate complex amplitudes. |
| [Finding](#finding) | [v129 inversion](../../claims/Yin_C_G0917_v129.md#inversion) | One measure, repeated prime, all four terms of (11), extension, product integrals, exponential series, integrality, relative error and contradiction in (12). |
| [Finding](#finding) | [v129 scope](../../claims/Yin_C_G0917_v129.md#scope) | Subsequence dependence, uniform existence and limits, including the fixed output choices in line 307. |
| [Finding](#finding) | [v128 data](../../claims/Yin_C_G0917_v128.md#data) | Full (1), hypotheses for independent prime and integer, scales, interval, slopes, amplitudes and phase normalization. |
| [Finding](#finding) | [v128 statement](../../claims/Yin_C_G0917_v128.md#statement) | Entire subsequence conclusion (2), valuation, simultaneous rectangle and margin, selected classes, prime exclusions, count and lower threshold. |
| [Finding](#finding) | [v128 prime averages](../../claims/Yin_C_G0917_v128.md#prime-averages) | (3)–(4), counts, fixed restrictions, moving excluded prime, continuous limits and subrectangles. |
| [Finding](#finding) | [v128 large denominators](../../claims/Yin_C_G0917_v128.md#minor) | Approximation, complete interval, block separation, both bounds of (5) and all normalized terms. |
| [Finding](#finding) | [v128 small denominators](../../claims/Yin_C_G0917_v128.md#major) | Both probability replacements, cumulative discrepancies, two variations, unit law, conditional characters and the two alternatives for the integral and sum. |
| [Finding](#finding) | [v128 stable amplitudes](../../claims/Yin_C_G0917_v128.md#plateaux) | Affine extraction (6), ties, uniform disappearance and positive minima. |
| [Finding](#finding) | [v128 groups](../../claims/Yin_C_G0917_v128.md#groups) | Equivalence, fixed rational offsets, signed lifts, ratios and uniform expansion (7)–(8). |
| [Finding](#finding) | [v128 valuation](../../claims/Yin_C_G0917_v128.md#valuation) | (9) with repetitions, both prime regimes, simultaneous residues, nonvanishing, all mixed terms and positive proportion. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#ked07-u001) | Theorem 4, p. 3, prime count only, reduced classes and absolute uniform error. |
| [Finding](#finding) | [Ked07 cited statement](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Same statement at the cited anchor, both scales and all compatible classes in v128. |
| [Finding](#finding) | [C345 v494](../../claims/Yin_C_G0345_v494.md#fourth-moment) | Reduced character sum and totient bound at lines 58–61 only. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial recursion and uniqueness at lines 173–179 for the reversal. |
| [Finding](#finding) | [v120 conventions](../../claims/Yin_C_G0917_v120.md#statement) | Reflection, angular projection, traces and divisor transforms only. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Euler identification, exterior difference and absolute displacement under the product condition, checked with v129's mass bound. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Free frequencies and separate prefix infima in (1) for comparison. |
| [Finding](#finding) | [v121 statement](../../claims/Yin_C_G0917_v121.md#statement) | Depth example, prefix maximum, normalization and difference in error scope only. |
| [Finding](#finding) | [v121 phases](../../claims/Yin_C_G0917_v121.md#phases) | Trace truncation (3), step, reality and shifts, with v129's factorial, length and errors checked directly. |
| [Finding](#finding) | [v121 quadratic coefficient](../../claims/Yin_C_G0917_v121.md#quadratic) | Leading sum and normalization in (5), interval and comparison with integer starts only. |
| [Finding](#finding) | [v122 statement](../../claims/Yin_C_G0917_v122.md#statement) | Prime-power specialization of (1) on the retained classes and prefix interpretation of (2). |
| [Finding](#finding) | [v18 curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Comparison with (8) and the shorter increment range only, with the longer range verified in v129. |
