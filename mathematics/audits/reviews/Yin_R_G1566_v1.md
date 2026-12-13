---
author: Yin
---

# Independent review of the transfer from one dyadic orbit to the circle in C917 v43

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of [C917 v43](../../claims/Yin_C_G0917_v43.md#statement) at its stated conditional scope.**
At 2026-12-12T23:41 UTC I found no mathematical gap or unresolved necessary premise in (1)–(9) or in the concluding sufficiency argument.
This covers lines 1–330 of the 20,211-byte candidate with SHA-256 `DB7BE65569EC2528AE82A1E312281C53DE8F2CA01C2834806FDCF686A11962F9`.
The constants are absolute throughout the transfer.
The existence of a suitable grid is proved, while a common bound for the relative generators along shrinking inputs remains open.
This finding makes no adoption decision and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or its [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

Sheng Yin is the human record author.
I am a separate Codex reviewer with no role in developing or repairing the proof.
I received the fixed candidate and scope without proposer discussion, defense or a prior verdict.
I first reconstructed the implications and checked the needed mathematical inputs, including the arithmetic in v42 and the hypotheses and proof of the dyadic application in v25.
Only then did I compare the earlier findings specified below.
This is a mathematical review of the identified text, without proof-assistant verification or coverage of subsequent arguments.

### Exact arithmetic input from v42

I checked [v42](../../claims/Yin_C_G0917_v42.md#statement) through the forward realization in lines 1–184 of the 11,659-byte input with SHA-256 `96D174EE833D96A7CB20C88B04E9C2EC1D04C83DE12070071BF2C88998E56E6F`.
Write \(a=2^k\), \(k\ge2\).
Here \(d\ge2\) and \(n\ge(2d)^{256}>\max(4,2d)\).
Symmetry on the full list and algebraic integrality give \(F_j\in\mathbb Z[z]\).
Inversion permutes the bases and their product is one.
Since \(d\) is even, \(F_j(z^{-1})=z^{-d}F_j(z)\) and the same reciprocity holds after negation.
Hence \(T(z^{-1})=T(z)\) and \(T(-z)=1/T(z)\).
A torsion conjugate would make the original unit torsion, so the grid values are finite and nonzero.
Thus \(x\in K^\times\).
The conjugates of a positive power are exactly the distinct powers of the conjugates, which proves the equivalence in line 17 of v43.

The translate \((1+Z)^n+1\) is Eisenstein at two since the intermediate coefficients vanish modulo two and the constant is two.
This matches the [monic criterion, Con26d, Theorem 4.1, pp. 3–4](../literature/Con26d/Yin_U001.md#con26d-u001).
At any dyadic place \(v_2(\zeta-1)>0\) by reduction, so the intermediate terms there have valuation above one with \(v_2(2)=1\).
The leading term must balance the constant, giving \(v_2(\zeta-1)=1/n\).
The ramification index is thus at least \(n\), the degree, forcing a unique totally ramified place with residue field \(\mathbb F_2\).
The odd exponents give all embeddings and inversion pairs them over the real field \(K\) of degree \(n/2\).
Writing \(r=n/4\), successive squaring gives \(v_2(5^{2^h}-1)=h+2\) since the other factor at each step has valuation one.
Thus five has order \(n/2\) modulo \(2n\) and \(5^r\equiv1+n\bmod 2n\).
The exponent-five action \(s\) on \(K\) satisfies \(s^r=\tau\).

Both \(1\pm\zeta^j\) for odd \(j\) are conjugates of \(1-\zeta\) of norm two, supported at the same prime.
Conjugation fixes \(w_j=i(1+\zeta^j)/(1-\zeta^j)\), hence these are real units.
The identities \(w_{-j}=-w_j,\ w_{j+n}=-w_j^{-1}\), together with the possible signs of the image of \(i\), give stability of \(W_n\).
In particular \(\tau i=i\) and \(\tau w_1=-w_1^{-1}\).
In \(V=W_n/W_n^2\) the \(r+1\) generators bound the dimension from above.
For \(N=s-1\), characteristic two gives \(N^r[w_1]=[-1]\ne0\) by reality, and \(N^{r+1}[w_1]=0\).
Applying \(N^{r-j}\) at the least occupied index \(j\) proves independence of the chain and shows that every nonzero invariant subspace contains \([-1]\).

The kernel of reduction to unit square classes modulo four is invariant by uniqueness of the place.
If \(c^2\equiv-1\bmod4\) in the integers of the completion of \(K\), then \((c+i)/2\) satisfies \(Z^2-cZ+(c^2+1)/4=0\) and is integral above two.
Its difference from its conjugate is the unit \(i\), impossible since conjugation fixes the residue field.
Thus the kernel vanishes.
In particular \(v\in W_n\) congruent to one modulo \(2^{k+1}\) is \(b^2\) with \(b\in W_n\).
For \(k>1\) the two valuations of \(b\pm1\) sum to at least \(k+1\) and their minimum is at most one.
Changing sign in \(W_n\) gives depth at least \(k\), including \(b=\pm1\), so induction gives \(v\in W_n^{2^k}\).

For the congruence of \(x\), in \(F_{2j}(z^2)=F_j(z)F_j(-z)\) the diagonal term at \(2l\) is \((-1)^l([z^l]F_j)^2\), and the paired terms are twice integral polynomials.
The map fixes residues modulo two and gains one digit from any positive congruence depth since the sum of corresponding coefficients is even.
Comparing \(F_1,F_2\) and iterating \(k\) times yields \(F_a\equiv F_{2a}\bmod 2a\).
Substituting \(F_a=F_{2a}+2aU\) into \(X-Y\) leaves a bracket divisible by two since negation disappears modulo two.
Thus \(X-Y\) is divisible by \(4a\).
Translation preserves primitivity modulo two of \(Y\) since \(Y(0)=1\).
At \(\zeta-1\) the first odd translated coefficient gives the unique least valuation, at most \(2d/n<1\), while even coefficients cost at least one.
Consequently \(v_2(x-1)\ge k+2-2d/n>k+1\), without assuming \(Y(\zeta)\) is a unit.

This makes \(y=x\) admissible.
For any admissible \(y\), the local unit \(x/y\) has depth at least \(k+1\) relative to one and belongs to the specified subgroup.
Write \(x/y=\gamma^a\) with \(\gamma=\pm\prod w_j^{-c_j}\) as above.
Since the image of \(i\) has modulus one, at the embedding represented by \(z\) this gives
\[
 a^{-1}\log|\sigma y|=f(z)+\sum_{j\in I_n}c_jL_j(z).
\]
Each embedding occurs twice, so the sampled cost is exactly \(\lambda_K(y)/a\).
This supplies the integers on the chosen grid, without using the reverse inequality of v42, a parity adjustment, or any identification with a larger unit group.

### Grid basis and inverse, lines 51–147

Averaging \(z^m\) on \(\Omega_n\) gives zero unless \(n\mid m\), when it gives \((-1)^{m/n}\).
For \(j,l\in I_n\) this gives \(\langle E_j,E_l\rangle=2\mathbf1_{j=l}\).
The grid contains none of \(\pm1,\pm i\), so the symmetries leave one real coordinate per four points, exactly \(n/4\).
The circle has the same squared norm two at every positive odd frequency.
Odd multiplication permutes the odd residues modulo \(n\) up to sign, and lifting modulo \(2n\) retains the sign of the basis vector.
This gives \(T_\ell T_m=T_{\ell m}\) and \(T_{\ell+n}=-T_\ell\).
Subtracting the two radial logarithm series doubles the odd analytic coefficients, whose real parts give \(E_{\ell j}/\ell\).
On the grid the alternating periods give ordinary convergence to the radial sum.
On the circle square summability gives \(L^2\) convergence and the radial values identify the logarithm off finitely many points.
Thus \(\mathcal A\) has exactly the stated columns.
For \(J_D,K_D\) the net multiplier at divisor \(m\) in either composition is \(m^{-1}\sum_{l\mid m}\mu_{\rm M}(l)=\mathbf1_{m=1}\).
Truncated dilations are contractions, bounding each norm by \(1+\log D\).

The commuting signed permutations are unitary and simultaneous diagonalization gives characters of the odd residue group modulo \(2n\).
The values at \(-1,1+n\) are respectively \(1,-1\).
Every proper conductor divides \(n\), and \(1+n=5^r\bmod 2n\) with \(r\) even.
Hence each character has conductor \(2n\) and order greater than two.
The eigenvalue series is precisely \(L(1,\chi)\) with zero even terms.
I checked the [CDPR16 author version of 25 February 2016, Theorem 2.6 (1), p. 6](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=6).
Its unconditional lower bound applies with \(f_\chi=2n>1\), giving \(\|\mathcal A^{-1}\|\ll\log(2n)\) by orthonormality.
The following paragraph credits Landau and §3 uses the related character calculation for cyclotomic logarithms.
I accept the stated estimate at this scope without auditing Landau's proof.

I also checked the alternative in lines 109–128.
Both characters \(\chi,\chi^2\) have vanishing period sum.
With \(U=\log(2n)\), absolute summation through \(2n\) costs \(O(U)\) for the value and \(O(U^2)\) for its derivative.
The partial sums bounded by \(2n\) and the decreasing weights beyond \(2n\) give uniform tails \(O(1)\) and \(O(U)\) respectively, with convergence uniform down to \(\sigma=1\).
In the log Euler product at \(1+h>1\) the numerator at a prime power is \(3+4\Re w+\Re(w^2)\), equal to \(2(1+\Re w)^2\) for unit \(w\) and three at zero.
Thus \(1\ll h^{-3}|L(1+h,\chi)|^4 U\).
At \(h=cU^{-9}\) the lower bound is an absolute multiple of \(c^{3/4}U^{-7}\) and the loss is \(O(cU^{-7})\).
Small fixed \(c>0\) suffices for (3).
The sharper logarithm in (4) uses CDPR16.

Write \(B=B_0\) in the matrix estimates.
At row \(s\) the input for \(T_l\) is obtained from \(l^{-1}s\) since the transpose is \(T_{l^{-1}}\).
For odd \(1\le l<n\) the remaining alternating progression in \(\mathcal A-\mathcal A_0\) starts at \(l\) if \(l>B\) and at \(l+n\) otherwise.
The map to columns has multiplicity two since \(s\) is invertible modulo \(n\) and the representatives identify opposite residues.
Thus the squared row norm is at most \(2(\sum_{l>B}l^{-2}+B/n^2)\).
In \(\mathcal K_0\mathcal A_0\) the complete divisor sums through \(B\) leave only the identity.
For \(B<m\le B^2\) distinct products give different columns by \(2B^2<n\).
The divisor bound follows by multiplying \(h+1\le p^{h/4}\) for primes \(p\ge16\) and the finite suprema of \((h+1)p^{-h/4}\) for smaller primes.
The squared error per row is \(O(\sum_{m>B}m^{-3/2})=O(B^{-1/2})\).
The other error from \(\mathcal K_0(\mathcal A-\mathcal A_0)\) is \(O((1+\log B)B^{-1/2})=O(B^{-1/4})\) in row norm.
Right multiplication by \(\mathcal A^{-1}\) now yields (4).

### Rational coordinates and uniformity, lines 149–185

Put \(Q=2d\), so \(D=Q^{12}\), \(D_0=Q^4\), \(n\ge Q^{256}\) and \(B\asymp n^{1/4}\).
In particular \(D<n/2\), \(2B^2<n\) and \(2D^2 B<n\).
For positive odd \(s,s'\le D\) and positive odd \(m,m'\le DB\), coincidence of the columns requires \(sm'\equiv\pm s'm\bmod n\).
The sum of these positive products is less than \(n\), so the fractions are equal.
Equality also identifies their lifts modulo \(2n\) since both denominators are odd.
There is therefore one consistent sign per rational coordinate, across all rows.

The divisor \(j\mid s\) in \(J_D\) reads row \(s/j\), and multiplication by \(\mathcal K_0\) reads \(s/(j\ell)\) with weight \(\mu_{\rm M}(\ell)/(j\ell)\).
Grouping by \(m=j\ell\) proves (5) with \(m/j\le B\).
Dropping this restriction within \(m\le DB\) affects only \(m>B\), at squared row cost \(O(\sum_{m>B}\tau_0(m)^2/m^2)=O(B^{-1/2})\).
This estimate includes any newly occupied fractions.

For \(p^e\Vert m\) the local sum is one minus one if \(v_p(s)\ge e\), minus one if \(v_p(s)=e-1\), and zero otherwise.
Thus the surviving \(m=q s_q\) have reduced denominator \(q\) squarefree and weight \(\mu_{\rm M}(q)/(q s_q)\).
At fixed \(q\) each row uses only the numerator \(t=s/s_q\).
The column at \(t/q\) has squared norm at most \(\sum_{h\ge1}h^{-2}/q^2\) from \(s=th\), and different \(t\)'s have disjoint row supports.
Different \(q\)'s have disjoint input coordinates.
Summing the output norms by Cauchy–Schwarz gives operator norm at most \(\sum_{h\ge1}h^{-2}\), even with the cutoff.
On the embedded integral prefix only \(q=1\) contributes and the completed operator acts identically.
No such identity is assumed on arbitrary high grid coordinates.

Passing from rows to operator norm costs at most \(\sqrt D\), and left multiplication in (4) costs at most \(1+\log D\) per row.
Even with the weaker inverse the error is bounded by an absolute multiple of
\[
 \sqrt D(1+\log D)\log^7(2n) B^{-1/4}
 \ll Q^6 n^{-3/64}\le Q^{-6},
\]
since the logarithmic factors cost \(O(n^{1/64})\) and \(B\ge n^{1/4}/2\).
This proves both assertions of (3) with room in the required exponent, uniformly for larger grids.

### Grid choice and sampling, lines 187–231

Choose the block beyond both lower cutoffs so \(2^{4d}e^{-n^{1/4}}<1\) throughout.
If one base fails at \(n\), factoring \(1-(\rho^n)^{2^h}\) gives \(|1-\rho^{2^h n}|\le2^h|1+\rho^n|<1\) for \(1\le h\le4d\).
Then \(|1+\rho^{2^h n}|>1\), excluding every later failure for that base in the block.
The \(4d\) factors, with repetitions allowed, cannot exclude all \(4d+1\) choices.
The estimate below uses any grid satisfying (1), with all factors on the same grid.

For \(|\gamma|>1\), squaring gives \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
The constant logs sum to \(3a\mu\) on each side.
The radial series gives the coefficient \(-\rho^j/(2j)\) of \(\log|1-\rho z|\) at positive frequency \(j\).
Conjugation makes the combined coefficients real, and the change under \(-z\) removes all even modes.
Thus \(|b_j|\le 2d/(aj)\) and \(\|b\|_2\ll d/a\).
This is the factor of one half and the sign in [v32 (4)](../../claims/Yin_C_G0917_v32.md#coordinates).

For \(w=\rho z\ne0\) the minimum distance to one along the ray is at least \(\theta/\pi\) for \(0\le\theta\le\pi\).
Partial summation bounds the complex tail after \(D\) by \(2/(D|1-w|)\) when \(w\ne1\).
For \(0<\theta<1/D\) summation through \(\lceil1/\theta\rceil\) then gives \(O(1+\log(1/(D\theta)))\).
Remove one nearest point for this factor.
Even in a tie the remaining angle of rank \(h\) is at least \(\pi h/n\) by counting the \(h+1\) points in the centered arc.
With \(R=n/D\), the sum for \(h\le R\) is bounded up to constants by
\(R\int_0^1(1+\log(1/u))^2\,du=5R\), and \(\sum_{h>R}(R/h)^2\ll R\).
Thus the mean square away from the removed point is \(O(1/D)\).

At that point \(w^n=-\rho^n\) and \(e^{-n^{1/4}}\le|1-w^n|\le n|1-w|\).
Since \(|1-w|\le2\), the reflected real logarithm costs at most \(n^{1/4}+\log n+\log2\), while the partial sum costs at most \(1+\log D\).
Division by \(\sqrt n\) gives \(O(n^{-1/4})\), also for angle zero.
A zero base has zero tail.
The triangle inequality permits different exceptional points for different factors.
The low polynomial samples exactly as \(\iota_D\pi_D b\), so passing to coefficients divides the function error by \(\sqrt2\) and proves (6).
Applying (3) gives error \(O((d/a)(D^{-1/2}+n^{-1/4}+Q^{-4}))=O(1)\) in (7).
No uniform separation of all circle zeros from the grid was used.

### Integral transfer, lines 233–292

The sampled bound is \(\|p+\mathcal A c\|_2\le H/\sqrt2\).
Since \(\mathcal B_D\mathcal A c=J_D\pi_D c\) exactly, (7) and the bounded norm in (3) give \(\|v\|_2\ll 1+H\) for \(v=\pi_D b+J_D\pi_D c\) in (8).
No norm of \(c\) multiplies the error.
For \(D_0<j\le D\),
\[
 |(K_D\pi_D b)_j|\le 2d\tau_0(j)/(aj)\le 4d/(a\sqrt j)<1/(ad)<1/2.
\]
Thus on \(S\) integrality gives \(|c_j|\le2|(K_Dv)_j|\).

For \(h=|S|>0\), the common input indices of rows \(u,w\) divide \(g=\gcd(u,w)\).
Thus the absolute Gram entry is bounded by \(\sum_{l\mid g}l^2/(uw)\le Z_2 g^2/(uw)\), where \(Z_2=\sum_{m\ge1}m^{-2}\).
In a fixed row the ratios \(w/u=p/q\) in lowest terms are distinct.
The \(1/(pq)\) weights with \(pq>h\) sum to at most one, and those with \(pq\le h\) sum to at most \((1+\log h)^2\).
Taking the square root of the absolute row sum bound for the symmetric Gram matrix gives the restricted operator bound \(O(1+\log(2h))\).
This is the elementary variant in [C904 v227](../../claims/Yin_C_G0904_v227.md#integer), valid on the odd prefix.
Hence
\[
 \sqrt h\le\|c|_S\|_2\ll h^{1/4}(1+H),\qquad
 h\ll(1+H)^4,\qquad
 \|c|_S\|_1\ll h^{3/4}(1+H)\ll(1+H)^4 .
\]
For \(h=0\) the discarded sum is zero.
Each column of \(J_D\) has norm at most \(\sqrt{Z_2}\), so deletion costs \(O((1+H)^4)\) on the prefix.

Before deletion \(K_D(v-\pi_D b)=\pi_D c\), whence \(\|c'\|_2\ll(1+\log D)(1+H+d)\).
Above \(D\) each retained column costs \(O(\sqrt{j/D})\) by summing inverse squares for \(\ell>D/j\).
Cauchy–Schwarz and \(\sum_{j\le D_0}j\le D_0^2\) give tail cost
\[
 O\big(Q^{-2}(1+\log D)(1+H+d)\big)=O(1+H).
\]
The remaining tail of \(b\) is \(O(d/(a\sqrt D))\).
Restoring \(\sqrt2\) for the function norm proves (9), also for \(H=0\).
No estimate on the deleted exponents above \(D\) is required.

### Joined implication and quantifiers, lines 294–330

Use the realized vector at that very \(n\).
Splitting the signed powers of \(1\pm z^j\) between numerator and denominator produces integral cyclotomic products with the signs fixed at zero, including empty products.
The corrected logarithm divided by \(a\) is exactly the function in (9) almost everywhere.
If \(R_*=\max|\beta|\), then \(R_*>1\).
At a zero corresponding to a base of modulus \(R_*^{2a}\) in \(F_{2a}(z)\), neither \(F_a(z)\) nor \(B\) vanishes.
Vanishing of \(F_{2a}(-z)\) would give opposite \(2a\)-th powers and a collision at \(4a\).
Thus the difference is nonzero even with common factors elsewhere, and its total log measure is nonnegative by integrality.

I used the [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2, (1.2), printed pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001).
After removing any initial monomial the center value is nonzero, and the centered real formula admits circle zeros with integrable logarithms.
Neither a degree normalization nor the defective general display in the electronic edition of Hay59 is needed.
Each \(F_j\) has measure \(j\mu\) by the full base list, so each corrected term has measure \(3a\mu\).
For their log moduli \(u,v\), integration of \(\log2+(u+v+|u-v|)/2\) bounds the difference cost by
\[
 \log2+3a\mu+\tfrac a2\|f+\textstyle\sum c'_jL_j\|_1 .
\]
Probability arclength bounds this norm by the quadratic norm, giving both inequalities in (2) with one absolute constant.
At fixed \(P,a,n\) choose admissible \(y\) with \(\lambda_K(y)/a\le\mathcal R_n+\epsilon\).
Taking the infimum over products and then letting \(\epsilon\downarrow0\) gives the claimed substitution without any attainment assumption.

I checked the separate use of [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) on \(A^aX,B^aY\) in precisely that order.
The dyadic congruence gives \(F_a/F_{2a}=1+2azD_*\) with \(D_*\in\mathbb Z[[z]]\).
Its constant-one formal \(a\)-th root \(G_a\) is integral since
\(v_2((2a)^l\binom{1/a}{l})=l-v_2(l!)\ge1\) for \(l\ge1\), and at odd primes recursion divides by a unit.
Thus the corrected ratio has integral formal root \((A/B)G_a(-z)/G_a(z)\).
The maximal base supplies a nontorsion divisor.
The total of the two measures is \(6a\mu\), irrespective of repeated cyclotomic factors.
With root order \(b=a\) and \(L_a=\min(\log a,\log(1/(6a\mu)))\), both \(6a\mu\le e^{-L_a}\) and \(L_a\le\log b\) hold.
In v25 the occupied indices through the newly chosen endpoint are unchanged by raising the root to \(b\), since the Euler exponents multiply by \(b\).
For \(t=\lfloor e^{L_a/32}\rfloor\) the radial error factor \((1+t)^2\le4b^{1/16}\) is absorbable against \(b\Psi(L_a)\) for large \(L_a\).
This checks why the bound is for the actual difference and is uniform in the pair, even when the endpoint depends on it.

Failure of the full gap supplies positive total log measures tending to zero.
Below \(\log2\), factoring out zero roots and scalar content leaves a positive-measure irreducible unit factor since the absolute endpoint coefficients of each remaining factor are bounded by its multiplicative measure.
At a degree drop put \(E=\mathbb Q(\alpha^j)\), \(e=[\mathbb Q(\alpha):E]>1\), \(\gamma=N_{\mathbb Q(\alpha)/E}\alpha\).
The norm is a unit with \(\gamma^j=(\alpha^j)^e\), and the \(e\) extensions of each embedding of \(E\) give the same modulus of \(\alpha\).
Thus \(m(\gamma)=m(\alpha)/[E:\mathbb Q(\gamma)]>0\) and the degree strictly drops.
Iteration terminates with all powers preserving degree.
[Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity at this endpoint below the multiplicative threshold \(\theta_0>1\) with \(\theta_0^3-\theta_0-1=0\).
The inverse pairs have no fixed points by nontorsion, giving even degree and constant one.

On an infinite subsequence of each such shrinking family, the proposed dyadic \(a\to\infty\), \(a\mu\to0\) force \(L_a\to\infty\).
Thus v25 forces every corrected cost divided by \(a\) to be at least an absolute multiple of \(L_a^{1/4}/(\log L_a)^3\to\infty\).
One admissible grid and generator per selected input with a common finite \(H\) would give at most \(3\mu+(\log2)/a+C(1+H)^4\) for the constructed pair, a contradiction.
The hypothesized \(H\) may depend on the family.
Pointwise finiteness of \(\mathcal R_n\) and freedom to enlarge the grid do not supply this uniformity.
There is no inference from a small difference back to a small quadratic norm.

### Evidence and limits

I found the source identifications sufficient for the uses above.
The [MP10 matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) at prime two and exponent \(k+1\) on the integral companion matrix, with coefficients reversed, and the [PS24 root test](../../claims/Yin_C_G0858_v4.md#root-test) with witness one agree with the arithmetic checked directly here.
I used the recorded source inspections for Jensen's formula and Smyth's theorem within the scopes above.
I did not re-audit the original external proofs.

After my direct arithmetic checks I compared [R1565](Yin_R_G1565_v1.md#finding) on the same v42 digest.
Its qualification about v42 line 25 is consistent with the use here.
Full degree suffices for nonvanishing in v43, which makes no necessity claim.
R1565 separately records a bibliographic follow-up for Milne's notes.
The valuation calculation above supplies the needed field assertion directly.

For the determinant lower bound I used the [selected v25 result](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) with the independent coverage of [R1544](Yin_R_G1544_v1.md#finding).
Its 35,016-byte candidate matches the current v25 prefix by SHA-256, with the assessment following it.
The 14,112-byte v24 prefix, v22 and C147 v210–211 also match the inputs identified there.
I checked the dyadic specialization, reduction, exponent count and absorption directly, and compared [R1543](Yin_R_G1543_v1.md#finding) for the radial input and [R1126](Yin_R_G1126_v1.md#finding) for the degree and power steps.
I rely on R1544 for the underlying finite contradiction, analytic estimates and disk argument at their reviewed scope.
Those results enter only the final sufficiency comparison.

I compared the elementary Gram estimate with [R562 v1941](Yin_R_G0562_v1941.md#finding) and the reflected logarithm with [R1551](Yin_R_G1551_v1.md#finding).
The first 15,475 bytes of the current v32 file differ from the candidate identified by R1551’s digest.
I checked the needed factor calculation and signs directly in the current [v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates), file SHA-256 `712ACE98C34D00708220A2DB6E0740AF8C90F3CA06717B065928439F01A71CB6`.
The calculation agrees with v43 and requires no transfer of the earlier whole-proof verdict.
I make no finding on changes elsewhere in v32.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v43 statement](../../claims/Yin_C_G0917_v43.md#statement) | All hypotheses and assertions of (1)–(2), grid existence, constant-one products, absolute constants and the infimum. |
| [Finding](#finding) | [v43 operator](../../claims/Yin_C_G0917_v43.md#operator) | Symmetries, norms, signed permutations, series, finite inverses and both estimates in (3). |
| [Finding](#finding) | [v43 inverse](../../claims/Yin_C_G0917_v43.md#inverse) | Character hypotheses, CDPR16 Theorem 2.6 (1), elementary alternative, row errors and (4). |
| [Finding](#finding) | [v43 aliases](../../claims/Yin_C_G0917_v43.md#aliases) | Signed residue identification, (5), truncation, prime powers, denominator norms and the full proof of (3). |
| [Finding](#finding) | [v43 sampling](../../claims/Yin_C_G0917_v43.md#sampling) | Arbitrary lower cutoff, simultaneous avoidance, reflected series, exceptional samples and (6)–(7). |
| [Finding](#finding) | [v43 transfer](../../claims/Yin_C_G0917_v43.md#transfer) | Exact recovery, (8), integer support estimate, deletion, tails and uniform (9) for every feasible vector. |
| [Finding](#finding) | [v43 joined proof](../../claims/Yin_C_G0917_v43.md#joined) | Same-grid realization, products, nonvanishing, both bounds, infimum, shrinking families and exact sufficiency quantifiers. |
| [Finding](#finding) | [v42 setup](../../claims/Yin_C_G0917_v42.md#statement) | Reciprocity, (1), (2), nonemptiness and forward realization in (3) for the integral inputs of v43. |
| [Finding](#finding) | [v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic place, embeddings, exponent five, real units and action on the specified subgroup. |
| [Finding](#finding) | [v42 powers](../../claims/Yin_C_G0917_v42.md#powers) | Full proof of (4), square classes, injectivity, valuations and sign induction. |
| [Finding](#finding) | [v42 congruence](../../claims/Yin_C_G0917_v42.md#congruence) | Coefficient iteration, extra digit and evaluation of the denominator for integral inputs. |
| [Finding](#finding) | [v42 realization](../../claims/Yin_C_G0917_v42.md#comparison) | Admissibility of x, forward extraction and exact sampled cost through line 184 only. |
| [Finding](#finding) | [v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates) | Linear factors, reflected boundary values and the sign and factor of two in (4) only. |
| [Finding](#finding) | [Elementary Gram estimate](../../claims/Yin_C_G0904_v227.md#integer) | Restricted rows, elementary ratio sum and support argument on odd indices. |
| [Finding](#finding) | [v25 statement](../../claims/Yin_C_G0917_v25.md#statement) | Conditions of (2) for the corrected pair and uniformity over both products. |
| [Finding](#finding) | [v25 determinant](../../claims/Yin_C_G0917_v25.md#determinant) | Endpoint count, radial implication and absorption with the separate bound on the logarithm of the root order. |
| [Finding](#finding) | [v25 dyadic bound](../../claims/Yin_C_G0917_v25.md#dyadic) | Application of (14), total measure, scale, subsequence criterion and reduction from the unrestricted question. |
| [Finding](#finding) | [v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | Full multiplicities in (16) at two only. |
| [Finding](#finding) | [v22 root](../../claims/Yin_C_G0917_v22.md#power) | Dyadic integral extraction and orientation of the rotated quotient used by v25. |
| [Finding](#finding) | [Power coefficients and units](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient contraction at two, factor reduction and endpoint hypotheses. |
| [Finding](#finding) | [Matrix specialization](../../claims/Yin_C_G0345_v206.md#congruence) | MP10, Theorem 1.1(ii), p. 184, for the companion matrix at two. |
| [Finding](#finding) | [Root criterion](../../claims/Yin_C_G0858_v4.md#root-test) | PS24 v1, Theorem 1.1 and Proposition 1.2, dyadic witness one only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, positivity, degree drop and total measure in (17)–(19). |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocal convention and multiplicative threshold in §5.1 (15). |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 applied to the nontorsion endpoint. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability arclength, multiplicities and leading coefficient. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two applied to the translated dyadic polynomial. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Circle zeros, initial monomial and real logarithmic means in the determinant estimate. |
