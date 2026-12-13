---
author: Yin
---

# Independent whole-proof review of C917 v122 on corrections at all divisors

## Finding

**I recommend acceptance of (2) for the full class (1), including every quotient (7).**
I found no missing mathematical premise or necessary proof repair.
The lower bound and the smallness threshold for \(g\) depend only on \(\alpha,\delta,m\).
The abstract statement allows either projection throughout.
The exact identity in line 190 for the boundary logarithm uses **reflection**.
This suffices for (7).
This finding makes no adoption or Task decision.

At 2026-12-13T10:01 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I inspected all 203 lines of the [working candidate](../../claims/Yin_C_G0917_v122.md#statement), 12,528 bytes, SHA-256 `C2440379F7C05A0FCDC0887B7845BBE4A462562C6E5FFF558694F809CBCB5035`, separately identified from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I took no part in development or repair and had no proposer discussion.
I received the fixed input and review instructions, reconstructed the proof and its required dependency arguments before consulting their review findings, then compared the relevant decisions, bindings and source evidence.

### Scope and arithmetic of the input

The hypotheses of [v121](../../claims/Yin_C_G0917_v121.md#statement) give \(1\le j\le g^{-1+\delta}\) integral, \(\mu\le g^\alpha\), fixed \(0<\alpha\le1,\ 0<\delta<1\) and a fixed positive integer \(m\).
Counting multiplicity, the set \(E\) of labels with \(a_i=\log|\beta_i|/g\ge\alpha/8\) contains a maximizer and has size at most \(m\).
Equality at the threshold counts.
There is no uniform bound assumed for the remaining exterior count.
The constant coefficient of modulus one gives nonzero roots and \(\sum_i|\log|\beta_i||=2\mu\).
Both modified lists are closed under conjugation, so their traces and Euler coordinates are real.
No degree, irreducibility or separation condition enters.

Write \(K_j\) for the operator on \(x\) in (1) before subtracting \(y_{jl}\), and \(J_j\) for the same sum with Möbius weights replaced by one.
Their composite has kernel \(\mathbf1_{(r,j)=1}r^{-1}\sum_{d\mid r}\mu_{\rm M}(d)=\mathbf1_{r=1}\) in either order, also on a prefix.
In particular the linked input of v121 gives \(K_jx(l)=y_{jl}+c_l\).
For the present proof one needs the integrality of \(f_{jl}\) separately.
The reversal \(F_1\) belongs to \(1+z\mathbb Z[[z]]\).
In [v22's recursion](../../claims/Yin_C_G0917_v22.md#euler), removing previous factors leaves an integral series whose coefficient at order \(r\) is minus the next exponent \(e_r\), even with negative powers.
Comparing \(-zF_1'/F_1\) in the two products gives \(t_k=\sum_{r\mid k}r e_r\), whence \(f_k=e_k\).
This concerns the original polynomial at the full index \(k=jl\).

### All numerator and denominator choices in (7)

Each \(F_i\) is integral by symmetry in the roots with multiplicities, even when powers coincide.
Every \(\ell\mid\operatorname{rad}j\) divides \(j\).
The factor \(F_{j/\ell}\) goes into \(U\) for positive Möbius sign and into \(V\) for negative sign.
At every \(b\mid j\), including nonsquarefree \(b\), the numerator and denominator receive \(A_b(z^b)\) and \(B_b(z^b)\), respectively, each to the positive integral power \(j/b\).
Both polynomials have constant one.
Common factors within or across rows and with the powered factors are harmless.
For example, the difference of the two logarithmic Mahler measures is \(j\mu\prod_{p\mid j}(1-1/p)>0\), since each \(F_i\) contributes \(i\mu\) and substituted cyclotomic factors contribute zero.
No additional bound on the degrees or the measures of \(U,V\) enters (2).

With probability arclength and coefficient against \(z^{-n}\), a factor \(1-\gamma z\) contributes \(-(\gamma^\flat)^n/(2n)\) to the positive coefficients of its log modulus, where \(\gamma^\flat=\gamma/\max(1,|\gamma|)^2\).
Outside the unit disk this follows from \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
Inside, take the real part of the logarithm series.
At radius one the radial series converges in \(L^2\) by square summability and pointwise away from the zero, identifying the same coefficient.
Thus zeros, poles and removable coincidences on the boundary cause no difficulty for the finite signed sum almost everywhere.
Conjugation makes the coefficients real.

Reflection commutes with powering.
For the uncorrected product the normalization \(-2/j\) gives
\[
 x_n^{(0)}
 =\frac1{jn}\sum_{\ell\mid\operatorname{rad}j}\mu_{\rm M}(\ell)s_{jn/\ell}
 =\sum_{d\mid jn}\frac{y_{jn/d}}d
           \sum_{\ell\mid(d,\operatorname{rad}j)}\mu_{\rm M}(\ell)
 =J_j(y_{j\,\cdot})(n).
\]
Indeed expanding \(s_r/r=\sum_{u\mid r}y_{r/u}/u\) at \(r=jn/\ell\) gives \(d=\ell u\).
The surviving \(d\) are prime to \(j\) and hence divide \(n\).
This verifies [v120 (3)](../../claims/Yin_C_G0917_v120.md#consequences) with all primes of \(j\) and no count restriction.
Direction powers give its angular counterpart, which need not equal the coefficients of the actual boundary logarithm.

For [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) one can cancel each row first and normalize the sign at order one.
Equivalently, inversion of \(1-z^r=\prod_{s\mid r}\Phi_s^*(z)\), with \(\Phi_1^*=1-z\) and the other factors monic, gives the finite signed integers \(c_{b,s}\) without any coprimality assumption.
The empty row gives zeros.
At \(n=bsd\) the binomial of index \(s\) contributes \(c_{b,s}/(bd)\) to \(x_n\), since the harmonic is \(d\) and \((j/b)/j=1/b\).
A denominator reverses the sign.
For \(b\nmid l\) the entire row vanishes at every \(l/a\) with \(a\mid l\).
Otherwise grouping the inversion index \(a\) and harmonic \(d\) by \(r=ad\) gives
\[
 (K_j x^{(b)})(l)
 =\sum_{r\mid l/b}\frac{c_{b,l/(br)}}{br}
                  \sum_{\substack{a\mid r\\(a,j)=1}}\mu_{\rm M}(a).
\]
The inner sum is one exactly when every prime of \(r\) divides \(j\), including \(r=1\), and zero otherwise.
Then \(br\mid l\) with all its primes in \(\mathcal Q\), so \(br\mid l_{\mathcal Q}\) even when \(b,r\) share primes.
For example, with \(j=12,\ A_4=1-z\) and all other corrections trivial, the row at \(l=24\) gives \(1/24\), whose denominator exceeds \(\gcd(l,j)\).
At \(120\) its two terms \(1/120\) and \(-1/(5\cdot24)\) cancel.
All rows land in the same additive subgroup of (1).
There is no loss depending on their number, sizes or common factors.
Independence means free choices on both sides at every divisor, with no assertion of uniqueness of the presentation.
For \(j=1\) the sole row gives the usual integral correction after inversion.
For \(j=p^r,\ r\ge1\), keeping just the row at one gives precisely \(A^jF_j\) and \(B^jF_{j/p}\), with no compulsory substitution at \(p\).

### The two scales and the step in v121

A failure of the uniform lower bound produces a sequence with \(g\to0^+\) and \(W/L\to0\) for \(W=W_M(x)\), by taking the proposed lower constant and the threshold for \(g\) both tending to zero.
Here \(Le^{\delta L}\le N\le Le^L\), \(\log(2N)=O(L)\), and \(jn\le4Le^L\) through \(M\).
For \(B=\prod_{p\le Z}p^Z\) choose the largest positive integer \(Z<K\) with \(B\le\sqrt{L/(W+1)}\).
It exists eventually and tends to infinity since every fixed positive integer becomes eligible.
It gives \(1\le B\le\sqrt L\) and \(B(W+1)\le\sqrt{L(W+1)}=o(L)\).
The proof uses the entire squarefree product \(R=\prod_{Z<p\le K}p\), including primes outside \(j\).

With \(\sigma=\delta/(40(m+1)),\ h=\sigma/10,\ D=\lceil8/\alpha\rceil\), take \(Q=D!\prod_{p\le K}p\).
The primes in \((u,2u]\) divide \(\binom{2u}u\le4^u\).
Dyadic summation as in [v16](../../claims/Yin_C_G0917_v16.md#progression) gives \(\log Q\le\log(D!)+2K\log4\), so \(c_1=\sigma/(8\log4)\) suffices for \(\log Q\le\sigma L/2\) eventually with \(K=\lfloor c_1 L\rfloor\).
Thus \(R\le N^{1/10}\) and \(\kappa\ge1/R\) imply
\[
 \frac{LR\log(2N)}{\kappa N}\ll L^2N^{-4/5}=o(1).
\]
No lower bound independent of \(L\) on the retained density is used.
Indeed \(2^Z\le B\) eventually gives \(Z=O(\log L)\).
In the product for \(\kappa\) the inverse Euler product through \(K\) dominates \(\sum_{n\le K}1/n\), while that through \(Z\) is at most \(2\prod_{3\le u\le Z,\ u\ {\rm odd}}(1-1/u)^{-1}=O(\sqrt Z)\) by summing \(1/(u-1)\) in the logarithm.
Thus \(\kappa\ll\sqrt Z/\log K\to0\) for this selection.

I checked [v121 (3)–(4)](../../claims/Yin_C_G0917_v121.md#phases) before scaling.
For reflection, the change from an exterior occurrence at power \(jn/d\), divided by \(jn\), has modulus at most \(2ga_i e^{jnga_i/d}/d\) by integration.
For \(N\le n\le4N\), either \(a_i<\alpha/8\) or \(d>D\) gives \(jnga_i/d\le\alpha L/2\).
Each omission costs at most \(2\mu e^{\alpha L/2}(1+\log(jn))=O(Le^{-\alpha L/2})\).
The reflected radius of every occurrence is \(e^{-|\log|\beta_i||}\).
Using \(1-e^{-x}\le x\) for \(x\ge0\), the angular change adds at most \(2\mu(1+\log(jn))=O(Le^{-\alpha L})\).
Both errors remain \(o(1)\) after multiplication by \(B\).
This use of [v120](../../claims/Yin_C_G0917_v120.md#arithmetic) needs only the mass bound on the discarded labels.

In [v119's box construction](../../claims/Yin_C_G0917_v119.md#progression) use \(T=\lceil e^{4\sigma L}\rceil\) arcs in each coordinate of \(j\vartheta_i/(2\pi)\).
Two of the multiples from zero to \(T^{|E|}\) occupy one box.
Multiplying their positive index difference by \(Q\) gives
\[
 R\mid q,\quad \log q\le (4m+1/2)\sigma L+o(1)<\delta L/4,\qquad
 |\phi_i|=|qj\vartheta_i-2\pi Q l_i|\le2\pi Q/T\le e^{-3\sigma L}.
\]
Real residuals vanish already before multiplication by \(Q\), since a multiple of \(\pi\) within \(2\pi/T<\pi\) of \(2\pi\mathbb Z\) belongs to that lattice.
Conjugate residuals can be opposite.
For \(d\le D\) we have \(d\mid Q\), so \(d\mid j(n+qs)\) exactly when \(d\mid jn\), even if \(d\nmid n\).
The phase after division uses the original lift and \(Q l_i s/d\in\mathbb Z\).
In particular a negative real label starts with sign \((-1)^{jn/d}\).
The analytic approximant therefore has real Taylor coefficients.

Writing \(\lambda_i^\pm=\pm qjg a_i+\mathrm i\phi_i\), with \(\lambda_i=\lambda_i^+\), gives
\[
 \alpha qjg/8\le|\lambda_i^\pm|\le e^{-3\delta L/4}+e^{-3\sigma L}\le e^{-2\sigma L},
 \qquad qH^2/N\le e^{-(3\delta/4-2h)L}/L\le e^{-\delta L/2}.
\]
For \(N\le n\le3N\) the disk \(|s|\le e^{\sigma L}\) has \(q|s|/n=o(1)\) and \(|\lambda_i^\pm s|\le e^{-\sigma L}\).
There is no pole, and \(jng\le3L\) bounds the analytic expression by \(O_{\alpha,m}(e^{3L})\).
For \(H=\lfloor e^{hL}\rfloor,\ k=\lceil10/\sigma\rceil\), the geometric tail of the Cauchy estimates through \(H^2\) is \(O_{\alpha,m}(e^{(3-(k+1)(\sigma-2h))L})=O_{\alpha,m}(e^{-5L})\).
All integral shifts \(0\le s\le H^2\) land through \(M\), so
\(B(f_{j(n+qs)}-y_{j(n+qs)})=BP_n(s)+o(1)\) uniformly.

### Fourier estimate on the exact sieve

On any interval a complete period has \(\varphi(R)\) allowed residues and at most two partial periods cost \(O(R)\), giving (3) with arbitrary endpoints.
For (4) take frequencies in turns with \(N\|\xi\|\to\infty\) and split the complete periods at multiples of \(R\).
The normalized bound after dividing by \(\kappa N\) is, up to \(O(R/(\kappa N))\) and absolute constants,
\[
 \min\{1,R/(N\|R\xi\|)\}
 \left|\frac1{\varphi(R)}\sum_{\substack{0\le r<R\\(r,R)=1}}\mathrm e(r\xi)\right|,
\]
using one for the minimum at resonance.
For \(\|R\xi\|\ge\sqrt{R/N}\) the complete periods contribute \(O(\sqrt{R/N})\) after normalization.
Otherwise replacing \(\xi\) in the residue average alone by \(b/R\) with \(b\) nearest to \(R\xi\) costs at most \(2\pi\sqrt{R/N}\).
For squarefree \(R\), Chinese remaindering permutes nonzero residues at each prime by a unit.
The local normalized sum is one if \(p\mid b\) and \(-1/(p-1)\) otherwise.
If \(R\nmid b\), a nonconstant factor with \(p>Z\) gives modulus at most \(1/(Z-1)\) for the product.
If \(R\mid b\), then \(\|R\xi\|=R\|\xi\|\) and the progression costs \(O(1/(N\|\xi\|))=o(1)\).
This includes \(R=1\).
The bounds apply to every subinterval with the same errors, as needed for partial summation.

### Quadratic term and the shrinking density

In [v121 (5)](../../claims/Yin_C_G0917_v121.md#quadratic), \(B_i=-\log|\lambda_i|/L\) is at least \(2\sigma\), at most \(1+\log(8/\alpha)/L\), and at most one for a label of depth \(g\).
The maximum \(F(t)\) of the lines \(a_i t-1-2B_i\) for \(i\in E\) is strictly increasing and one-Lipschitz, with values at most \(-4\sigma\) at one and at least zero at three.
Hence \(F(t_0)=-2h\) gives \(t_0-1\ge4\sigma-2h,\ 3-t_0\ge2h\).
Throughout \(I=[t_0-h/4,t_0+h/4]\) the range lies in \([-9h/4,-7h/4]\).
With \(t=n/N\), \(U(n)=\max_{i\in E} e^{jnga_i}|\lambda_i|^2\) satisfies \(\log(U(n)/(jn))=LF(t)-\log L-\log t\).

After removing the initial exponential and \(1/(jn)\), twice the quadratic coefficient is
\[
 (\lambda_i^\pm/d)^2-2(q/n)\lambda_i^\pm/d+2(q/n)^2 .
\]
Since \(q/(n|\lambda_i|)\le8/(\alpha L)\), the last two terms at \(d=1\) cost \(O_{\alpha,m}(1/L)\) after normalization by \(U(n)\).
The displayed polynomial factor is \(O_\alpha(|\lambda_i|^2)\).
For \(d\ge2\) or the negative exponential the initial modulus relative to \(e^{jnga_i}\) is at most \(e^{-jnga_i/2}\le e^{-\alpha L/16}\).
These terms cost \(O_{\alpha,m}(D e^{-\alpha L/16})\) in total after normalization.
Thus \(2jn[s^2]P_n/U(n)=S(n)+o(1)\), where
\[
 S(n)=\sum_{i\in E}A_i(n)e^{\mathrm i jn\vartheta_i}
                    (\lambda_i/|\lambda_i|)^2,\qquad
 A_i(n)=e^{jnga_i}|\lambda_i|^2/U(n).
\]
The normalized error here controls the unscaled coefficient first.
The separate absolute approximation above controls the scaled phase values.

A lower bound for the unsieved square sum alone would allow all useful starts to be lost.
For a putative vanishing square sum on the sieve divided by \(\kappa N\), pass to fixed labels and simultaneous extended limits of \(N\Delta_{ir}\) and \(N\theta_{ir}\), where
\(\Delta_{ir}=jg(a_i-a_r)\) and \(\theta_{ir}\) represents \(j(\vartheta_i-\vartheta_r)\) modulo \(2\pi\) in \((-\pi,\pi]\).
Joint finiteness defines groups since small angle representatives add exactly eventually.
Each \(A_iA_r\le1\) is log-concave, its logarithm being affine minus twice a maximum of affine functions.
Its variation is at most two.
For \(N|\theta_{ir}|\to\infty\), (4) with \(\xi=\theta_{ir}/(2\pi)\) and summation by parts therefore give a mixed sum \(o(\kappa N)\).
For \(N|\Delta_{ir}|\to\infty\) use the smaller of the two reciprocal amplitude ratios to bound the product by
\[
 \exp\big(-|n\Delta_{ir}+2\log(|\lambda_i|/|\lambda_r|)|\big).
\]
This majorant has variation at most two and integral at most \(2/|\Delta_{ir}|\) in the start variable.
By (3) and partial summation its restricted sum is \(O(\kappa(1+|\Delta_{ir}|^{-1})+R)=o(\kappa N)\) regardless of the crossing location.
These two checks cover every pair from different groups.

Equation (3) gives \(h\kappa N/2+O(R)\) eligible starts on \(I\).
Some fixed \(r\) on a subsequence has \(A_r=1\) at least \(h\kappa N/(4m)\) times.
In its group \(q\theta_{ir}\) and \(\phi_i-\phi_r\) agree modulo \(2\pi\) and are both \(o(1)\), so they coincide eventually.
Thus \(\lambda_i-\lambda_r=O(q/N)\) while \(|\lambda_r|\ge\alpha qL/(8N)\).
On those maximizers, dividing the group sum by the full unit phase of \(r\) leaves
\[
 \sum_{i\ {\rm in\ group}}(\lambda_i/\lambda_r)^2
                  \exp(n(\Delta_{ir}+\mathrm i\theta_{ir}))
 =\sum_{i\ {\rm in\ group}}\exp(z_i n/N)+o(1),
 \qquad z_i=\lim N(\Delta_{ir}+\mathrm i\theta_{ir}).
\]
Convergence is uniform for \(n/N\in I\) since all such arguments stay in \([1,3]\).
The limiting function at zero equals the group size, including coincidences.
Its finitely many zeros in \([1,3]\) can be covered by fixed intervals of total length below \(h/(8m)\), losing at most \(h\kappa N/(8m)+O(R)\) starts with a constant fixed on this subsequence.
The positive minimum off these intervals gives positive normalized group energy.
The other squared norms are nonnegative and all mixed terms between groups disappear after normalization, contradicting the chosen sequence.
This proves uniformity even though the minimum on the complement can depend on the subsequence.
For a uniform lower bound \(\nu>0\) on the normalized square sum, \(|S|\le m\) and at most \(\kappa N\) starts eventually permit any sufficiently small \(c_2>0\) with \(c_2^2+m^2 c_2<\nu\).
At least \(c_2\kappa N\) starts then have \(|S|\ge c_2\).

### Product shifts with every real linear perturbation

On these starts \(\log|[s^2]P_n|=LF(t)-\log L+O(1)\).
Since \(\log B\le(\log L)/2\) and \(\log H=hL+o(1)\), multiplying by \(B\) leaves the modulus in \([H^{-3},H^{-1}]\).
The fixed \(k\) eventually satisfies \(2\le k\le\sqrt{\log H}\).
With \(\rho=2/k^2\le1/2\), order two alone supplies the full weight \(\rho k^2\) in [v115 (1)](../../claims/Yin_C_G0917_v115.md#statement).
Every real linear perturbation preserves it, so \(c_3=c_\rho h/(2k^2)>0\) suffices.

I checked the quantitative argument of v115 at this fixed \(k\).
Put \(K_0=k(k+1)/2,\ \eta=\rho/24\).
Orthogonality bounds each prescribed vector-difference count by \(J_s(X)\).
Starting at \(s=k,\ \Delta_k=K_0\), the exponent \(2s-K_0+\Delta_s\) increases at each increment of \(k\).
For \(Y=X^{1/k}\ge(2k)^{20}\), the central binomial coefficient at \(\lfloor Y/2\rfloor\) gives \(\pi(Y)\ge Y/(3\log Y)\), since each prime power level contributes at most one valuation unit.
Removing primes through \(\sqrt Y\) leaves more than \(2k^3\), whereas a nonzero product of pairwise differences of \(k\) entries admits at most \(k^2(k-1)\) of these prime divisors.
Squaring the covering count costs at most \((1+2k^3(s+k)^k)^2\).
The class with fewer than \(k\) values costs \(O_{k,s}(X^{2k-2})\), within the inductive power.

For the remaining classes the common free residue costs \(p^{2s}\) including its choice.
After translation the distinguished sums are prescribed modulo \(p^u\) at order \(u\), giving at most \(p^{k(k-1)/2}\) extensions to modulus \(p^k\).
Newton's identities at \(p>k\) allow \(k!\) orders of the distinct residues.
The digit matrix has determinant up to sign \(k!\) times the Vandermonde product, a unit, giving unique lifts and at most \((2X/p^k)^k\) representatives per lift.
Dividing the free entries after translation by \(p\) leaves a prescribed difference on a common interval of length at most \(\lceil X/p\rceil\).
Translation to an initial interval is triangular by binomial expansion.
Counting at most \(X^k\) first tuples leaves power \(2s+k(k-1)/2-k^2-(2s-K_0+\Delta_s)=-\Delta_s\) of \(p\).
Thus \(p\ge X^{1/(2k)}\) gives \(\Delta_{s+k}=(1-1/(2k))\Delta_s\).
The small-\(Y\) range has a fixed trivial constant, and \(\lceil2k\log(1/\eta)\rceil\) increments give defect at most \(\eta k^2\) with all losses fixed independently of \(H\).

The two convexity steps use the uniform outer variable and then the difference counts divided by \(H^{2s}\).
They give \(H^{-4s}\) at moment \(4s^2\).
The inner sum at each first difference is an even absolute power, permitting replacement of the first count by \(J_s(H)\) on the full box.
The second replacement comes after geometric summation and absolute values.
For \(V=sH^2,\ a=|[s^2](BP_n)|\), grouping multiples of \(a\) by nearest integer gives \(O(1+Va)\) groups.
On each side of an integer the first term costs at most \(2V+1\) and subsequent distances increase by at least \(a\).
The ratio to the trivial square is \(O(a+\log(2V)/V+\log(2V)/(aV^2))\le H^{-2/3}\) eventually, including both endpoints.
The box power \(H^{2K_0}\) cancels the normalized mean value power \(H^{-2K_0}\).
The remaining exponent \(2\eta k^2-2/3=-1/2\) leaves at most \(-1/4\) after fixed losses.
Taking the \(4s^2\)-th root verifies the required exponential saving with no control of any other coefficient.

### Exceptional primes and transfer to the shifted indices

For \((d,R)=1\) the eligible multiples \(l\le4N\) correspond to reduced residues of \(l/d\) up to \(4N/d\), giving \(4\kappa N/d+O(R)\) by periods.
For \((d,R)>1\) there are none.
Summing with weight \(1/d\) for \(A<d\le4N\) gives (5) since \(\sum_{d>A}d^{-2}\ll(1+A)^{-1}\) and the errors cost \(O(R\log(2N))\).
At \(A=0\) the total is at most \(9\kappa N\) eventually by \(\sum d^{-2}\le2\).
Thus \(C=18/c_2\) retains at least \(c_2\kappa N/2\) good starts with \(\sum_{d\mid n}1/d\le C\).

Among outputs prime to \(R\), the union of multiples of \(p^{Z+1}\) for \(p\le Z\) and multiples of \(p\mid j,\ p>K\) has size at most
\[
 4\kappa N\left(Z2^{-Z-1}+\frac{L}{K\log K}\right)
       +O\big((Z+L/\log K)R\big)=o(\kappa N).
\]
Each modulus here is coprime to \(R\), and the number of large primes follows from \(\log j\le L\).
All middle primes are already excluded.
Consequently \(l_{\mathcal Q}\mid B\) at every remaining output, regardless of the valuations in \(j\).
Equation (6) follows by adding \(Bf_{jl}\) to \(B(K_jx(l)-y_{jl})\).
There is no need to have \(B\mid q\) or to retain a start whose every shift is nonexceptional.

For [v105's norm](../../claims/Yin_C_G0917_v105.md#measure) the density \(\sum_{n=1}^r(n/r)x_n z^n\) gives feasibility at every cutoff \(r\).
Scaling gives \(W_M(Bx)=BW\), and the last coefficient gives \(|x_r|\le W\) after taking the infimum.
Choose measures \(\sigma_u\) separately for \(Bx\) at cutoffs \(u\) with variation at most \(BW+1\).
At a retained start put \(l=n+qs\) and let \(V_n(s)\) be the real small-divisor term in the exponential at lines 152–158 of v122.
Every nonzero Möbius term through \(K\) has squarefree \(d\mid Q\), so \(d\mid l\) exactly when \(d\mid n\).
For \(u_d=\lfloor4N/d\rfloor\) we have \(1\le l/d\le u_d\le M\).
The exact prefactor converting \(\widehat\sigma_{u_d}(l/d)\) to \(Bx_{l/d}\) is \(u_d d/l\).
Replacing it by \(u_d d/n\) costs at most \(4qH^2/N\) in the prefactor.
It follows that
\[
 V_n(s)=\widehat\tau_n(s)+o(1),\qquad
 \tau_n=\sum_{\substack{d\mid n,\ d\le K\\(d,j)=1,\ \mu_{\rm M}(d)\ne0}}
 \frac{\mu_{\rm M}(d)u_d}{n}
 (t\mapsto(q/d)t)_*\big(\mathrm e(-(n/d)t)\sigma_{u_d}\big).
\]
Both frequencies are integral.
The error is at most \(4C(BW+1)qH^2/N=o(1)\), and \(\|\tau_n\|_{\rm TV}\le4C(BW+1)=o(L)\).
The series of convolution powers with weights \((2\pi\mathrm i)^r/r!\) and initial mass \(\delta_0\) converges in variation, costs at most \(\exp(2\pi\|\tau_n\|_{\rm TV})\), and has coefficient \(\mathrm e(\widehat\tau_n(s))\).
Integrating the product estimate with linear coefficient \(-t\) bounds the average with this coefficient by \(\exp(-c_3 L+o(L))\) uniformly.
For real \(v\) and complex \(z\), \(|\mathrm e(z)-\mathrm e(v)|\le 2\pi|z-v|\exp(2\pi|z-v|)\).
Hence using \(V_n(ab)\) instead changes the average by \(o(1)\).

For each fixed ordered pair \(1\le a,b\le H\), translation by \(qab\) is injective on the same starts into \([N,4N]\) and preserves coprimality since \(R\mid q\).
The exceptional fraction is \(o(1)\) uniformly in the pair, with distance from one at most two for the real phase.
Elsewhere (6) and the scaled approximation bound this distance by \(o(1)+2\pi BW\sum_{d\mid l,\ d>K}1/d\).
By (5) the average tail over the starts is
\[
 O\left(\frac{BW}{1+K}+\frac{BW R\log(2N)}{\kappa N}\right)=o(1).
\]
The bound holds before averaging over pairs, so repeated products cost nothing.
The joint average tends to one, contradicting the uniform cancellation at each retained start.
This proves (2).

### Limits of the transfer from v121

I also checked [v121's inversion and error argument](../../claims/Yin_C_G0917_v121.md#inversion) in its own setting.
For linked corrections the residual is \(f_{jl}+c_l\).
One can take real parts by averaging each measure with its reflected conjugate.
At an index avoiding the deleted primes all divisors avoid them too.
The excluded count is at most \(4N\sum_{p\in\mathcal S}1/p\), even for primes dividing \(j\).
In the error column with \(r=l/d\) fixed, \(\sum_{N\le dr\le4N}1/d\le4\) by counting the terms and bounding each by \(r/N\).
The large-divisor sum costs at most \(4N\max|v_r|/K\).
These estimates suffice in v121 by letting the three proposed small quantities go to zero together.
A bounded octave \(\ell^p\) norm costs \(O(\log(2M))\) for \(p=1\) and \(O_p(M^{1-1/p})\) for fixed \(p>1\) by summing the halved intervals.
Also \(\mu\le C_0g\) with fixed \(C_0\ge1\) gives the v121 example at \(\alpha=1/2,\ m=\lceil16C_0\rceil\) once \(g\le C_0^{-2}\).

The enlarged sieve cannot be justified merely by inserting all its primes into that deletion estimate.
An absolute \(o(N)\) loss could exhaust the starts of size \(\gg\kappa N\), and scaling a general additive error by \(B\) could enlarge it further.
The new proof counts on the exact residue set and claims no such additional error bound.
It gives no upper estimate for \(W_M\).
For a Salem input \(\mu=g\), the current range forces \(jg\le g^\delta\to0\), while [v111 (1)](../../claims/Yin_C_G0917_v111.md#statement) allows a fixed positive bound on \((1+1/p)jg\).
The result here concerns the local norm through \(\lfloor4L/(jg)\rfloor\).
It leaves the full window and a lower bound for the measure of \(U-V\) outside its scope.
It gives no existence result for a small-measure sequence and does not settle [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Earlier evidence and source completeness

After forming the findings I compared the actual dependency texts with the relevant earlier evidence.
The first 14,940 bytes of v121 through line 241 have SHA-256 `39FF4293C916EC5B057A18B2A7C2E99D95DBA953EAC80EBF0871E4FFA4901E96`, matching [R1710](Yin_R_G1710_v1.md#finding).
The proof prefixes of v115 and v119 of lengths 9,969 and 12,588 bytes match [R1704](Yin_R_G1704_v1.md#finding) and [R1708](Yin_R_G1708_v1.md#finding).
Those findings supply no prior coverage of the new restricted averages.
The current v120 lines 1–195 have SHA-256 `6B88EECAAE0281447FA8D14EAE27A10B14682C523916CD9C91CE24B4C5DF4B37`, differing from [R1709's input](Yin_R_G1709_v1.md#finding).
I checked the current identities directly.
Neither direction of the implication discussed there at line 44 enters this proof.

I compared the binomial coordinates, primorial, boundary coefficients, Euler recursion and norm with [R1383](Yin_R_G1383_v1.md#finding), [R1450](Yin_R_G1450_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding) and [R1689](Yin_R_G1689_v1.md#finding).
I compared the power conventions and window with [R1701](Yin_R_G1701_v1.md#finding) and [R1693](Yin_R_G1693_v1.md#finding).
The proper-subset objection in [R1703](Yin_R_G1703_v1.md#finding) does not apply.
Optional correction rows in (7) leave the entire radical product and normalization by \(j\) in place.
No density conclusion of v119 or v120 or lower bound from v121 is assumed in proving the new mean square estimate.

I find the source support sufficient at these interfaces.
I accept the following established statements at application scope and reuse the indicated source inspections.

- [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) gives the total logarithmic measure with probability arclength including circle zeros.
  [Bell, pp. 3 and 6, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001) gives factorization and integrality for every positive order.
- [R1662](Yin_R_G1662_v1.md#dependency-and-source-findings) checks Hungerford III.2.25–26, pp. 131–132, for the pairwise coprime integer moduli used here.
  [R1527](Yin_R_G1527_v1.md#ramanujan-weights-and-progression-errors) identifies the Ramanujan sum with Tóth, arXiv:1104.1906v2, p. 1, (1)–(2).
  Here the squarefree sum is divided by \(\varphi(R)\) and evaluated directly.
- The [EPF26 statement, PDF p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) applies in turns before multiplication by \(Q\).
  The elementary prime estimate also follows asymptotically from [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one.
  The explicit bounds used above follow from the box and binomial calculations.
- [R1710](Yin_R_G1710_v1.md#prior-evidence-and-source-completeness) checks Sha23, Theorems 6.30 and 7.16, pp. 53 and 69, for the holomorphic disk estimate and the identity theorem, respectively.
  The disk here avoids the only possible pole and the finite exponential sum is entire.
  Its Keh25, Theorem 1.40 and Remark 1.42, pp. 11–12, comparison applies to the octave example alone.
- For v115 I used [R1704's source inspection](Yin_R_G1704_v1.md#attribution-and-limits) and R1710 for MV25, §24.1, (24.3), Lemmas 24.2(b), 24.4 and Theorem 24.5, pp. 43–46, and KMS22, arXiv:2001.03380v4, Lemma 2.5, pp. 6–7 and reference 12, p. 28.
  The residue calculation uses \(p>k\) and distinct residues.
  In the mean value comparison the choices \(x=X,\ r=s/k\) give defect \(k^2(1-1/k)^r/2\le\eta k^2\) after the stated increments.
  KMS22 supplies the comparison for the Korobov method with unit weights, length \(H\) and moment \(s\).
  For the tested signed coefficient \(a_2\), numerator \(\operatorname{sgn}(a_2)\) and denominator \(q_2=\lfloor1/|a_2|\rfloor\) are coprime with error at most \(q_2^{-2}\).
  A nearest integer over one suffices elsewhere.
  These are method attributions and comparisons, with the needed quantitative estimates proved locally.

I did not independently re-audit the external proofs, determine priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v122 statement](../../claims/Yin_C_G0917_v122.md#statement) | Lines 5–45, (1)–(2), both choices of Euler list, depth and mass, multiplicities, all exponents and real prefixes, uniform constants and limits. |
| [Finding](#finding) | [v122 sieve](../../claims/Yin_C_G0917_v122.md#sieve) | Lines 47–85, choice of Z and B, full R, relative counts (3), complete periods and every frequency case of (4). |
| [Finding](#finding) | [v122 quadratic coefficient](../../claims/Yin_C_G0917_v122.md#quadratic) | Lines 87–118, moving interval, mixed sums, group limits and zeros at shrinking density, both scaled errors, degree, weight and linear twists. |
| [Finding](#finding) | [v122 comparison](../../claims/Yin_C_G0917_v122.md#comparison) | Lines 120–168, (5)–(6), retained starts, all prime ranges and powers, measures, exponential transfer, average tail and contradiction. |
| [Finding](#finding) | [v122 products](../../claims/Yin_C_G0917_v122.md#products) | Lines 170–203, (7), complete numerator and denominator, signs, reflected Fourier normalization, each independent row, full valuations, examples and window limitation. |
| [Finding](#finding) | [v121 statement](../../claims/Yin_C_G0917_v121.md#statement) | Exact hypotheses, scales, count example, projections, linked inputs, norm and scope of the extra errors. |
| [Finding](#finding) | [v121 phases](../../claims/Yin_C_G0917_v121.md#phases) | (3)–(4) on the actual shifted integers, full trace divisors, angles, step, real coefficients and absolute errors multiplied by B. |
| [Finding](#finding) | [v121 quadratic coefficient](../../claims/Yin_C_G0917_v121.md#quadratic) | (5)–(6), interval and denominator terms, group mechanism rechecked on the enlarged sieve and scaled polynomial. |
| [Finding](#finding) | [v121 interpolation](../../claims/Yin_C_G0917_v121.md#interpolation) | (7)–(8), independent measures, small squarefree divisors, exact prefactor, complex approximation and convolution powers for Bx. |
| [Finding](#finding) | [v121 inversion](../../claims/Yin_C_G0917_v121.md#inversion) | (9), original omissions and error budget, replacement by (6) of v122 and translation for each pair. |
| [Finding](#finding) | [v120 definitions](../../claims/Yin_C_G0917_v120.md#statement) | Full roots, traces, two projections and Euler lists with the v121 hypotheses. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Formal integral exponents and total displacement for both projections without a total exterior count bound. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Trace at the full powered index and lifts in (2) only. |
| [Finding](#finding) | [v120 coefficient identity](../../claims/Yin_C_G0917_v120.md#consequences) | (3) and reflected coefficient convention with complete multiplicities, all primes and j equal to one. |
| [Finding](#finding) | [v119 step](../../claims/Yin_C_G0917_v119.md#progression) | Box and analytic shift constructions (3)–(4) at the changed scales. |
| [Finding](#finding) | [v119 groups](../../claims/Yin_C_G0917_v119.md#phases) | Argument of (8) adapted to order two and positive labels with the relative counts and Fourier estimate of v122. |
| [Finding](#finding) | [v115 cancellation](../../claims/Yin_C_G0917_v115.md#statement) | (1) for the fixed degree and weight two under every real linear perturbation. |
| [Finding](#finding) | [v115 moments](../../claims/Yin_C_G0917_v115.md#mean) | Difference counts, defect, prime supply and covering at the required parameters. |
| [Finding](#finding) | [v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | Distinct residues, higher digits, interval reduction, induction exponent and losses for fixed degree. |
| [Finding](#finding) | [v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Both moment expansions, positivity, geometric bound at both quadratic endpoints and final power saving. |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | Full power and linked sign conventions for comparison with independent rows. |
| [Finding](#finding) | [v112 valuations](../../claims/Yin_C_G0917_v112.md#classes) | Full valuation part of the cofactor, extended by the empty product at j equal to one. |
| [Finding](#finding) | [v111 window](../../claims/Yin_C_G0917_v111.md#statement) | Comparison only with the prime-power window and linked substitutions in (1)–(3). |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate infima, Fourier signs, feasibility, homogeneity and pointwise bound. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents of a constant-one integral series. |
| [Finding](#finding) | [v16 prime estimate](../../claims/Yin_C_G0917_v16.md#progression) | Dyadic binomial bound for the primorial only. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected and angular bases, divisor kernels and positive Fourier coefficients. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Signed finite binomial rows and (2) with the constant-one convention, including cancellation and circle singularities. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Recorded cyclotomic factorization and integrality at the specified orders. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, boundary singularities and one-variable root formula only. |
