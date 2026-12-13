---
author: Yin
---

# Independent review of simultaneous density and sparse quotients in C917 v120

## Finding

**I recommend acceptance of the whole argument in [C917 v120](../../claims/Yin_C_G0917_v120.md#statement) for (1)–(6) at the stated scopes.**
I found no missing mathematical premise or necessary proof repair.
One choice of \(c,\epsilon\) and a smallness threshold depending only on \(m,\delta\) works for both lists and every allowed \(j\), including every stated offset in the single positive exterior case.
The successful indices may depend on the progression.
The bounds on the linked coefficients are consequences of the density statement.
I read line 44 in this direction only, since a lower bound through \(2N_j\) by itself does not locate the large remainders in \([N_j,2N_j]\).
This review makes no adoption or Task decision.

I reached this finding at 2026-12-13T09:30 UTC as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and checking instructions without proposer discussion or defense.
I formed my findings from the candidate and the necessary mathematical texts, including the complete proofs in v119 and v115, before consulting prior project review conclusions.
I inspected all 195 lines of v120, SHA-256 `BA00C1716BAE126653982ABABA2194391DF1B00207F034EC19C0308CB300F15F`.
This identifies the working candidate separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.

### Euler coefficients and the two choices of roots

The reversal \(D(z)=\prod_i(1-\beta_i z)\) has constant term one and integer coefficients.
After dividing by previously chosen binomials the next residual coefficient is the negative of the next exponent, uniquely and integrally even for negative exponents.
In \(-zD'/D\) the coefficient at \(k\) is both \(t_k\) and \(\sum_{l\mid k}l f_l\), giving exactly the indicated inversion.
Both altered lists are closed under conjugation, so the numbers being rounded are real.
Integer translation preserves \(\rho\), including at ties, and \(|\rho(t)|=\operatorname{dist}(t,\mathbb Z)\).
A complete cyclotomic list with either sign changes \(f_k,y_k\) by the same integer at every \(k\).

Reflection affects only exterior occurrences.
At order \(l\) its trace difference is the sum of \(e^{\mathrm i l\arg\beta_i}(e^{lu_i}-e^{-lu_i})\) there, with \(u_i=\log|\beta_i|\).
Dividing by \(l\) gives \(r_l\) of v119, hence the factor \(1/d\) in the divisor sum for \(f_k-y_k\).
For every occurrence the reflected radius is \(e^{-|\log|\beta_i||}\).
The unit constant term gives \(\sum_i\log|\beta_i|=0\), so the total absolute logarithmic displacement is \(2\mu\) and \(g\le\mu\le mg\).
Since \(1-e^{-x}\le x\) for \(x\ge0\), the two values of \(s_l/l\) differ by at most \(2\mu\) at every \(l\).
Summing with weights \(1/d\) over \(d\mid k\) gives a difference of at most \(2mg(1+\log(3N))=o(1)\) between the two values of \(y_k\) through \(3N\), independently of the degree.
It is the absolute remainder that transfers by the Lipschitz bound, even across a rounding discontinuity.

### Uniform product estimate in v115

Write \(K=k(k+1)/2\) and \(E_s=2s-K+\Delta_s\) in the notation of [v115](../../claims/Yin_C_G0917_v115.md#mean).
Orthogonality counts ordered pairs, and prescribing a vector difference only inserts a unit phase in the integral.
The initial \(J_k(X)\le X^{2k}\) uses \(\Delta_k=K\).
The proposed step raises \(E_s\) by \(2k-\Delta_s/(2k)>0\), keeping \(2k\le E_s\le2s\).
After \(t=\lceil2k\log(1/\eta)\rceil\) steps,
\[
 s=k(1+t)\le A_\eta k^2,\qquad A_\eta=1+2\log(1/\eta),\qquad
 \Delta_s\le K e^{-t/(2k)}\le\eta k^2.
\]

For \(Y=X^{1/k}\ge(2k)^{20}\), put \(b=\lfloor Y/2\rfloor\).
Each prime contributes a factor at most \(2b\) to the central binomial coefficient because each prime power adds at most one to its valuation.
Thus \(\pi(Y)\log Y\ge b\log4-\log(2b+1)\ge Y/3\).
Since \(Y\ge2^{40}\) gives \(\sqrt Y\ge6\log Y\), more than \(2k^3\) primes remain above \(\sqrt Y\).
At most \(k^2(k-1)\) can divide a nonzero product of the pairwise differences of \(k\) entries, by comparison with \(X^{k(k-1)/2}\).
Tuples with fewer than \(k\) values admit a padded list of \(k-1\) values, so their squared count costs at most \(k^{2(s+k)}X^{2k-2}\).
The count vectors of all classes together dominate the unrestricted vector coordinatewise.
Taking the Euclidean norm and squaring therefore permits overlap at cost at most \((1+2k^3(s+k)^k)^2\) times the largest class energy.

In a distinguished class, convexity on the free sum costs \(p^{2s-1}\), followed by \(p\) choices of the common residue \(a\).
Translation by \(-a\) is invertible on the equalities because the two tuple lengths agree.
The free powers vanish modulo \(p^j\) in coordinate \(j\).
There are at most \(p^{\sum_{j=1}^k(k-j)}=p^{k(k-1)/2}\) extensions of the resulting power sums to modulus \(p^k\).
Newton's identities for \(p>k\) fix the translated multiset modulo \(p\), giving at most \(k!\) orders.
The digit matrix has determinant \(\pm k!\prod_{i<l}(y_l-y_i)\), a unit even when one translated entry vanishes modulo \(p\).
Nonlinear digit terms are multiples of \(p^{2l}\) at stage \(l\ge1\), so each order lifts uniquely at every stage.
Since \(p^k\le X\), each lifted tuple has at most \((2X/p^k)^k\) representatives.

After division by \(p\), the free tuples have a prescribed integral difference of power sums on an interval of length at most \(\lceil X/p\rceil\).
Moving the interval to start at one makes a fixed triangular change of that difference.
The bound by \(J_s(\lceil X/p\rceil)\), with \(X^k\) first tuples, gives the power \(2k+E_s\) of \(X\) and the prime exponent
\[
 2s+k(k-1)/2-k^2-E_s=-\Delta_s .
\]
Thus \(p\ge X^{1/(2k)}\) gives the asserted recurrence.
Rounding the interval up costs at most \(2^{2s}\).
The total cost per step, including \(k!2^k\), the cover and the exceptional class, is \(\exp(O_\eta(k^2\log(2k)))\).
The trivial estimate at smaller \(X\), including one, costs at most \((2k)^{20kK}\).
The maximum in the recurrence charges that threshold once, so the logarithm of the final constant is \(O_\eta(k^3\log(2k))\).

For [the two averages](../../claims/Yin_C_G0917_v115.md#shifts), the first \(2s\)-th moment cancels the constant phase and gives weights \(H^{-2s}R(w)\) summing to one.
The second such moment gives \(I^{4s^2}\) bounded by the expansion with factor \(H^{-4s}\).
For every \(w\) the inner sum over \(w'\) is \(\left|\sum_{v=1}^H\mathrm e(\sum_j a_jw_jv^j)\right|^{2s}\ge0\).
This permits the first replacement by \(J_s(H)\) throughout the box.
Summing the box and taking absolute values before the second replacement gives (3), including the length bound at integral phases.
For \(V=sH^j\) and \(a=|a_j|\) in the closed window, at most \(2Va+2\) nearest integers occur.
On either side of one integer a first term costs at most \(2V+1\), and spacing \(a\) bounds the rest by \(O(a^{-1}\log(2V))\), assigning ties once.
The ratio to the trivial square is therefore
\[
 O\left(a+\frac{\log(2V)}V+\frac{\log(2V)}{aV^2}\right)
 \ll_\rho (\log H)^{3/2}H^{-j/2}\le H^{-j/3}
\]
eventually, absorbing the implied constant uniformly down to \(j=1\).
Both signs and rational coefficients are allowed.
The trivial squares cost at most \((3s)^{2k}H^{2K}\), canceling \(H^{-2K}\) from the normalized moments.
The selected orders save at least \(H^{\rho k^2/3}\) by their total weight.
At \(\eta=\rho/24\) the net exponent is at most \((2\eta-\rho/3)k^2=-\rho k^2/4\) before the logarithmic losses.
Those consume at most \(\rho k^2/8\) in the exponent since \(k\log(2k)=o(\log H)\) uniformly up to \(\sqrt{\log H}\).
The \(4s^2\)-th root permits \(c_\rho=\rho/(32A_{\rho/24}^2)\) for every fixed \(0<\rho\le1/2\).

### The progression and the order window in v119

Use \(r\) for the Taylor order and \(\ell\) for the current logarithmic scale, equal to \(L\) in v119 and \(L_j\) in the application.
Write \(G=e^{-\ell}\), \(M=T/G\), \(U=T/\ell\).
Throughout \(\ell^{5/4}\le T\le\ell^{3/2}\), we have \(\ell^{1/4}\le U\le\sqrt\ell\).
Integrating the exponential over each interval \([-u_i,u_i]\) gives \(|r_{n/d}|\le2m^2G e^{2T/d}\) on \([M,2M]\).
For \(D=\lceil8U\rceil\) the discarded sum in v119 is at most \(2m^2e^{-3\ell/4}(1+\log(2M))\).

Use \(\sigma=1/(40(m+1))\), \(h=\sigma/10\), \(H=\lfloor e^{h\ell}\rfloor\) and \(Q=D!\).
With \(B=\lceil e^{4\sigma\ell}\rceil\), two of the \(B^m+1\) simultaneous multiples occupy the same box of side \(1/B\) in turns.
Their positive index difference \(q_0\) gives \(q=Qq_0\) with
\[
 \log q\le D\log D+m\log B\le(4m\sigma+o(1))\ell<\ell/4,\qquad
 |\phi_i|\le2\pi Q/B\le e^{-3\sigma\ell}.
\]
The same \(q\) works at every start and order.
Conjugate labels have opposite residuals.
For a real label \(q_0\theta_i\in\pi\mathbb Z\) is within \(2\pi/B<\pi\) of \(2\pi\mathbb Z\), so its residual is zero.
For \(d\le D\), \(d\mid Q\) fixes divisibility and removes the integer turns after division by \(d\).
The \(1/d\) outside \(r_{(n+qs)/d}\) cancels the \(d\) from its reciprocal index, giving v119 (4) with real Taylor coefficients.

On \(|s|\le e^{\sigma\ell}\), \(q|s|/M=o(1)\) and \(|\lambda_i^\pm s|\le(e^{-3\ell/4}+e^{-3\sigma\ell})e^{\sigma\ell}=o(1)\).
The denominator has no zero there and the supremum for the stated starts is \(O_m(D e^{2T})\).
At degree \(k=\lceil10U/\sigma\rceil\) the Taylor tail through \(H^2\) costs \(O_m(D e^{-6T})\), since \((\sigma-2h)\ell(k+1)\ge8T\).
Also \(qH^2=o(M)\).

In [v119's normalization](../../claims/Yin_C_G0917_v119.md#orders), \(0\le\alpha\le1/4\) and \(2\sigma\le\beta_i\le1+\log(4/\sigma)/\ell\).
As some \(t_i=1\), this gives \(2/3\le B_*\le1/\sigma\).
For \(1\le n/M\le1+\zeta\), \(B_*U\le r\le(1+\zeta)B_*U\), \(\zeta=h/100\), the maximum of
\[
 (n/M)t_i-\alpha-(\beta_i-h)r/U
\]
lies in \([-\zeta,\zeta]\).
For the upper bound use \(t_i-\alpha\le(\beta_i-h)B_*\) and \(t_i\le1\).
For the lower bound take equality in the first inequality and use \((\beta_i-h)(r/U-B_*)\le\zeta(t_i-\alpha)\le\zeta\).
This suffices for (6) there.
For \(t_i<\sigma/4\) the expression is at most \((1+\zeta)\sigma/4-1.9\sigma(2/3)<-\sigma\).
Thus the loss relative to the maximum is at least a factor \(e^{\sigma T/2}\).
On \(E\), including equality at the cutoff, \(\Lambda_i=|\lambda_i|\).

After multiplying the coefficient by \(n r!/\omega\), the term of denominator order \(l\) divided by \(\Lambda_i^r\), apart from the initial exponential and weights, is bounded by
\[
 d^{-(r-l)}v_i^l,\qquad v_i=\frac{rq}{n\Lambda_i}\le\frac{4r}{\sigma T}=O_m(1/\ell).
\]
Here the coefficient includes \(r!/(r-l)!\le r^l\).
At \(d=1\) the terms with \(l>0\) cost \(O_m(1/\ell)\) on this scale and the negative exponential on \(E\) loses a factor \(e^{-2nu_i}\le e^{-\sigma T/2}\).
For \(d\ge2\) the sum is bounded by \((1/d+v_i)^r\le(3/4)^r\).
Since \(e^{\pm nu_i/d}\le e^{nu_i}\) and \(D(3/4)^r\le(8U+1)(3/4)^{2U/3}=o(1)\), the error after division by \(M_r(n)\) is uniformly additive, including at a cancellation of \(S_r(n)\).

### Variable phases, constants and counts

I checked [v119 (8)](../../claims/Yin_C_G0917_v119.md#phases) allowing the data, \(T,q,r\) and maximizing labels all to vary.
On a putative sequence of vanishing normalized squared norms, bounded list length and compact weight ranges allow a subsequence with fixed labels in \(E\), convergent weights and extended limits for every scaled radial and principal angular difference.
Finite limits in both coordinates define groups since the small angular representatives add consistently.
For different groups an angular separation with \(M|\theta_i-\theta_l|_{2\pi}\to\infty\) makes the normalized mixed term vanish by summation by parts.
Indeed \(A_iA_l\) has concave logarithm, lies in \([0,1]\) and has variation at most two, and the geometric partial sums cost \(O(1/|\theta_i-\theta_l|_{2\pi})\).
If \(M|u_i-u_l|\to\infty\), the smaller of the two reciprocal amplitude ratios bounds \(A_iA_l\).
Summing the two exponential tails costs at most \(2/(1-e^{-|u_i-u_l|})=o(M)\), independent of the crossing location.

Some fixed \(l\) on a subsequence attains amplitude one at \(\ge\zeta M/(2m)\) integers.
Within its group \(\phi_i-\phi_l=q\theta_{il}\) eventually, since both sides tend to zero and agree modulo \(2\pi\).
The difference of the two \(\lambda\)'s is \(O(q/M)\), while \(|\lambda_l|\ge\sigma qG/4\).
The ratio to power \(r\) therefore tends to one since \(r/T=O_m(1/\ell)\).
After factoring out the reference amplitude and phase, the group sum is uniformly \(F(n/M)+o(1)\) with the limiting exponents in v119.
Opposite signs have limiting coordinate differences of total absolute size at least one by the separation hypothesis.
Equal exponents thus add with the same sign, with limiting weights of modulus at least \(1/m\).
The Vandermonde system of derivatives precludes identical vanishing.
Removing neighborhoods of the finitely many zeros of total length below \(\zeta/(4m)\) loses at most \(\zeta M/(4m)+O(1)\) grid points.
The positive minimum elsewhere may depend on the subsequence and still contradicts convergence to zero, since the other group norms are nonnegative and all mixed terms vanish after normalization.
This proves uniform positivity with no effective constant required.

The order interval contains at least \(\zeta U/3\) integers eventually, all at least \(2U/3\) and below \(k\le11U/\sigma\).
Put \(b=\zeta\sigma/33\), so there are at least \(bk\) orders, each at least \(bk\).
By (8) and \(|S_r|\le m^2\), for some fixed \(a_0>0\) each order has at least \(a_0M\) starts with \(|S_r(n)|\ge a_0\).
Take \(a_0\le\zeta/4\) also for the shorter single-base interval below.
There are at most \(M\) starts, so at least \(\tau M\) have at least \(\tau k\) good orders for \(\tau=a_0 b/2\).
On these pairs the modulus of the normalized coefficient in v119 (7) lies between \(a_0/2\) and \(m^2+1\) eventually.
Hence
\[
 \big|\log |a_r(n)|+r\log H\big|
 \le4\zeta T+O_m(\ell+U\log(2U))+o(T)<\tfrac12 r\log H .
\]
This includes the factors \(n,r!\) and the floor in \(H\), since \(4\zeta=h/25\) and \(r\log H\ge(2h/3-o(1))T\).
Thus \(\rho=\tau b\) works in v115 before fixing the upper scale.
Choose \(0<c_0\le1\) with
\[
 \frac{h\sigma^2}{100c_0^2}>\max\{1,(\log4)/c_\rho\}.
\]
At \(T=c_0\ell^{3/2}\) the left side is the limit of \((\log H)/k^2\).
For smaller \(T\) in the preliminary range \(k\) can only decrease at fixed \(\ell\).
This gives both the degree condition and the saving \(1/4\) simultaneously.

The two absolute errors alter the average by \(o(1)\) since \(\mathrm e\) is \(2\pi\)-Lipschitz on the real axis.
The resulting modulus is at most \(1/3\).
If a fraction \(p_0\) of pairs gives distance at least \(1/6\), the real part is at least \((1-p_0)/2-p_0\), hence \(p_0\ge1/9\).
Each output and ordered pair determines the start by subtracting the common \(q\) times the product.
Thus at least \(\tau M/9\) distinct indices work regardless of repeated products.
This verifies [v119 (2)](../../claims/Yin_C_G0917_v119.md#density) for its full signed list, separation and divisor hypotheses, including suppressed terms and the endpoints of the \(\omega\) interval.

### Applying the proof to every dilation and offset

The application needs the proof of v119, since its displayed divisor sum alone omits possible divisors of \(jn\).
Take \(0<c\le c_0\delta^{3/2}\).
For every \(1\le j\le g^{-1+\delta}\), we have
\[
 G=jg\le g^\delta,\quad \delta L\le\ell=L_j\le L,\quad
 \ell^{5/4}\le cL^{3/2}=T\le c_0\ell^{3/2},\quad M=N_j\ge T g^{-\delta}
\]
eventually, and \(0\le\log j\le L\le T/4\) gives the required \(\omega=1/j\).
The powered list has positive weights one, retaining all occurrences.
Its leading phases at integer \(n\) may coincide without any separation condition.

For \(d\mid jn\) the denominator in (2) is \(jn\) and the phase is that of the original power \(jn/d\).
Keep \(\Theta_i=j\arg\beta_i\) before division, since reducing it modulo \(2\pi\) first can change that phase when \(d\nmid n\).
Changing a lift by a full turn changes \(q\Theta_i\) by a multiple of \(2\pi Q\), so the box argument still works.
For \(d\le D\), \(d\mid j(n+qs)\) is equivalent to \(d\mid jn\), and the residual phase at the shift is exactly \(e^{\mathrm i s\phi_i/d}\) for integral \(s\).
Conjugate original labels give conjugate terms for real \(s\), even if their powers become real.
For a negative real original label the initial phase is \((-1)^{jn/d}\) and the residual is zero.
Thus real coefficients persist, including when a powered real base conceals the original sign.
All \(d>1\) retained in this larger divisor set satisfy the preceding suppression estimate.
The first divisor still gives exactly \(S_r(n)\) for the powered list.

For the single positive exterior occurrence set \(x=n+a/j\) for any integer \(0\le a<j\).
Now \(\omega/x=1/(jn+a)\), and \(xG/d=(jn+a)g/d\).
All phase factors equal one, so \(q=Q\) suffices.
For \(d\le D\) the test \(d\mid jn+a\) is invariant under the same shift of \(n\).
In both applications the tail at any output \(n'\in[M,2M]\) is bounded by
\[
 O_m\left(\omega G e^{(2T+G)/D}(1+\log(jn'+a))\right)
 =O_m\left(g e^{\ell/4+o(1)}(1+L)\right)=o(1),
\]
taking \(a=0\) for general lists.
This uses the divisors of the actual integer, including any from \(j\).

At the offset starts \(M\le n\le(1+\zeta/2)M\) we have \(1\le x/M\le1+\zeta\) uniformly since \(a/j<1\).
The denominator and coefficient estimates apply with \(x\) throughout and the single normalized leading term has modulus one at every selected order.
There are at least \(\zeta M/4\) such integer starts eventually.
In both cases the outputs satisfy \(M\le n'\le(1+\zeta)M+qH^2<2M\), so \(jn'+a\le2N+j<3N\).
The offset statement counts \(n'\) in the original cofactor interval.
The estimates are uniform as \(\ell\ge\delta L\to\infty\), so \(\epsilon=\min\{1/12,\tau/9\}\) works after the angular transfer and an eventual decrease of the threshold for \(g\).
No intersection of the sets of successful starts is required.
The Salem signature has the single positive exterior occurrence and unit constant term.
Several exterior occurrences can acquire different translation phases at a common powered frequency, so the multiple argument gives no general offset assertion.

### Linked coefficients and deletions

In (3), writing \(s_{jn/\ell}/(jn)\) as \(1/\ell\) times the inverse divisor expansion at \(jn/\ell\) gives the coefficient of \(y_{jn/d}/d\) as \(\sum_{\ell\mid(d,R)}\mu_{\rm M}(\ell)\).
It selects exactly \(d\mid n\) prime to \(j\), including \(j=1\) with \(R=1\).
For the full [v112 product](../../claims/Yin_C_G0917_v112.md#data), reflection commutes with positive integral powers.
At positive frequency \(n\) the log-modulus of \(1-\alpha z\) has Fourier coefficient \(-(\alpha')^n/(2n)\) under reflection because the exterior factor changes the boundary logarithm only by a constant.
For a circle root radial limits give the same coefficient by square summability of \(1/n\) and pointwise convergence off the root.
The exponent \(\mu_{\rm M}(\ell)j/\ell\) on the substitution \(z^\ell\) gives, after multiplication by \(-2/j\), the correction
\[
 \sum_{l\mid n}\frac{l c_l}{n}\sum_{\ell\mid(n/l,R)}\mu_{\rm M}(\ell).
\]
This is the asserted restricted divisor sum with the plus sign.
Projection to directions also commutes with powering and fixes all correction bases, giving the signed direction powers divided by \(jn\).
The polynomial interpretation uses finitely supported corrections.
The coefficient inequalities allow any integer sequence and use only finite divisor sums.
The full choice of primes dividing \(j\) in the product is independent of the set used for deletion.

Put \(M=N_j\) and let the retained indices avoid every prime in \(\mathcal S\).
At most \(2M\sum_{q\in\mathcal S}1/q\le\epsilon M/2\) indices are lost, including when the set depends on the input or meets \(\mathcal Q\).
Every divisor of a retained index is retained.
The inverse kernel is \(\mathbf1_{(d,j)=1}\mu_{\rm M}(d)/d\) by divisor convolution, and \(|y_{jn}+c_n|\ge|\theta_{jn}|\).
There are at least \(\epsilon M/2\) retained rows with this lower bound at least \(\epsilon\).
For fixed \(l\) the column \(M/l\le d\le2M/l\) has at most \(2M/l\) terms, each of weight at most \(l/M\), including both endpoints.
Thus the retained first sum in (4) is at least \(\epsilon^2 M/4\).

Write \(Z(t)=\sum_{d\ge1}d^{-t}\) for \(t>1\).
For \(1<p<\infty,\ 0<\lambda<p-1\), put \(v=1-\lambda/(p-1)>0\).
The total of \(\sum_{d\mid n}d^{-v}\) through \(2M\) is at most \(2M Z(1+v)\), leaving at least \(\epsilon M/4\) good retained rows with this divisor sum at most \(8Z(1+v)/\epsilon\).
Hölder gives there
\[
 \epsilon^p\le (8Z(1+v)/\epsilon)^{p-1}
       \sum_{d\mid n}d^{-1-\lambda}|x_{n/d}|^p ,
\]
using \(-p+v(p-1)=-1-\lambda\) and enlarging a nonnegative sum.
On each column \(d^{-\lambda}\le(l/M)^\lambda\), so the same column bound proves the weighted estimate.
On \((2^{-i}M,2^{1-i}M]\), \(i\ge0\), the weight is at most \(2^{(1-i)\lambda}\), a summable sequence.
This proves the octave assertion without counting an endpoint twice or requiring the maximizing octave to be the last one.
The argument uses both strict restrictions on \(\lambda\).

For rounding, \(|y_k|\le\deg(P)\tau(k)/k\le2\deg(P)/\sqrt{k}\) by pairing the \(\tau(k)\) divisors, so the corrections have finite support for each input.
Each \(d\)-summand on a prefix through \(B\) has norm at most \((B/d)^{1/p}/(2d)\).
Summation gives the stated upper bound for every finite \(p\ge1\), also after deletion.
At \(p=1\) taking \(\eta=\epsilon^2/(4Z(2))\) loses at most \(\epsilon^2 M/8\) through \(\eta M\).
The remaining first moment is at least \(\epsilon^2 M/8\).
For \(p>1\), Hölder on at most \(2M\) indices gives a lower bound \((\epsilon^2 M/8)^p/(2M)^{p-1}\) for the sum in (5), with the same \(\eta\) for all finite \(p\).
There is no uniform upper or comparable localization claim for unrestricted corrections.

### Sparse representations

For \(j=1\) a finite signed cyclotomic product gives integral, finitely supported \(c_l\) by factoring \(1-z^l\) and applying Möbius inversion.
The angular \(nx_n\) is the corresponding signed power sum of directions.
Reversal conjugates directions and preserves each real input multiset.
The signed nonzero divisor agrees with that of the proposed sparse quotient since common factors cancel and the scalar and monomial have no effect there.
Its two polynomials may be complex.

After removing zero roots take a polynomial of degree \(D_0\) with \(h_0\) nonzero terms.
On a root-free ray a rotation makes the real part a nonzero real polynomial with at most \(h_0\) terms.
It has at most \(h_0-1\) positive zeros, so the net argument change is bounded by \(h_0\pi\) from at most \(h_0\) half-plane intervals.
For a sector of opening \(w\) the outer and inner changes tend to \(D_0w\) and zero respectively.
The positive contour counts multiplicity directly by factoring the polynomial.
For each nonzero root between the two circles the ray from that root radially outward crosses the contour once positively on the outer arc exactly when its direction lies inside the sector, and otherwise misses it.
The two radial errors thus give absolute discrepancy at most \(h_0\).
Taking limits from the appropriate sides of the finitely many root rays includes half-open arcs, with empty and full arcs immediate.
Constants have zero discrepancy.

Subtracting the two counts costs at most the combined support \(k\).
On the circle of length one let \(A(t)\) be the cumulative signed mass on \([0,t)\) after subtracting the total mass times uniform measure.
Then \(|A|\le k\), and periodic differentiation includes any atom at zero.
For \(n>0\), \(2\pi\mathrm i n\widehat A(n)=\overline{nx_n}\) with the negative Fourier sign.
Consequently \(\sum_{n\ge1}|x_n|^2\le4\pi^2k^2\) by orthogonality.
Using (4) at \(p=2,\lambda=1/2,\delta=1/2\) gives \(k^2\gg_m L^{3/2}/g\) for sufficiently small \(g\).
When also \(g<1/(2k)\), \(L>\log(2k)\) and \(\mu\ge g\) give (6).
In the complementary small range use boundedness of \((\log(2k))^{3/2}/k\) for \(k\ge2\), and above the smallness threshold use \(\mu\ge g\) again.
For the Salem comparison with no additional positive-measure factor the lower bound on \(k\) gains a factor \(L^{1/4}\) over [v13](../../claims/Yin_C_G0917_v13.md#support).
The denominator counts in full.
Neither a positive gap uniform in \(k\) nor an estimate uniform in the exterior count follows, so the [unrestricted Task](../../tasks/Yin_T_G0001_v1.md#contract) remains outside this finding.

### Earlier evidence and source scope

After the independent calculations I checked the [v115 decision](../../claims/Yin_C_G0917_v115.md#decision-polynomial-product-shifts) and [v119 decision](../../claims/Yin_C_G0917_v119.md#decision-positive-density-at-power-three-halves) against [R1704](Yin_R_G1704_v1.md#finding) and [R1708](Yin_R_G1708_v1.md#finding).
The first 9,969 bytes of v115 and 12,588 bytes of v119 match the respective candidate digests in those findings.
The appended assessments leave those proofs intact.
The new divisor and offset arguments in v120 require the separate checks above.

I compared the used interfaces with [R1522](Yin_R_G1522_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1701](Yin_R_G1701_v1.md#finding), [R1703](Yin_R_G1703_v1.md#finding), [R1104](Yin_R_G1104_v1.md#fixed-template-whole) and [R1250](Yin_R_G1250_v1.md#finding).
The v112 proof through line 207 matches R1701.
During review v114 line 9 was narrowed to the full correction and the [assessment](../../claims/Yin_C_G0917_v114.md#decision-simultaneous-index-count) was added.
Restoring just the former line 9 in memory reproduces the R1703 digest through line 200.
The objection there concerns a proper subset of the primes in the linked product.
Here all primes dividing \(j\) enter with normalization \(j\), also when some are used for deletion.
Only the coefficient conventions and their elementary identities are used from v114 and v112.
The proof above verifies them for the entire input polynomial, including multiplicities and the empty prime set for \(j=1\).
The argument requires no degree preservation, irreducibility, divergence estimate or population bound.

I found the source evidence adequate for these uses.
I checked [MV25, §24.1, pp. 41–46](../../literature/pdf/MV25.pdf#page=49), including (24.3), Lemma 24.2(b) with \(p>k\) and Lemma 24.4 with distinct residues and moduli \(p^j\).
The latter credits Linnik.
Theorem 24.5 with \(x=X,\ r=1+t\) also has sufficient defect and logarithmic cost, since \(k^2(1-1/k)^r/2\le\eta k^2\) and \(r=O_\eta(k)\).
For KMS22, arXiv:2001.03380v4, Lemma 2.5 on pp. 6–7 and reference 12 on p. 28, I used the [recorded source inspection](Yin_R_G1704_v1.md#finding) for the Korobov attribution and comparison with unit weights, length \(H\) and moment \(s\).
The denominator \(\lfloor1/|a_j|\rfloor\) with numerator \(\operatorname{sgn}(a_j)\) has error at most the reciprocal denominator squared on the selected orders, and denominator one suffices elsewhere.
The local estimates import no quantitative bound from those comparisons.

The [EPF26 statement on p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) matches the simultaneous box argument in turns before multiplication by \(Q\).
I checked [Sha23, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) for the holomorphic disk estimate and [Keh25, Theorem 1.40 and Lemma 1.44, pp. 11–12](../../literature/pdf/Keh25.pdf#page=11) for finite sequences extended by zero.
For the support estimate [Keh25, Lemmas 5.20 and 5.27, pp. 54–55](../../literature/pdf/Keh25.pdf#page=54) give Bessel for the orthonormal frequencies and Parseval on their closed span.
I accept these standard inputs at statement scope.
The [AF14 source check](../literature/AF14/readme.md#positive-roots) supplies Descartes' bound for the real polynomials on the rays.
I checked the attribution to Hayman in [Hru13, Theorem 1.3, p. 405](https://theoryofcomputing.org/articles/v009a010/v009a010.pdf#page=3), which states the open-sector estimate with error at most the term count minus one for complex polynomials with nonzero constant term.
The direct contour count above suffices with the term count and verifies the boundary convention.
I used [Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [p. 335](../literature/Smy08/Yin_U003.md#smy08-salem-number) through the retained units for total logarithmic measure and the Salem definition.
I did not inspect Hayman's original paper, re-audit complete external proofs, determine priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v120 statement](../../claims/Yin_C_G0917_v120.md#statement) | Full hypotheses, both choices, simultaneous constants and intervals, all specified residues, Salem case, signed cyclotomic invariance and scope of the consequences. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Integer Euler list, rounding including ties, exterior trace difference and uniform transfer through three times the common cutoff. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Every dilation in (1), (2), preliminary range, enlarged divisor set, lifted phases, real coefficients, uniform errors, order sums and counts. |
| [Finding](#finding) | [v120 offsets](../../claims/Yin_C_G0917_v120.md#offsets) | All residues for one positive exterior occurrence, fractional starts, small divisors, common shifts and both endpoints. |
| [Finding](#finding) | [v120 consequences](../../claims/Yin_C_G0917_v120.md#consequences) | Identity (3), finite product and arbitrary sequence conventions, all three bounds (4), permitted deletions, rounded localization (5) and dependence on the exponents. |
| [Finding](#finding) | [v120 support](../../claims/Yin_C_G0917_v120.md#support) | Whole proof of (6), signed directions, sector and Fourier constants, both polynomials, all measure ranges, comparison and limits. |
| [Finding](#finding) | [v119 statement](../../claims/Yin_C_G0917_v119.md#statement) | Full signed hypotheses, positive specialization, separation, weights, divisor choices and uniform conclusion. |
| [Finding](#finding) | [v119 progression](../../claims/Yin_C_G0917_v119.md#progression) | Entire preliminary range, common shift, phases, tail, analytic expansion and both absolute errors. |
| [Finding](#finding) | [v119 orders](../../claims/Yin_C_G0917_v119.md#orders) | Window, maxima, normalization, falling factorials and uniform suppression for every nonleading divisor. |
| [Finding](#finding) | [v119 phases](../../claims/Yin_C_G0917_v119.md#phases) | Uniform mean square for varying lists and orders, mixed terms, limiting exponents and signs. |
| [Finding](#finding) | [v119 density](../../claims/Yin_C_G0917_v119.md#density) | Coefficient weight, parameter order, quantitative saving and multiplicity of product shifts. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Whole real polynomial estimate, admissible degrees and weights, uniform constants, method and applicability. |
| [Finding](#finding) | [v115 mean](../../claims/Yin_C_G0917_v115.md#mean) | Difference counts, prime supply, cover and induction parameters. |
| [Finding](#finding) | [v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | All moduli, nonsingular lifts, representatives, remaining intervals, defect and accumulated loss. |
| [Finding](#finding) | [v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Both moments, positivity, geometric factors, coefficient endpoints and final exponent. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial division and uniqueness only. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Signed reflection, radial projection, inverse operators and boundary Fourier conventions. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Rounding convention, ties, finite corrections and integer shifts. |
| [Finding](#finding) | [v114 energy](../../claims/Yin_C_G0917_v114.md#energy) | Full prime set and coefficient identity in (4) only. |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | Power lists, multiplicities and full substituted correction in (1), with the extensions verified in v120. |
| [Finding](#finding) | [v112 prefix](../../claims/Yin_C_G0917_v112.md#prefix) | Divisor convention and sign in (8) only. |
| [Finding](#finding) | [C879 v1 sector](../../claims/Yin_C_G0879_v1.md#angular-count) | Direct sector proof for complex sparse polynomials, both errors, multiplicities and endpoint limits. |
| [Finding](#finding) | [v13 angular interval](../../claims/Yin_C_G0917_v13.md#bands) | Earlier Salem scale for comparison only. |
| [Finding](#finding) | [v13 support](../../claims/Yin_C_G0917_v13.md#support) | Signed cumulative count, Fourier normalization, sparse ratios and comparison with no additional positive-measure factor. |
| [Finding](#finding) | [Salem signature](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique positive exterior conjugate, reciprocal pair and remaining unit-circle conjugates. |
