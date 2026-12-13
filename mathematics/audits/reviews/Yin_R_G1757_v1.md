---
author: Yin
---

# Independent whole-proof review of interpolation and polynomial differences in C0917 v161

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of the [fixed statement](../../claims/Yin_C_G0917_v161.md#statement) and both [applications](../../claims/Yin_C_G0917_v161.md#application) at their stated scopes.**
I found no mathematical gap, unresolved necessary premise or source correction.
For the larger degree allowance, the constant on the right of (4) may depend on the fixed lower bound \(b\), as allowed in line 75.
This finding makes no adoption decision.

I reached this finding at 2026-12-13T12:02 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I checked the entire working candidate, lines 1–201, 11,952 bytes, SHA-256 `EB5DBF23F0EB35D36CBABF3091791AB9F381E749C290628C5811535C154E3565`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately.
I took no part in development or repair and received the fixed candidate and review brief without proposer discussion or defense.
I formed my findings from the mathematical texts, including the premises used at each interface, before consulting earlier project review findings.
I checked the [v160 input](../../claims/Yin_C_G0917_v160.md#statement) directly through line 166, SHA-256 `2D4A71B7F13ECA658775BF1FCF1FDF92B9F6E4874270D494A35817F8B63A25E9`, without relying on a verdict on that argument.

### The two divisor transforms and the four corrections

The unit constant term excludes zero roots, and reality gives conjugation symmetry with multiplicities.
For every positive integer \(j\), \(F_j\) is integral by symmetry in the complete root list, including coincident powers.
It has constant one and leading coefficient of modulus one.
The root formula gives \(g\le\mu\), \(m(F_j)=j\mu\) and
\[
 m(U)=p\mu,\qquad m(Z)=\mu
\]
before reduction, since powering and substitution in a cyclotomic product contribute zero.
These are total logarithms for probability arclength.

Write \(s_k=\sum_i(\beta_i^\flat)^k\) with \(\beta^\flat=\beta/\max(1,|\beta|)^2\).
A factor \(1-\gamma z\) contributes \(-(\gamma^\flat)^n/(2n)\) to the positive coefficient against \(z^{-n}\).
The ordinary series inside the disk, reflection outside and the square-summable radial limit on its boundary give this formula even at unit bases.
Logarithmic singularities are integrable, common factors cancel almost everywhere, and reflection commutes with positive powers.
Thus the uncorrected real list is \(x_n^0=(s_{pn}-s_n)/(pn)\).
The integral expansion of \(F_1\) in \(1-z^j\) successively takes the negative residual coefficient at \(j\) as exponent.
Logarithmic differentiation gives \(\sum_i\beta_i^k=\sum_{j\mid k}j f_j\), identifying the integers \(f_j\) with the Möbius formula in v144.
Replacing the trace by \(s_k\) gives \(y_k\), and subtraction leaves exactly the exterior displacement \(r_k=f_k-y_k\) in v158.
This use of v144's data section needs only the definitions, which work for arbitrary exterior arguments.

Let \(K_p\) retain \(p\nmid d\) in the sum defining \(K\).
The squarefree divisors of \(pn\) are the pairs \(d,pd\) with squarefree \(d\mid n,\ p\nmid d\).
Hence for every \(n\),
\[
 (K_p x^0)_n
 =\frac1{pn}\sum_{\substack{d\mid n\\p\nmid d}}\mu_{\rm M}(d)(s_{pn/d}-s_{n/d})
 =y_{pn}.
\]
In each correction quotient at \(b=1,p\) write the signed binomial exponents as \(e_{b,j}\).
The binomial indexed by \(j\) contributes \(e_{b,j}/(bd)\) at \(n=bjd\) because its outer power is \(p/b\).
After \(K_p\) this contribution has the additional factor \(\sum_{a\mid d,\,p\nmid a}\mu_{\rm M}(a)\), which leaves precisely \(d\) a power of \(p\), including one.
Thus \(bd\mid p^{v_p(n)}\) for every surviving term, even if \(b=p\) and \(p\mid d\).
This proves the exact reflected condition
\[
 (K_p x)_n-y_{pn}\in p^{-v_p(n)}\mathbb Z .
\]
For \(n<p\) it gives \((Kx)_n+r_{pn}\in\mathbb Z\).
The \(b=p\) row then vanishes.
The calculation permits independent rows of unrestricted degree and multiplicity, including empty products.

### The simultaneous prime estimate used in lines 100–127

Under \(\log^+(1/G)=o(L)\) and \(G=o(L)\), we have \(\log Y\sim L\), \(N,H\to\infty\), \(\log N=o(H)\) and \(p>M_1\) eventually.
For \(G\le1\) use \(H=L\) and \(\log N=\log L+\log(1/G)\).
For \(G\ge1\) use \(H=N\).
The preliminary tail bound \(1/L\) implies the \(o(1)\) condition of v158.
The count alternative uses the full deep count, including equality, in v150.
The initial cutoff is \(M_1=\lceil C_sN\rceil\) in the arc case and \(M_1=\lceil4N\rceil\) in the count case.
In each case this prefix supplies the input of v160 for every correction.

I checked that the arguments used by v160 supply dense sets before thinning.
In v158 the common step preserves squarefree divisors through \(D=\lfloor\epsilon L\rfloor\) and has angular residuals at most \(e^{-3\sigma L}\).
Alignment by differences of center tuples leaves a positive fraction of the band.
There \(png\le2C_sL\), the shallow error is \(O(\mu_* e^{2C_sLu_*/g})\), and the large divisors cost \(O(M_0 e^{2C_sL/D}(D^{-1/2}+1/p))=o(1)\) after the divisor restrictions.
For the orders in v158 (7), the deepest label ensures \(B\ge1\) in that formula.
The bounds on the maximum exponent, at most \(M_0/(\tau g)\) deep labels and \(hk\ge100\) give the derivative scale between \(e^{-0.56hkL}\) and \(e^{-0.48hkL}\).
Differentiating the denominator costs relative \(O(1/L)\) on the main term.
The retained labels below \(\tau g\) are controlled by their total depth after integrating between log radii.
The variance bound of v157 costs \(O(1/H)\) on average per group, allowing the replacement of the rates by their group representatives for every fixed order through \(J\).
The aligned weights satisfy the sector condition with \(1/2\), so v157 (1) on \(m_0\) consecutive orders and pigeonholing among \(J\) orders give a positive density with a common \(k\).
In v157 the dominant radius classes move monotonically, so one class occurs alone for at least as many consecutive orders as it has labels.
Merged limiting nodes retain a coefficient with positive real part at the reference node, giving the Vandermonde contradiction.
No separation of individual roots is needed.

In v150 the truncated prime logarithm at \(\lfloor Y\rfloor\) charges at least \(\tfrac12\log N\) per discarded prime before weighting, with weights \(\gg\log Y/Y\), for each of the boundedly many pairs.
The endpoints cost \(O(1)\).
A bounded normalized phase difference at a remaining prime forces original distance \(O(g/L)\) in turns.
Along with bounded \(L(a_i-a_j)\) this gives relative rate error \(O(1/L)\).
The cross terms of separated groups vanish by bounded variation and geometric summation or by the real exponential majorant.
The limiting coherent group sums are nonzero at zero, so a subinterval avoiding their finitely many zeros gives a positive mean square.
This yields the required positive density before spacing.
The omitted divisors and shallow terms cost \(O(\mu e^{\alpha L/2}(1+\log(pn)))=o(1)\) on this band.
The main second derivative and its relative errors in v150 (7) give comparability throughout the block.

In either case the ratios for \(n<l\) are at most \(e^{-\rho G(l-n)}\) for the corresponding positive scales, with \(\rho=\tau\) or \(\alpha/8\).
Thus the last active derivative dominates every nonzero signed sum of derivatives on **any** sufficiently spaced subset.
This permits the choice by v159 with step \(a=\lceil A_0\max(1,1/G)\rceil\) in v160's notation and size \(u=\lfloor\kappa M_1/a\rfloor\asymp\kappa H\).
In v159 the cutoff \(\lfloor M_1/D\rfloor\) for a band of divisors \([D,2D)\) gives the factor \(O(1/D)\) after undoing the derivative weight.
The simultaneous divisor counts, two grid variables and sampling give log cardinality \(O(c_1^2\log(2/c_1)u)+o(u)\) at radius \(1/100\) after fixed rescaling.
The ceiling costs are \(O_{c_1}((1+\log u)u^{3/4})\).
The tail above \(u^{3/4}\) is \(O(u^{-1/4}(1+\log u)^2)\).
For the additional \(B_1\) test, \(M_1/u=O_b(1)\) gives the second row of v143 on this very set, including \(\log(2M_1/u)=o(u)\).
Its matrix has singular value sum \(O(M_1)\) on the selected band, so the ellipsoid cover after sampling has the required small logarithmic cost.

A divisibility condition \(d\mid p_0+qs\) is empty or selects one class modulo \(d/(d,q)\).
For \(d\le R^{1/200}\), the higher derivatives meet v157 (3) since \(1/3<0.48<0.56<2/3\).
After taking \(k-2\) retained differences there, the second derivative scale lies between \(R^{-1-(k-2)/(10k)}\) and \(R^{-1}\), giving a positive saving uniform over finitely many orders.
The second derivative case of v151 (4) costs \(O(R e^{-hL/4}+e^{3hL/4})\), sufficient for saving \(1/6\).
Hence one can use \(0<\gamma<1/5\) as in v160.
For the square weight with divisor cutoff \(D=\lfloor R^{\gamma/100}\rfloor\), the lcm is at most \(D^2\le R^{1/200}\).
Inversion gives the main density \((\sum_{d\le D}\mu_{\rm M}(d)^2/\varphi(d))^{-1}\ll1/\log D\).
The \(O(D^4)\) coefficient sum is harmless in the full interval and \(\log D\asymp L\).
Choosing \(\kappa\) before the two cost thresholds makes \((3/2)^u\le R^{\gamma/4}\).
Since \(4/100+1/4<1/2\), the resulting error per block in v160 (6) is \(O(R^{1-\gamma/2})\).

The root mean square distance to integers is at most \(1/100+o(1)\) for some center whenever a tested cost is small.
The approximation enters coordinatewise in that distance.
The mean logarithm is at least \(\log(3/2)-2\pi^2(1/100+o(1))^2>1/3\), so summing over at most \(2e^{u/100}\) centers leaves an exponential saving.
The same nonnegative weight is used over disjoint blocks, so the constant choice in the test contributes \(O(Y/\log Y)\) before the exponential saving.
The other contribution is \(O(YR^{-\gamma/2})\) before that saving.
With \(c_-=\min(C_s,4)/(A_0+1)\) we have \(M_1/a\ge c_-H\), so \(u\ge\kappa c_-H/2\) eventually.
Any sufficiently small \(c'>0\) with
\[
 c'\le\min\{(1/3-1/100)\kappa c_-/2,(3/4-h)/2\}
\]
also accommodates the at most \(qR\) omitted endpoints since \(q\le e^{L/4}\), \(h<1/10\) and \(H\le L\).
The count case also pays for blocks without a usable starting prime, entirely within v150's exceptional count.
Here \(e^{-c'H}\log N\to0\).
This verifies v160 (2)–(4) with common sets independent of all lifts and with fixed constants along every admissible sequence.

### Extending the range and the choice of constants

For the two preliminary classes fix a slightly smaller lower constant and slightly larger upper constants in the exceptional counts of v160, using only the \(W_{M_1}\) test.
Failure of every fixed \(\delta_0\in(0,1/2)\) in lines 116–123 would give failures with \(L\ge j\), \(e^{-L/j}\le G\le1\) for each \(j\ge3\).
On one infinite class \(Y\ge e^{(1-1/j)L}\), \(G/L\to0\), \(\log^+(1/G)/L\le1/j\), and the preliminary tail condition still implies \(o(1)\) when applicable.
This contradicts the sequential assertion with the fixed slack, including the prime count.
The resulting \(\delta_0\) is independent of \(b\) and of the later choice of \(C,c\).
At \(G\ge1\) the original sequence conditions suffice directly.
For fixed \(b>0\), restricting to \(G\ge b\) gives both tests jointly by v160.
One may use its joint set there and the first test alone elsewhere.
Taking subsequences also covers alternation between the ranges or hypotheses.
When both hypotheses hold the arc estimate suffices for both counts, since in the extended strip \(\log N\le\log L+\delta_0L\) and \(H=L\).

For \(G<e^{-\delta_0 L}\), put \(\delta=\delta_0/2\).
Then \(pg\le2G\le e^{-\delta L}\), so \(p\le g^{-1+\delta}\) and \(\delta L\le L_p\le L\).
Use \(j=p\) with one distinct prime in v132 and write \(C_f,c_f\) for its constants.
Fix \(C=\max(4,3C_s,C_f,1/c_f)\) and initially \(c\le\min(c_s,c_f,\tau)\).
The arc hypothesis implies the preliminary one, and \(u_*<g\) retains the deepest label.
Multiplication by \(p\) on the circle sends each arc into one of radius at most \(pcg/L\le c_f pg/L_p\), including arcs crossing the angle origin.
If \(\mu_*>0\) then
\[
 \log(1/\mu_*)\ge \log L+CLu_*/g,\qquad
 \mu_*\le1/L\le c_f,\qquad L_pu_*/g\le c_f\log(1/\mu_*).
\]
The case \(\mu_*=0\) is expressly allowed, including \(u_*=0\).
The two cutoffs \(\lfloor C_f L_p/(pg)\rfloor\) and \(\lfloor4L/(pg)\rfloor\) are positive eventually and at most \(M\), since \(p\ge Y\).
With the full denominators proved above, v132 (2) gives \(c_f L_p\ge c_f\delta L\) in the arc case, and v122 (2) gives \(\gg_{\alpha,\delta,m_0} L\) in the count case, for **every** prime here.

I checked the uniformity of these two premises at the proof level.
In the contradiction argument of v132, whose small parameter is \(\epsilon\), one may require \(L_p\ge\exp(1/\epsilon)\) with \(T=\epsilon^{-1/4}L_p\).
In that argument the allowed radius \(\epsilon pg/L_p=\epsilon^{3/4}pg/T\) fits the \(pg/T\) radius of v124, and the omitted mass times \(e^{2Tu_*/g}\) is at most \(\sqrt\epsilon\).
The orders in v124 have a strict logarithmic margin, so multiplying by the fixed clearing integer and adding an arbitrary linear term preserve weight \(\gg k^2\) at orders above one.
The saving from v115 has exponent \(\gg\sqrt\epsilon L_p\), dominating the interpolation cost in the exponent \(O(\epsilon L_p+1)\) with that integer fixed.
The deleted prime interval has reciprocal sum \(o(1)\) because the endpoint logarithms are asymptotic and the error integral in v123 converges.
The large squarefree divisor tail splits at the prime part of \(j\), with at most two choices here.
In v122 the slow clearing integer \(B\) has \(B(W+1)=o(L)\) under failure.
The restriction to reduced residues modulo \(R\le N_j^{1/10}\), \(N_j=L/(pg)\), leaves relative endpoint errors negligible since \(\varphi(R)/R\ge1/R\).
In v122's notation, the nonconstant prime component in a complete block at a nonintegral rational frequency of denominator dividing \(R\) gives normalized mean at most \(1/(Z-1)\) in modulus.
The near-rational comparison and the geometric estimate away from those frequencies give cancellation for the separated groups.
Consequently the scaled quadratic coefficient has modulus between \(H_j^{-3}\) and \(H_j^{-1}\) on the retained starts, where \(H_j\) is the shift length in v122.
Weight two suffices at the fixed Taylor degree in v115.
In both proofs separate measures at each divisor cutoff, their convolution exponential and injectivity for each fixed product shift compare the same starts.
These arguments require no uniform lower bound on \(p\) beyond their stated hypotheses.
The determinant conclusions of those earlier claims play no role.

### Passing to the full cutoff

The maximum of the separate infima defining \(W_M\) is nondecreasing on prefixes.
Fix a smooth compactly supported \(\chi\) equal to one on \([-1,1]\).
For every \(l\le M\) the multiplier \(u\chi(u)\) at \(u=n/l\) on a \(B_0\) measure realizes the weight \(n/l\) through \(l\) with bounded cost by v113.
This proves \(B_0\gg W_M\) independently of both cutoffs.
For the final weight,
\[
 B_1(x;M_1)\le(M/M_1)B_1(x;M).
\]
Indeed scaling a measure at \(M\) by this ratio gives the prescribed shorter moments.
Since \(M/M_1=O(1)\), the lower bound at \(M\) loses at most the factor \((M_1/M)^{3/2}\) relative to \(\sqrt M\).
For \(G\ge b\), \(H/N=\min(G,1)\ge\min(b,1)\) and \(M/N\to C\).

Set \(A_p=B_p=1\).
At \(s=1,\ldots,M\), adding the signed exponent \(e_s\) of \(1-z^s\) to \(A/B\) adds \(e_s/d\) to \(x_{sd}\) and zero below \(s\).
Choosing a nearest integer to the negative current entry at \(s\) gives \(|x_s|\le1/2\), allowing either tie choice.
Positive and negative exponents go on opposite sides, both as integral cyclotomic products.
For \(a=0,1\) and any \(l\le M\), the density \(\sum_{n=1}^l(n/l)^a x_n z^n\) has the prescribed coefficients at positive frequencies and \(L^1\) norm at most its \(L^2\) norm \(\le\sqrt l/2\).
Thus the same choice realizes all three upper bounds \(\sqrt M/2\), with no degree constraint on the corrections.
The three infima have the asserted order for \(G\ge b\).

### Power, degree and radial comparisons

Use \(Q_L\) of line 164 and choose positive \(\lambda,\lambda_b\) with \(B_0(x)\ge\lambda Q_L\) and, when \(G\ge b\), \(B_1(x)\ge\lambda_b\sqrt M\).
For \(d=\deg D+\deg E\), I obtain
\[
 I_0(X/Z')\ge\lambda tpQ_L-2d,\qquad
 I_1(X/Z')\ge\lambda_b tp\sqrt M-d/M
\]
in the respective regimes.
Indeed the list of \((U/Z)^t\) before weighting is \(tp x\).
The infima scale exactly by scaling measures both ways, and adding measures gives subadditivity applied to \((X/Z')(E/D)\).
A linear factor has unweighted cost at most \((\sum_{n\ge1} n^{-2})^{1/2}<2\) by its polynomial density.
The weighted moments \((\gamma^\flat)^n/M\) use \(1/M\) times the Poisson probability centered at \(\overline{\gamma^\flat}\), or the atom there on the boundary.
This counts complex factors with multiplicity regardless of cancellations.
Since \(Q_L\ge\sqrt H\), the bound \(d\le(\lambda/4)tp\sqrt H\) retains at least half the unweighted lower bound.
When \(G\ge b\), the bound \(d\le(\lambda_b/2)tpM^{3/2}\) retains at least half the weighted lower bound.
In the second case \(Q_L=\sqrt H\le\sqrt M\) eventually.
Either estimate excludes equality since a constant quotient has zero cost.
Only \(D,E\) are charged degree, and \(t\) can grow without limit.

I checked v145 (5) for arbitrary complex coefficients and the present \(s=1/M\).
Writing \(S=m(X)+m(Z')\), the scaled log modulus \(f_s\) of the quotient satisfies
\[
 \|f_s\|_1=2h_s-m_s(X)-m_s(Z')\le2h_s
\]
by the pointwise maximum identity and the nonnegative radial means at constant one.
The multipliers \(u^a e^{\rho|u|}\chi(u)\) at \(u=n/M\), \(0\le\rho\le1\), have kernel norms \(O(1)\) since their absolute second differences sum to \(O(1/M)\).
The coefficient sum and multiplication by \((1-z)^2\) give the integrable bound \(O(\min(M,1/(M\|x\|^2)))\) in turns.
Using \(\rho=1\) on \(-2f_s\) undamps the scaled list.
For a numerator base \(e^{v+i\theta}\) the two radial exponents are \(s-|v-s|\) and \(-|v|\).
They agree for \(v\le0\), and for \(v>0\) the excess entry is
\[
 (n/M)^a e^{in\theta}\int_{-v}^{-v+2\min(v,s)}e^{nw}\,dw .
\]
This covers \(v=s\) and the upper endpoint is at most \(s\).
For \(w\le0\) use the translated Poisson probability with the weight multiplier, and for \(w>0\) the translated atom with \(\rho=Mw\).
The integrated kernel costs \(O(v)\).
Subtract the excess for each numerator factor and add it for each denominator factor.
The total integration length is at most \(2S\), proving \(I_a\ll h_s+S\) for both weights with no symmetry assumption.
In particular the unnormalized derivative bound of v135 is divided by \(M\).

For v27 (2) take \(N=M\), measure parameter \(S\), \(r=1\), and the Taylor polynomial through \(M\) of \(z\,(d/dz)(X/Z')/(X/Z')\).
The germ is regular with zero constant and agrees modulo \(z^{M+1}\) with this polynomial even when the latter vanishes.
The partition cost is at most \(\log(M+1)\), and \(\log(2+S+\log3)=O(1+S)\).
The proof allows shared zeros and arbitrary actual degrees.
The power substitution preserves the means and the discrepancy weight, and the extra initial interval has zero model.
For \(\Delta=X-Z'\ne0\) the weighted zero counts cost \(O(S+Z_\Delta)\), where
\[
 Z_\Delta=m(\Delta)-\log|[z^{\operatorname{ord}_0\Delta}]\Delta|
\]
counts nonzero interior zeros with their Jensen weights after removing the initial monomial.
The slab comparison uses only the model degree and order of contact.
The variation cost \(O(\sqrt{aD_j})\) in v27's slab notation is capped by the whole slab cost, giving the logarithmic length bound after summation.
The residual logarithm of the height is absorbed in v27 uniformly.
In particular there is no bound required on the order of \(\Delta\) or on the size of its first coefficient.
For integral \(D,E\) this coefficient is a nonzero integer, so replacing \(Z_\Delta\) by \(m(\Delta)\) increases or preserves the left side.

### Arbitrarily long shifts and common factors

Use \(I_0(U/Z)\) before shifting.
Put \(\varepsilon=\pm1\), \(q_*=\operatorname{ord}_0(U-Z)\).
The positive difference \((p-1)\mu\) of the two measures excludes \(U=\pm z^lZ\) and gives \(1\le q_*<\infty\) together with the equal constant terms.
The triples in v25 are
\[
 (U,\varepsilon z^l Z,U+\varepsilon z^l Z),\qquad
 (1,\varepsilon z^l,1+\varepsilon z^l).
\]
Their determinant in the first two columns is \(\varepsilon z^l(U-Z)\) of order \(J=l+q_*\).
Both multipliers cost zero.
The second sum costs zero at \(l>0\), costs \(\log2\) at \(l=0\) for the plus sign and is the identically zero form charged zero for the minus sign.
No logarithm of the zero form is taken.

The upper estimate following v25 (19) holds at every cutoff.
For \(l\ge q_*\) the second column has order at least \(J/2\), and for \(l=0,\varepsilon=-1\) the third has orders \(q_*,\infty\).
The high-order estimate of v20 uses the other entry as third target, with a single mean sufficient for a zero entry.
Otherwise the orders \(0,l,0\) are all below \(J/2\).
Removing the common monomials from each cross pair leaves equal nonzero integer constants and difference order greater than \(J/2\).
The local harmonic normalization bounds one of the three areas without counting the determinant, leaving coefficient two in v20 (9).
Averaging Jensen for the three differences at depth \(\sigma/2\), \(0<\sigma\le1/J\), contributes the factor \(1/3\), with error at most \(\log2+1/2\) by integrality and \(J\sigma\le1\).
Thus the enlarged coefficient can be kept below \(3/4\) before absorbing one eighth of the height sum.
The contraction is below \(6/7\), summable also against the logarithmic increments at successive halvings.
The remaining term tends to zero for each fixed tuple by finiteness of its boundary means.
Taking \(\sigma=\min(1/M,1/J)\) and using monotonicity of the radial height, removal of the common multiplier costs \(l\sigma\le1\).
The spacing loss is \(\log^+(M/J)\le\log^+(M/q_*)\le\log M\), even if \(q_*>M\).
This use of the upper estimate is independent of the additional assumptions on the lower bound in v25 (18).

Up to leading signs \(U,Z\) are monic integral polynomials.
Their monic rational gcd and cofactors are integral, with unit constant terms.
Normalizing the gcd to constant one preserves integral quotients, the entire log ratio and the measure difference.
Removing it decreases the measure sum by twice its nonnegative measure.
The arguments apply directly to these reduced representatives, including the first coefficient test, the shifts and the infima.

### Uniform absorption and the two applications

Choose a common absolute \(K_*\ge1\) for the combined upper comparisons just checked.
They give
\[
\begin{aligned}
 I_a(X/Z') &\le K_*\big(m(D)+m(E)+Z_\Delta+t(p+1)\mu+1+\log(M+1)\big),\\
 I_0(U/Z) &\le K_*\big(m(U+\varepsilon z^lZ)+(p+1)\mu+1+\log(M+1)\big).
\end{aligned}
\]
Here \(S\le m(D)+m(E)+t(p+1)\mu\).
Since \(Y\ge1\) eventually, \(M\le CLe^L+1\).
In (6) the ratio \((1+\log(M+1))/(pQ_L)\) is \(O_C(1/Y)\).
Elsewhere \(p\ge e^{(1-\delta_0)L}\), so this ratio again tends to zero.
Also \(t(p+1)\mu/(tpQ_L)\le2M_0/Q_L\to0\) and \(t\ge1\) only improves the logarithmic error.
This proves (7) uniformly, including arbitrarily slowly diverging \(Y\).
After absorption one may decrease the initial \(c\) to at most \(\lambda/(4K_*)\) for both the ordinary budget and the conclusions in (3) and (4).
For the larger budget take \(c_b\le\lambda_b/2\) and a lower constant in (4) at most \(\lambda_b/(4K_*)\), decreasing common constants for that joint assertion as allowed.
All inequalities hold simultaneously before taking any infimum.
No power-dependent threshold or further exceptional primes arise.

For fixed \(a>0\), \(\mu\to0\) implies \(g\to0\), \(Y=a/\mu\to\infty\), \(G=ag/\mu\le a\) and \(L/\max(1,a)\le H\le L\).
Real exterior roots need only the centers \(0,\pi\) and \(u_*=0\).
With \(M_0=\alpha=1\), \(m_0=2\), one can take \(c_a=c'/\max(1,a)\) in the exceptional estimate and a lower constant \(c/\sqrt{\max(1,a)}\) in (5).
This uses no restriction on \(\mu/g\) or smallness of \(a\).
In the second application \(A_0\) denotes the fixed bound on \(\mu/g\), so \(A_0\ge1\) on nonempty data.
Eventually \(\mu\le A_0g\le\sqrt g\), and each counted occurrence costs at least \(g/16\), giving at most \(16A_0\) occurrences.
Now \(a/A_0\le G\le a\) gives \(N\asymp_{a,A_0}L\) and \(\log N=\log L+O_{a,A_0}(1)\), as needed for the second count.
The same factor \(1/\sqrt{\max(1,a)}\) multiplies the lower constant for \(M_0=1,\ \alpha=1/2,\ m_0=\lceil16A_0\rceil\).
There is no angular hypothesis in this application.

### Evidence, source completeness and limits

I checked [Ked07, Spring 2007, Theorem 4, printed p. 3](../../literature/pdf/Ked07.pdf#page=3) against the [source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
Modulus and residue one, \(A=2\) and source parameter \(\epsilon=1\) give
\[
 \#\{p\in[Y,2Y]\}=\int_Y^{2Y}\frac{du}{\log u}+O(Y/\log^2Y)+O(1)\sim Y/\log Y .
\]
This handles either endpoint convention and proves relative negligibility since \(H,N\to\infty\).
For the earlier prime logarithm bound I checked the reduced approximants in C0901 v29 against [Vau77, Theorem 1 (2)](../literature/Vau77/Yin_U001.md#prime-exponential-sum) at one frequency.
The errors are at most \(d_k^{-2}\), and the large-denominator saving survives the logarithmic factor and the \(O((\log Y)^{12})\) modes.
For the small denominators Ked07 with \(A=400\) absorbs both the class count and the variation in partial summation.
The final truncation uses spacing of distinct reduced fractions with prime denominators.

After the direct check I compared [R1756](Yin_R_G1756_v1.md#finding), which covers the same v160 digest and both simultaneous estimates, ending before the polynomial transfer.
I compared the pertinent bindings and reasoning in [R1748](Yin_R_G1748_v1.md#finding), [R1749](Yin_R_G1749_v1.md#finding), [R1750](Yin_R_G1750_v1.md#finding), [R1742](Yin_R_G1742_v1.md#finding), [R1743](Yin_R_G1743_v1.md#finding) and [R1736](Yin_R_G1736_v1.md#finding).
The portions of v157–v159, v150, v151 and v143 before their assessment histories match the corresponding reviewed digests.
I used the source checks there for the local differencing, simultaneous approximation, second derivative and sampling methods.
The limiting group sums are entire on the connected plane for Sha23, Theorem 7.16, and the real rectangular matrix for the derivative cover meets the finite-dimensional singular value conventions of Tro22, PDF p. 13.
The current v144 uses the corrected Ford §4 locator for the square weights identified in [R1737](Yin_R_G1737_v1.md#finding).
For the individual bounds the v132 and v122 proof texts match [R1724](Yin_R_G1724_v1.md#finding) and [R1713](Yin_R_G1713_v1.md#finding).
Their Taylor and product-shift checks apply at the fixed and growing orders used here.
For v22 I compared [R1522](Yin_R_G1522_v1.md#finding) only on the recursion, checking it directly in the current text.

I checked the current v145 arguments directly and compared [R1738](Yin_R_G1738_v1.md#finding) and R1743.
The change to the display at line 47 is outside the rounding, linear cost and radial arguments used here.
I used [R1731](Yin_R_G1731_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding) at the indicated radial and source interfaces, with matching proof digests for v135, v27, v25 and v24.
I accept the recorded Den09 total measure, Hay59 centered Jensen formula after monomial removal, ABR01 disk kernel, Bel17 cyclotomic factorization and Con26d monic factor property at the applications below.
For v20 I used the Ahlfors disk normalization checked in R1543 and R1724, Ahl35 §21 (B₁), p. 181 and §26 (b₁), pp. 188–189.
The nonconstant maps extend meromorphically past the closed disks with finite fibers and boundary length.
Area divided by \(4\pi\) in the unit sphere metric counts multiplicity, with coefficient one on distinct interior preimages of the fixed triple.
For boundary length \(L(r)\) and normalized area \(S(r)\), the inequality \(L(r)^2\le8\pi^2 r S'(r)\) preserves this coefficient on integration over an enlargement.
I used the recorded Cherry–Eremenko v2 §3 disk potential with normalization \(\Delta/(2\pi)\), and excluded the discrepant area display of Lin, Chen and Zhang v2 identified in R1724.

I found the evidence sufficient for these uses, with no cycle through a polynomial consequence.
The external inputs are accepted at statement and application scope without a new audit of their original proofs.
This is a mathematical review without proof-assistant verification.
The finite upper estimates leave later frequencies free and supply no matching upper estimate for the actual differences.
Outside the all-prime range, the exceptional bounds alone need not settle a prescribed prime.
This review makes no separate status decision on the inputs and gives no completion finding for the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v161 statement](../../claims/Yin_C_G0917_v161.md#statement) | Lines 10–77, both hypotheses, (1)–(4), all prime, correction, sign, shift, degree and power quantifiers, infima, constants and reduction. |
| [Finding](#finding) | [v161 applications](../../claims/Yin_C_G0917_v161.md#application) | Lines 82–95, (5), both choices of parameters, fixed positive a, exceptional rates and dependencies of constants. |
| [Finding](#finding) | [v161 exponent ranges](../../claims/Yin_C_G0917_v161.md#ranges) | Lines 100–159, the full and restricted transforms, v160, the uniform strip, all-prime bounds, order of choices, (6), prefix and final costs and upper construction. |
| [Finding](#finding) | [v161 polynomial costs](../../claims/Yin_C_G0917_v161.md#transfer) | Lines 164–201, (7), complex factors, both degree budgets, nonvanishing, two radial estimates, first coefficient, both signs, all shifts, absorption, common factors and limits. |
| [Finding](#finding) | [v160 square-root bounds](../../claims/Yin_C_G0917_v160.md#statement) | Both cases of (1)–(4), separate constants, simultaneous real lifts, joint exceptional set and eventual sequence quantifiers. |
| [Finding](#finding) | [v160 selection](../../claims/Yin_C_G0917_v160.md#selection) | Pre-thinning density, common step, arbitrary spaced subsets, cardinalities and both covers at the initial cutoff. |
| [Finding](#finding) | [v160 sums](../../claims/Yin_C_G0917_v160.md#sums) | All signed phases, sieve moduli, derivative orders, square weight and uniform error (5)–(6). |
| [Finding](#finding) | [v160 conclusion](../../claims/Yin_C_G0917_v160.md#conclusion) | Prime counts, common centers, separate cutoff comparison and kernel norm. |
| [Finding](#finding) | [v158 arc estimate](../../claims/Yin_C_G0917_v158.md#statement) | Every starting prime, common step, and uniformity for fixed arc count. |
| [Finding](#finding) | [v158 data](../../claims/Yin_C_G0917_v158.md#data) | Displacement, unpowered angular units, threshold, small tail and initial cutoff constants. |
| [Finding](#finding) | [v158 groups](../../claims/Yin_C_G0917_v158.md#groups) | Common order on a positive proportion, sector and weighted depth errors after alignment and derivative estimation. |
| [Finding](#finding) | [v158 derivative comparison](../../claims/Yin_C_G0917_v158.md#spacing) | Scale on the full real interval and dominance for every suitably spaced subset before greedy selection. |
| [Finding](#finding) | [v157 auxiliary estimates](../../claims/Yin_C_G0917_v157.md#statement) | Sector estimate, separated variances and fixed-order cancellation, including their ranges. |
| [Finding](#finding) | [v157 differencing](../../claims/Yin_C_G0917_v157.md#differences) | Residue step, fixed sign, terminal second derivative scale and positive saving. |
| [Finding](#finding) | [v150 arbitrary arguments](../../claims/Yin_C_G0917_v150.md#data) | Count threshold with multiplicities, scale, common step and signed derivative conclusions. |
| [Finding](#finding) | [v150 prime separation](../../claims/Yin_C_G0917_v150.md#good) | Truncation, exceptional count, coherent alternative and its use for the mean square. |
| [Finding](#finding) | [v150 spacing](../../claims/Yin_C_G0917_v150.md#spacing) | Density before thinning and (7)–(9) on arbitrary spaced subsets. |
| [Finding](#finding) | [C0901 v29 prime average](../../claims/Yin_C_G0901_v29.md#prime) | Truncated estimate (2), endpoint and weight conventions, reduced fractions and prime inputs. |
| [Finding](#finding) | [v151 cancellation](../../claims/Yin_C_G0917_v151.md#blocks) | Only (4) for a block, including the progression step after imposing divisibility. |
| [Finding](#finding) | [v159 progression cover](../../claims/Yin_C_G0917_v159.md#statement) | Full divisor transform, separate weighted measures, positive density, unrestricted step, cardinality and metric in (1). |
| [Finding](#finding) | [v159 band measures](../../claims/Yin_C_G0917_v159.md#bands) | Divisor cutoffs, uniform tail, two-variable interpolation and bounds on the grid atoms. |
| [Finding](#finding) | [v159 net size](../../claims/Yin_C_G0917_v159.md#count) | Sampling costs, ceiling terms, fixed order of parameter choices and radius. |
| [Finding](#finding) | [v143 interpolation](../../claims/Yin_C_G0917_v143.md#costs) | Complex measures, free coefficients, positive frequencies, final weights and normalized metric. |
| [Finding](#finding) | [v143 second cover](../../claims/Yin_C_G0917_v143.md#statement) | Second row of (1) for bounded ratio of cutoff to sample size only. |
| [Finding](#finding) | [v143 derivative cover](../../claims/Yin_C_G0917_v143.md#derivative) | Scaling of the sampling error, column sum and ellipsoid count. |
| [Finding](#finding) | [v144 Euler coordinates](../../claims/Yin_C_G0917_v144.md#data) | Only the full ordinary and reflected definitions, without its real exterior hypothesis or prime theorem. |
| [Finding](#finding) | [v144 prime weight](../../claims/Yin_C_G0917_v144.md#sieve) | Inversion, lcm expansion, total mass and positive product at the level chosen in v160. |
| [Finding](#finding) | [v144 logarithmic test](../../claims/Yin_C_G0917_v144.md#lifts) | Distance to integers and mean logarithm threshold for the two covers. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness applied to the reversal of the full polynomial. |
| [Finding](#finding) | [v122 independent products](../../claims/Yin_C_G0917_v122.md#products) | (7) for a prime, complete powers, both divisor rows, reflection, signs and full prime-part denominators at every index. |
| [Finding](#finding) | [v122 individual estimate](../../claims/Yin_C_G0917_v122.md#statement) | (1)–(2) with reflection, j equal to p, the count restriction, original logarithm and cutoff four. |
| [Finding](#finding) | [v122 restricted starts](../../claims/Yin_C_G0917_v122.md#comparison) | Exceptional valuations, scaled linear perturbation and uniform comparison giving (2). |
| [Finding](#finding) | [v132 arc estimate](../../claims/Yin_C_G0917_v132.md#statement) | Only the interpolation assertion (1)–(2) with one prime, powered angles, powered logarithm, shallow mass and all denominators. |
| [Finding](#finding) | [v132 parameter choices](../../claims/Yin_C_G0917_v132.md#parameters) | Uniform constants, Taylor margins, fixed scaling and the variable degree in (4). |
| [Finding](#finding) | [v132 omissions](../../claims/Yin_C_G0917_v132.md#integer) | Clearing, reciprocal prime sum, sign, shallow terms and both divisor tails. |
| [Finding](#finding) | [v132 interpolation](../../claims/Yin_C_G0917_v132.md#transfer) | Lines 169–193 only, separate measures and contradiction by the same shifted indices. |
| [Finding](#finding) | [v124 Taylor orders](../../claims/Yin_C_G0917_v124.md#orders) | Strict margins and weight after a fixed rescaling and a free linear term in v132. |
| [Finding](#finding) | [v115 product estimate](../../claims/Yin_C_G0917_v115.md#statement) | Qualifying weight and uniform exponent in (1) for both degrees used by the individual estimates. |
| [Finding](#finding) | [v105 separate cutoffs](../../claims/Yin_C_G0917_v105.md#measure) | Definition (1), positive frequency constraints and last coefficient estimate. |
| [Finding](#finding) | [v123 prime estimates](../../claims/Yin_C_G0917_v123.md#means) | Lines 127–130, prime product bound and convergent remainder in partial summation for the omitted prime interval. |
| [Finding](#finding) | [v121 interpolation](../../claims/Yin_C_G0917_v121.md#interpolation) | Modulation and convolution exponential on shifted divisors as used in v122 and v132. |
| [Finding](#finding) | [v145 rounding](../../claims/Yin_C_G0917_v145.md#interpolation) | Lines 91–97, successive signed binomials and polynomial densities through every shorter prefix. |
| [Finding](#finding) | [v145 complex changes](../../claims/Yin_C_G0917_v145.md#changes) | Complex extension, homogeneity, inverse modification and two costs per factor with the new scales in v161. |
| [Finding](#finding) | [v145 radial transfer](../../claims/Yin_C_G0917_v145.md#transfer) | (5) at arbitrary cutoff, complex reflection, single Taylor interval and integral row uses with new absorption checked here. |
| [Finding](#finding) | [v120 reflection](../../claims/Yin_C_G0917_v120.md#consequences) | Power identity (3) at a prime without a degree or count restriction. |
| [Finding](#finding) | [v26 complex extension](../../claims/Yin_C_G0917_v26.md#reflection) | Only the factor identities and the radial correction in (2)–(4) as extended in v145. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | Boundary expansion (5), Poisson phase and unit atom. |
| [Finding](#finding) | [v113 kernel bound](../../claims/Yin_C_G0917_v113.md#weights) | Uniform first derivative variation and second differences for the weight and undamping multipliers. |
| [Finding](#finding) | [v135 derivative transfer](../../claims/Yin_C_G0917_v135.md#transfer) | (5) divided by the cutoff for general complex constant-one pairs. |
| [Finding](#finding) | [v27 complex determinant](../../claims/Yin_C_G0917_v27.md#statement) | (1)–(2) on one interval, regular Taylor model, uniformity in actual degrees and normalized discrepancy. |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | Log length, power substitution and uniform absorption for (2). |
| [Finding](#finding) | [v25 integral rows](../../claims/Yin_C_G0917_v25.md#targets) | Upper estimate (19) and lines 516–523 at every endpoint, both order cases, zero convention and unbounded shifts. |
| [Finding](#finding) | [v20 area estimate](../../claims/Yin_C_G0917_v20.md#ahlfors) | Three fixed values, normalized area, simple count and disk enlargement in (6)–(7). |
| [Finding](#finding) | [v20 harmonic normalization](../../claims/Yin_C_G0917_v20.md#local) | Green potential and single cross pair with bounded cost in (8)–(9). |
| [Finding](#finding) | [v20 radial inequality](../../claims/Yin_C_G0917_v20.md#radial) | Order hypotheses and (12) up to the reciprocal determinant order. |
| [Finding](#finding) | [v20 order cases](../../claims/Yin_C_G0917_v20.md#orders) | High column, removal of monomials, averaged Jensen and contraction. |
| [Finding](#finding) | [v24 pair height](../../claims/Yin_C_G0917_v24.md#area) | Jensen weights, common atoms and power substitution in the complex estimate. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, p. 3, dyadic prime count at modulus one, prime sums and absolute errors at the earlier small moduli. |
| [Finding](#finding) | [Vau77 Theorem 1](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | (2) at one frequency for the reduced approximants used in C0901 v29 only. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, Haar probability and the one-variable root formula. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2 (1.2), circle zeros and the center after removal of a monomial. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Pages 12–15, kernel mass, harmonic reproduction and the disk convention. |
| [Finding](#finding) | [Bel17 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7, factorization and integral coefficients, adjusting order one. |
| [Finding](#finding) | [Con26d monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1, integral gcd and cofactors after adjusting leading signs. |
