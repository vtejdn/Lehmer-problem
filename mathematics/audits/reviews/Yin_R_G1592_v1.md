---
author: Yin
---

# Independent review of the growing-degree rational construction in C917 v63

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of the [statement of C917 v63](../../claims/Yin_C_G0917_v63.md#statement) at its stated rational scope.**
I found no mathematical gap or unresolved necessary premise in lines 1–507, including (1)–(12).
The common depth range varies with the input, the translates are prescribed, and the nonzero principal part belongs to the limiting function in \(w=z^n\).
The source note below identifies the classical discriminant estimate used at line 201.
This finding makes no Claim assessment or Task decision.

I completed this review at 2026-12-13T01:19 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in constructing or repairing the proof and received no proposer discussion or defense.
I read the fixed candidate and checked the mathematical premises and their uses before consulting earlier project review findings.
The inspected working file has 34,265 bytes and SHA-256 `6B9388ABAB290992351BEFC176FC686D1864953AE0B2EC663044EB40E3B80892`.
The line references use that file.

### Parameters, roots and the two depth scales (lines 10–36 and 68–154)

Fix \(Q,v\) first, then an odd \(K_0\ge21\), and take \(a\) through sufficiently large powers of two.
Here \(2LU=4QU<4\kappa<1\), \(2QU<\log 2\) and \(6Qv<(\log 2)/8\).
For the given example \(v/2=\kappa/(3Q)<u<v\) and \(Qv=2\kappa/3<\kappa<2Qv\).
The strict inequalities persist with \(a\mu\) in place of \(v\), proving both the first crossing and the complete list of dyadic levels.
The limit of \(6Qa\mu\) allows a fixed upper bound strictly below \((\log 2)/8\).

For \(r=L,2L\) the odd progression has \(r\) terms and gives the displayed sine quotient by geometric summation.
In particular \(H_L'(Qx_0)=L(-1)^Q\), so \(c=2e^{-(Q-1)U}/L>0\).
Rounding costs at most \(2Q^2U\) in \(NU\).
Thus \(\Delta\asymp a^{-1/2}\), \(qN_q=N+q-1\), \(4Q\mid N_q-1\), and \(N_q\Delta=o(1)\).
The odd choices satisfy \(s\sim\sqrt{\log a}\), \(m\sim e^a\), \(n=sm\) and \(\log n\sim a\).
All constants and eventual thresholds here permit dependence on the fixed parameters.

Each exterior binomial has \(b\) roots of log modulus \(\log|C|/b\).
Inversion supplies the interior list, and conjugation permutes the factors.
The paired product is monic reciprocal with constant one.
A dyadic power permutes the \(b\)-th roots of unity, so the powered polynomial is \(X^b-C^j\) and its reversal is \(1-C^jz^b\).
The exterior counts are \(Ln,2Lsm,2L,K_0n\).
Their contributions to \(a m(P^0)\) are \(LU/2,17LU/20,L/a,U\), respectively, since the midpoint average is \(17/20\).
This gives (3) and (4), with \(k=Bn+2L\), \(B=3L+K_0\).
The largest log modulus is eventually \(1/(2a^2)\), so \(g/\mu\to0\).
The \(4L\) deepest roots including inverses alone contribute \(Ld/a^4\to\infty\) after multiplication by \(d\).
The comparison with C855 v2 uses the archimedean expression in (SC17) on the scale of (SC20).
The identification with the full squared norm there requires a unit and is not applied here.

For \(Z_\beta=\beta^{-2a}\), coprimality gives the full \(n\)-th root lists of the principal phases with common radial factor \(e^{-U}\) before extraction.
The unperturbed \(Ln\)-gon splits into rotation orbits of size \(L\).
The angular displacements are \(O_Q(\Delta/n)\) radians, so the chord error relative to a rotated starting label is \(o(a^{-1/3}U/n)\), allowing both endpoints to move.
The minimum adjacent gap in turns is \((1+o(1))/(Ln)>2U/n\).
The principal arcs alone have length \(2LU\), total depth \(LU\) and \(k\) times the squared depth sum tending to \(BLU^2\).
Choosing \(K_0\) so this last number strictly exceeds the desired bound suffices.

For each varying parameter the odd indices give two copies of the \(L\) arguments modulo \(2\pi\) at \(-2d'x_1\).
Each copy lifts to an \(Lm\)-gon with an assignment of distinct labels.
The error divided by depth is \(O_{Q,v}(s\eta)=o(a^{-1/3})\).
Disjointness in v61 concerns labels, so overlap of these additional arcs has no adverse effect.
Both types fit strictly inside \([s_0,2s_0]\) with \(s_0=3U/(4n)\).
A fixed positive lower endpoint independent of \(a\) would be impossible.

The varying mass at \(kUt_j/n\) is \(2LUt_j/s\), the deepest mass \(2L/a\) vanishes, and the shallow mass \(2U\) tends in location to \(2BU/K_0\).
The Riemann sum and the principal contribution give exactly (5) with total mass \(2v\).
The bounded locations and vanishing tail prove tightness at infinity.
The middle term has density \(20Lx/(B^2U)\) on \((4BU/5,9BU/10)\).
On a smaller interval where the logarithmic projection is injective, its derivative \(1/(x\log 2)\) is bounded above.
Change of variables gives the Borel lower bound in v56 for the polygon subcollection as well as the full limit.

### All tested discriminants (lines 156–203)

Reciprocity identifies \(F_j\) with the monic polynomial on the powered roots.
Multiplying derivatives gives the indicated absolute binomial discriminant, including \(b=1\).
The radial contributions cancel internally between inverse partners, leaving
\[
  \sum b\log b=d\log n-4L\log n-4Ln\log s+2K_0n\log K_0.
\]
The cross terms are twice the unordered logarithmic resultants.
The \(b'\)-th powers of the first list occur with multiplicity \(g_0\), giving exactly the two exponents and the outer power in lines 166–172.
Factoring the larger modulus contributes \(jbb'\max(\ell,\ell')\).
Pairing with the inverse pair replaces the maximum by minus the minimum, giving a nonnegative combined contribution, also for self-paired inverse partners.

Off the deepest list distinct signed radii have log gap at least a constant times \(1/(asn)\).
Since \(R_0\ge n/s\), the exponent in the radial separation is at least a constant times \(1/(as^2)\).
With a deepest factor and different radii it is at least a constant times \(a^{-2}\).
Both give loss \(O(g_0\log a)\).
At equal radii the lengths agree, and the nonzero angular differences have the indicated fixed multipliers, including the factor \(1/2\) for the principal list.
For \(j/a\) below a sufficiently small fixed cutoff the distance is \(\gg_Q j/a\).
Above it only finitely many dyadic ratios through \(4Q\) occur.
An exact resonance splits by at least a constant times the corresponding perturbation, and a nonresonance remains separated.
Thus the only larger losses come from boundedly many deepest pairs with \(g_0=1\) and \(-\log\eta_*=n\).
These estimates exclude zeros uniformly, including at the two endpoint powers.
The total loss \(O(ns^2\log a+n)\) is \(o(d\log d)\) since \(s^2\log a=O((\log a)^2)=o(a)\).
The normalized Vandermonde row bound squared gives the reverse estimate \(d\log d+2(d-1)jm(P^0)\) for the log discriminant.
Here \(jm(P^0)\le4Q(v+L/a)\) and \(\log d=\log n+O(1)\).
This proves the full uniform second line of (1).

### Signed coefficients and primitive orders (lines 38–53 and 205–273)

The v62 folded list keeps every interior root unchanged.
The signs in \(X_q/Y_q\) give \(1-(-1)^l\) on the upper reflected difference and the opposite on the lower one.
For length \(b\), summing the roots of unity kills both powers and their reflections unless \(b\mid l\).
At \(l=bj\) the multiplicity \(b\) cancels from the denominator, and odd \(b\) preserves parity.
This gives (6) with the conjugated inverse powers and the normalization \(2/(qaj)\) at odd \(j\).

For the principal terms \(L/q\) is even, so \(L\nmid qj\) for odd \(j\).
The zero of \(H_L\) and its derivative in radians give the bound at lines 227–231 using \(\Delta/a=ce^{-NU}\).
Summing through \(N_q\) costs at most fixed multiples of
\[
  \frac{e^{(q-1)U}}{1-e^{-qU}},\qquad
  \frac{e^{(N+q-1)U/2}}{a(1-e^{-qU/2})}=O(a^{-1/4}).
\]
At \(j=N_q+l\) the linear term for even fixed \(l\) is \(2c e^{(q-1+ql)U}H_L'(q(1+l)x_0)\) by the congruence for \(N_q\).
The bounded second derivative gives error \(O_l(j\Delta)\), and reflection of the upper term and both lower terms give \(o(1)\).
Odd \(l\) gives exact zero.
Thus (7) agrees with v53 on the reference polygon, with the new choice of \(c\).

At the unperturbed varying and deepest angles, \(2L\) divides neither \(qj\) nor \(2qj\) for odd \(j\).
Equivalently the shifts of the odd indices by \(2L/q\) and \(L/q\) negate the corresponding lists modulo \(4L\).
The phase errors cost \(O_Q(j\eta)\) per varying parameter and \(O_Q(l\eta_*)\) for the deepest list.
Through \(2M_q\) the varying index satisfies \(j\le2sN_q\), so its exponential is at most \(e^{1.8qUN_q}=O(a^{27/10})\).
The three auxiliary absolute sums are bounded respectively by constant multiples of
\[
 s^2N_q a^{-21+27/10},\qquad
 (M_q/a)\exp(-n+2qM_q/a),\qquad
 (1+\log a)a^{-1+6/K_0}.
\]
All tend to zero since \(2qM_q/a=O(n\log a/a)\) and \(K_0\ge21\).
Only the principal prefix through \(M_q\) is required to be bounded.

At \(w=n(N_Q+2j)\) with \(j\ge0\) fixed, \(n\mid w/l\) is exactly \(l\mid N_Q+2j\) for divisors \(l\) of \(w\), even with shared prime factors.
For \(l>1\) the remaining principal index is at most \((N_Q+2j)/3\) by oddness.
The two terms in the pointwise bound at candidate line 230 are then \(O_j(a^{-1})\) and \(O_j(a^{-3/4})\), over at most \(O_j(\log a)\) indices.
All auxiliary divisor terms together cost \(o(1)\) since \(w\le2M_Q\) eventually and the multipliers have modulus at most one.
The derivative at \(Q(1+2j)x_0\) is \((-1)^j L(-1)^Q\).
Thus the signed limit is \(4(-1)^{Q+j}e^{2jQU}\), including \(Q=1\), proving (2).

### Analytic numerators and pole survival (lines 275–347)

The full list has \(4k\) occurrences with total depth \(6qa\,m(P^0)\).
The v29 factor equals \(-\gamma D_\gamma\), so its logarithmic derivative is unchanged.
Expansion gives
\[
 -zD_\gamma'/D_\gamma=\frac{\gamma z}{1-\gamma z}
                        -\frac{z/\bar\gamma}{1-z/\bar\gamma}.
\]
Subtraction cancels precisely orders below \(M\), leaving the coefficient \((1+j/M)r_{q,M+j}\) at \(j\ge0\) after shifting.
Summation gives (8) as a rational identity.
Conjugation makes the data real, and the cosine density has Fourier coefficients \(r_{q,l}\) at \(1\le l\le M\) and norm at most twice the prefix sum.
On the boundary \(zD_\gamma'/D_\gamma\) is the positive Poisson kernel of mean one.
The unsigned factors cancel possible poles with all multiplicities and have unit boundary modulus, while the reflected denominators vanish only outside.
Consequently
\[
 |B_q^*(0)|=e^{-6qa\,m(P^0)},\qquad
 \|B_q^*\mathcal F_q\|_{H^1}\le
 \frac{4k}{qaM}+\sum_{1\le l<M}|r_{q,l}|=O(1).
\]
Poisson averaging of the analytic product bounds every radial mean by the boundary mean.
This uses all occurrences, including shallow ones, without imposing a cutoff or agreement with an integer series.

For the principal piece the exponent \(nj\) carries weight \(j/N_q\), proving exact substitution of \(z^n\) in the reference function.
In \(w=z^n\) the unreduced denominator has constant one and degree at most \(8L\).
Its coefficients converge, and finite convolution with the translated coefficients determines all numerator coefficients since their degree is smaller.
Thus (7) gives the germ of the limit and uniform convergence on compact sets avoiding the limiting denominator zeros.
Removing \(e^{qUl}\) leaves a \(4Q\)-periodic list nonzero at zero.
It repeats infinitely often, so cancellation cannot remove every simple pole of the geometric denominator.
All surviving poles have modulus \(e^{-qU}\), and at \(Q\) the alternating even coefficients give exactly the denominator \(1+e^{2QU}w^2\).

On (9) the varying Taylor tail admits a geometric majorant of ratio \(e^{-0.05qU/s}\) before the linear weight.
Its weighted geometric sum is \(O(s+s^2/(sN_q))=O(s)\), giving \(O(s^2\eta a^{0.35})=o(1)\).
For the shallow list the first allowed index is bounded below by \(\lceil N_q/K_0\rceil\).
The shift leaves a nonnegative exponent there, the derivative weight cancels \(1/j\), and \(2-0.95K_0<0\).
The bound \(O(a^{-1+3/K_0})\) follows.
For the deepest terms the Taylor series need not converge there.
In (8) both \(|1-\gamma z|\) and \(|1-z/\bar\gamma|\) are \(\gg 1/a\) by the reverse triangle inequality since \(1/n=o(1/a)\).
At angle perturbation zero the signed rational sum vanishes identically.
Differentiating a numerator costs \(O_Q(M e^{qM/a})\) and a reciprocal denominator costs \(O_Q(a^2)\).
The resulting bound after perturbation is \(O_Q((1+a/M)e^{-n+qM/a})=o(1)\).
Each estimate is uniform over the annulus and all branches.

A small closed disk isolating one surviving pole lies inside the annulus in \(w\) and misses zero.
Each inverse branch is holomorphic near that disk.
On its boundary the integral with respect to \(dw\) tends uniformly in the branch to \(2\pi\mathrm i\) times the nonzero limit residue.
A pole-free branch would give zero.
This detects the principal part of the limiting function, or equivalently the limiting sum of residues in the disk.
It does not assert convergence of individual residues at splitting poles.
Indeed a single uncancelled principal upper occurrence on the real list has residue magnitude \(n|\gamma|^{M-n}/(qaM)\) in \(w\), of order \(\sqrt a/\log a\).

Only the principal upper radius occurs there, and
\[
 \frac{M_q}{\log b_q}\frac{qU}{n}
       =\frac{(N+q-1)U}{\log(qa)}\longrightarrow\frac32 .
\]
The inverse branches have arguments spaced by \(2\pi/n\) with deviations \(O(1/n)\) on that disk.
Since \(M_q/\log b_q=O(n)\), every angle admits a lift with bounded imaginary part and eventually real part in \([5/4,7/4]\).
One fixed rectangle therefore suffices for the stated lower probability, even taking a maximum over the finite level set.

### The difference and its sparse coefficient (lines 349–414)

Expansion at zero gives (10) with minus twice the trace difference, and division by \(qa\) for the constant-one root.
Only the length-one factors contribute to these traces.
Including inverses gives the two hyperbolic cosines.
At zero angle perturbation the derivative ratio is \(2(-1)^q\cos(qx_1)\), and \(H_{2L}'(2qx_1)>0\).
The bracket in line 367 tends to \(2(1-(-1)^q\cos(qx_1))>0\) since \(0<qx_1\le\pi/4\).
The second derivatives are bounded over the finite level set.
This proves (11), including nonvanishing despite its exponentially small size.

With \(\eta=\eta_*=0\), the sign symmetries leave a common factor of constant one and the shallow terms start above \(n\).
The principal difference has no term below \(n\), so convolution gives the exact coefficient at \(n\) in lines 381–385.
For \(q=1\), \(H_L(x_0/2)=1/\sin(x_0/2)\).
For even \(q\), \(H_L'(qx_0)>0\) and the ratio at half the angle is \(2(-1)^{q/2}\cos(qx_0/2)\).
The bracket in line 390 is strictly positive because \(\cosh(qU)>\cosh(qU/2)>0\).
Thus the absolute coefficient is \(\gg a^{-1/2}\).
There are \(O_Q(s)\) binomials of bounded coefficient length and bounded angular derivative length per product.
Submultiplicativity and the product rule bound the restoration cost by \((\eta+\eta_*)\exp(O_Q(s))=a^{-20+o(1)}\).

For \(F=X_q-Y_q\) on this restored real product the exponents lie in
\[
  \{hm+t:0\le h\le\lfloor 2d/m\rfloor,\ 0\le t\le8L\}.
\]
Thus the actual number \(r\) of nonzero terms is \(O_{Q,K_0}(s)\).
In Akhtari–Vaaler, Theorem 1.1, take \(N=r-1\) and let \(l\) be the zero-based **position** of exponent \(n\) in the ordered support.
Arbitrary gaps and a positive least exponent are allowed.
The measure in the theorem is multiplicative, giving
\[
 m(F)\ge\log|[z^n]F|-\log\binom{r-1}{l}
 \ge-\tfrac12\log a-O(1)-(r-1)\log 2 .
\]
The supremum bound from coefficient length gives \(m(F)\le O(s)\).
Using the small linear coefficient alone would give a lower bound of order \(-n\).
This proves (12) before rational approximation, without supposing the approximant stays sparse.

### One neighborhood and one rational lift (lines 416–479)

The exterior representatives give \(k\) distinct traces since equality allows only equality or inversion.
Conjugation makes the trace polynomial real, and multiplication of the quadratics gives the stated reciprocal representation.
At fixed \(a\) choose disjoint root disks respecting the circle and inversion pairing.
On their boundaries the positive minimum modulus allows strict Rouché comparison for all sufficiently close coefficients.
The same strict comparison applies on the large and small circles for each nonzero difference polynomial.
The logarithmic mean at radius \(R\) minus the unit mean counts each zero inside \(R\) with weight \(\log R-\log\max(1,|\alpha|)\), including weight \(\log R\) at zero.
This follows from centered Jensen after removing any initial monomial.
Zeros outside \(R\) contribute zero to the difference of means.
The mean at \(R\) is continuous by uniform nonvanishing and the finite interior sum is continuous with multiplicities.
This handles a degree drop and permits an additive change less than one in (12), proving the normalized limit zero even for negative measures.

The matched log tolerance changes \(a\mu\) by at most \(k/(a^2 n^2)\), and every selected depth or angle by \(O_Q(1/(a^2n^2))\).
Even multiplied by \(k\) the latter errors vanish.
They are \(o(a^{-1/3}/n)\), preserving the strict polygon margins and the principal gap.
The total mass errors vanish, the bounded scaled locations move uniformly by \(o(1)\), and the deepest logs remain asymptotic in magnitude to \(1/(2a^2)\).
All tested dyadic discriminants are nonzero on the reference lists, so their log absolute values can simultaneously change by less than one.
The trace differences admit the stricter relative error \(<1/2\) by (11).
For each level the absolute sum of coefficient changes through \(2M_q\) is a continuous finite sum vanishing at the center.
The \(1/a\) bound also controls each divisor sum in that range and covers every fixed translate eventually.

The principal denominator zeros in the \(w\)-annulus move \(O_Q(\Delta)=o(a^{-1/4})\) from their limiting positions.
The other radii miss the annulus strictly.
For fixed \(a\) the remaining inverse images are compact and the denominators are uniformly nonzero there, so the supremum condition in lines 446–450 holds in a neighborhood.
Every fixed contour used above is eventually retained.
The radial error times \(M_q/\log b_q\) is \(o(1)\), so the residue argument and scaled depths persist, and the same numerator estimate uses the perturbed \(\mu\) and prefix.
The intersection of all these open conditions is taken separately for each \(a\).
It requires no uniform precision as the number of powers, orders and branches increases.

Roots of unity of degree at most \(d^2\) form a finite set by the coefficient bounds on their monic integer minima.
The exterior roots can be varied in conjugate pairs and real singletons within the open conditions, adjoining their inverses.
Distinct group radii forbid quotients of modulus one across groups, and avoiding the finitely many doubled arguments handles each conjugate pair and its inverses.
No exterior and interior moduli coincide.
These strict exclusions persist on an open set in real trace coefficients by simple root matching.

Translation by two is invertible on monic coefficient space.
For a common denominator \(5^f\), prescribe the constant numerator of \(T(2+t)\) to be \(3\cdot5^f\bmod9\) and the other nonleading numerators to be zero modulo three.
The largest mesh \(9/5^f\) tends to zero, so one choice meets every preceding condition.
After clearing denominators the leading coefficient is a unit at three, as is the content.
The constant term of the primitive translate has valuation one at three, and the polynomial reduces to a nonzero monomial modulo three.
A proper rational splitting would give integral factors of unchanged positive degrees modulo three, both with constants divisible by three.
This proves irreducibility of \(T\).
The norm of \(\xi^2-4\) is \(T(2)T(-2)\), of valuation one since \(T(-2)\equiv(-4)^k\bmod3\).
A square would have square norm.
The quadratic lift therefore doubles the degree, and \(\xi=\beta+\beta^{-1}\) lies in the lifted field.
The degree \(2k\) proves irreducibility of \(P_a\), with both extreme coefficients one and all coefficients in \(\mathbb Z[1/5]\).
Any two roots generate a field of degree at most \(d^2\).
The finite exclusion now rules out all torsion quotients of distinct conjugates, hence all positive powers preserve degree simultaneously.
The fixed-degree closeness-to-one argument of v53 would not suffice here.

### The arithmetic comparison (lines 55–58 and 481–507)

The perturbed linear coefficient of the formal root has magnitude \(\asymp_Q e^{-n}/a\), eventually strictly between zero and one.
The permitted correction multiplies that root by \(A/B\) with constant one, adding an integer to its first coefficient.
Thus no correction supplies the integral germ of v51.
For comparison, at a genuine integer input the companion matrix congruence gives \(F_b/F_{2b}\in1+2bz\mathbb Z[[z]]\) for dyadic \(b\).
The scaled binomial coefficient of order \(h\) in its \(b\)-th root is integral at two by \(h-v_2(h!)\ge0\), and at odd primes root recursion divides by a unit.
Calling this root \(G\), the corrected rotation uses \((A/B)G(-z)/G(z)\).
This checks the orientation and arithmetic premise of v22, v25 and v51.
The present \(M_q\) are independent of any occupied Euler ranks.

I checked the necessary moving-order test directly at the scope of v62, with \(p=1\).
For a reciprocal monic integer minimum of a nontorsion unit with preserved power degrees, the Euler exponents \(e_h\) of \(F_1\) are integral by successive removal of the first remaining term.
Formal logarithms give \(e=K((T_h/h)_h)\).
For odd \(w\) the squarefree divisors of \(2aqw\) pair as \(l,2l\) with \(l\mid w\) squarefree.
Consequently \((K(x_q+r_q))_w=4e_{2aqw}\) in v62 notation, independently of corrections.
Cauchy–Schwarz with weights \(1/l\) yields
\[
  \frac{w}{V(w)}\operatorname{dist}((Kr_q)_w,4\mathbb Z)^2
    \le \sum_{l\mid w}(w/l)|x_{q,w/l}|^2 .
\]
For \(R=\max(d,2qw,2Q)\) and \(c_h=s_{ah}/\sqrt h\), the right side is at most
\[
 \frac4{a^2q}\sum_{\substack{t\le w\\t\ {\rm odd}}}
       |\sqrt2 c_{2qt}-c_{qt}|^2
 \le\frac{4(1+\sqrt2)^2}{a^2q}\sum_{h\le R}|c_h|^2 .
\]
The two index maps are separately injective.
With \(\rho=e^{-1/R}\), the series for \(-\log(1-z)\) on the folded list gives the smoothed energy of v62 (9).
Each diagonal term costs at most \(-\log(1-\rho)\).
Off the diagonal \(|1-\rho z|\ge\sqrt\rho\,|1-z|\), and the folded distance comparison bounds \(|1-z|\) below by the original powered distance divided by the two exterior normalization factors.
The ordered distances give the log absolute polynomial discriminant and the normalization costs \(2(d-1)a\mu\).
Dropping nonnegative collision losses and using \(\rho^h\ge e^{-1}\) through \(R\) gives \(\sum_{h\le R}|c_h|^2\le eB_a(R)\).
The integer discriminant is nonzero and \(R\ge d\), so \(B_a(R)\ll_Q d(\log(2\max(d,w))+a\mu)\).
For bounded \(a\mu\) this proves the sufficiency of v62 (12) for distance tending to zero.
This argument needs neither the sector lower bound of v62 nor the polygon selection theorem of v61.

Here \(d\asymp n\), \(w\asymp n\log a\), \(\log w\sim a\) and \(V(w)\le1+\log w\).
The size ratio is \(O(1/\log a)\).
Even the needed discriminant lower bound holds eventually by (1).
But the absolute limits at \(j=0,1\) are \(4\) and \(4e^{2QU}\), the second strictly between four and eight.
Its distance from \(4\mathbb Z\) stays positive.
This isolates the missing Euler integrality, without asserting an exact lattice equality at \(j=0\).

Finally \(D_a\) is a power of five and \(D_a^dP_a(z/D_a)\) is monic integral.
Thus \(D_a^hT_h\) is a rational algebraic integer for each positive \(h\).
In particular \(1\le D_a^{2a}|T_{2a}-T_a|\ll D_a^{2a}e^{-n}\), which gives the claimed denominator bound.
Any nontrivial content of \(D_aP_a\) would divide its leading coefficient and reduce the clearing denominator.
Its primitive logarithmic measure is \(\log D_a+\mu\to\infty\).
There is no conclusion for growing \(Q\), for bounded costs on genuine integer minima or for completion of either Lehmer contract.

### Sources and limits of reliance

I checked and accept the following inputs at their indicated scopes.

* [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) supplies probability Haar measure and natural logarithms.
  I checked [Hay59, Part I, §1.2, printed pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001), in particular the centered corollary (1.2) with boundary zeros.
  The height wording of Den09 and the defective general display of Hay59 are irrelevant here.
* I checked [AV19, arXiv:1810.12413v1](../literature/AV19/Yin_U001.md#av19-u001) directly on pp. 1–2, (1.2) and Theorem 1.1, (1.4)–(1.6).
  The one-variable induction on pp. 4–5 adds the bounds from differentiating the shifted polynomial and its reversal using Pascal's identity.
  I accepted the theorem at statement depth and did not re-audit the historical derivative inequality (2.5).
* I checked [Sin07 v2, pp. 1–2, Theorem 1.1](../literature/Sin07/Yin_U001.md#sin07-fixed-degree-continuity) for the positive continuous root function \(\max(1,|z|)\) asymptotic to \(|z|\).
  It attributes the continuity proved locally.
  I checked [Sha23, Corollary 7.44, pp. 83–84](../literature/Sha23/Yin_U001.md#rouche-disk) with Theorem 7.43 on p. 81 for multiplicities and [Corollary 7.26, (7.4), (7.6), p. 73](../../literature/pdf/Sha23.pdf#page=73) for the contour and simple residue.
* The [GMR18 v2 derivative, §7, p. 14, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) matches v29 after constant scaling.
  I checked [ABR01, pp. 12–15, 1.15–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) for positivity, mass one and reproduction on the disk.
* I checked [Con26d, Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6) for the primitive nonmonic argument and [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the integer comparison with \(2^h=2b\).
  The root calculation uses only the elementary witness-one case recorded in C858 v4 and proved in v22.

**Source follow-up for the candidate.**
Line 201 proves the classical Mahler discriminant bound without identifying it.
I checked the [Mah64 facsimile, Lemma 1, p. 257](../../literature/pdf/Mah64--reprint.pdf#page=2) and [Theorem 1, p. 261](../../literature/pdf/Mah64--reprint.pdf#page=6) against [Smy08, §9.1, (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
The column bound applies to the transpose, and the theorem gives \(d^d M(F_j)^{2d-2}\) for complex polynomials of degree \(d\ge2\).
The responsible author should cite this passage at line 201.
This is an attribution omission only.
The checks above supply the contour and radial mean references as well.
I found no other outstanding source issue at the scope used.
I did not recursively audit entire source proofs or perform proof-assistant verification.

After forming my findings I compared [R1576](Yin_R_G1576_v1.md#finding) with the reference calculations in v53.
The first 17,534 bytes of v53 match its recorded digest.
I also compared the relevant passages or bindings in [R1548](Yin_R_G1548_v1.md#finding), [R1550](Yin_R_G1550_v1.md#finding), [R1551](Yin_R_G1551_v1.md#finding), [R1572](Yin_R_G1572_v1.md#finding), [R1580](Yin_R_G1580_v1.md#finding) and [R1086](Yin_R_G1086_v1.md#raw-p2-whole).
The derivative and nonmonic references discussed in the earlier findings are present in v29 and v31.
I compared the underlying arithmetic and normalization bindings in [R1522](Yin_R_G1522_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding).
I checked the statement and polygon bindings of [R1590](Yin_R_G1590_v1.md#finding) for the definitions in v61.
I relied on no earlier verdict for the growing-degree argument.
My own checks of v61 and v62 cover only the interfaces listed below.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v63 statement](../../claims/Yin_C_G0917_v63.md#statement) | Entire fixed statement, example window, quantifiers, (1)–(2), both arithmetic defects and denominator bound. |
| [Finding](#finding) | [v63 parameters](../../claims/Yin_C_G0917_v63.md#parameters) | Rounding, all four collections, multiplicities, reciprocity, powered lists, (3)–(4) and raw divergence. |
| [Finding](#finding) | [v63 distribution](../../claims/Yin_C_G0917_v63.md#distribution) | Label disjointness, tolerance, range, turns, coverage, square sum, (5), tightness and arc domination. |
| [Finding](#finding) | [v63 discriminants](../../claims/Yin_C_G0917_v63.md#discriminants) | Binomial and resultant factors, inverse pairing, all radial and angular losses, simplicity and both bounds through the largest tested power. |
| [Finding](#finding) | [v63 signal](../../claims/Yin_C_G0917_v63.md#signal) | Reflection, sign, parity, (6)–(7), geometric bounds, Taylor error and top-level derivative. |
| [Finding](#finding) | [v63 errors](../../claims/Yin_C_G0917_v63.md#errors) | All auxiliary sums through twice the endpoint, proper divisors and every fixed translate in (2). |
| [Finding](#finding) | [v63 poles](../../claims/Yin_C_G0917_v63.md#poles) | Interpolation, analytic numerator, (8)–(9), weighted substitution, limiting principal part, all branches, lifts and probability. |
| [Finding](#finding) | [v63 difference](../../claims/Yin_C_G0917_v63.md#difference) | Both trace variations, (10)–(11), restoration, support count, ordered coefficient and both bounds in (12). |
| [Finding](#finding) | [v63 mesh](../../claims/Yin_C_G0917_v63.md#mesh) | All simultaneous strict conditions, degree drops, torsion exclusion, congruences, trace irreducibility, quadratic lift and all positive powers. |
| [Finding](#finding) | [v63 arithmetic](../../claims/Yin_C_G0917_v63.md#arithmetic) | Cyclotomic corrections, moving-order size and distance, trace integrality after clearing, denominator growth and primitive measure. |
| [Finding](#finding) | [v63 scope](../../claims/Yin_C_G0917_v63.md#scope) | Single input per dyadic parameter, fixed multipliers, limits of the rational tests and integer question. |
| [Finding](#finding) | [v61 statement](../../claims/Yin_C_G0917_v61.md#statement) | Small window and rotated pair for comparison only. |
| [Finding](#finding) | [v61 polygons](../../claims/Yin_C_G0917_v61.md#polygons) | Definitions, label disjointness, normalized arc lengths and the input-dependent common range. |
| [Finding](#finding) | [v62 statement](../../claims/Yin_C_G0917_v62.md#statement) | Distinction between the simultaneous lower bound and the separate arithmetic test. |
| [Finding](#finding) | [v62 budget](../../claims/Yin_C_G0917_v62.md#budget) | Exact folded traces, divisor weights, reciprocal integer hypotheses and the single-level consequence at \(p=1\). |
| [Finding](#finding) | [v62 reflection](../../claims/Yin_C_G0917_v62.md#reflection) | Ordered discriminant and smoothing in (9) with nonnegative losses discarded. |
| [Finding](#finding) | [v62 primitive](../../claims/Yin_C_G0917_v62.md#primitive) | Odd divisor pairing, factor four, (10) and the energy estimate at a single tested level. |
| [Finding](#finding) | [v62 moving](../../claims/Yin_C_G0917_v62.md#moving) | Sufficiency of (12) in the stated integer setting and the obstruction from two absolute limits. |
| [Finding](#finding) | [v56 statement](../../claims/Yin_C_G0917_v56.md#statement) | Logarithmic projection and Borel lower bound on an arc only. |
| [Finding](#finding) | [v53 statement](../../claims/Yin_C_G0917_v53.md#statement) | Fixed-degree precedent and permitted parameters for comparison. |
| [Finding](#finding) | [v53 polygon](../../claims/Yin_C_G0917_v53.md#polygon) | Reference angles, first variation and (15) with the chosen positive constant. |
| [Finding](#finding) | [v53 realization](../../claims/Yin_C_G0917_v53.md#realization) | Trace approximation and nonsquare norm argument only, with growing-degree exclusions checked afresh. |
| [Finding](#finding) | [v53 poles](../../claims/Yin_C_G0917_v53.md#poles) | Full-list convention, derivative weights, fixed-size rational function and contour comparison. |
| [Finding](#finding) | [v53 arithmetic](../../claims/Yin_C_G0917_v53.md#arithmetic) | Smaller polygon trace coefficient at both parities of the level. |
| [Finding](#finding) | [v51 scales](../../claims/Yin_C_G0917_v51.md#scales) | Integral formal root, signs and occupied ranks for comparison only. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Normalization of (8) and distinction from translated integer agreement. |
| [Finding](#finding) | [v34 interpolation](../../claims/Yin_C_G0917_v34.md#statement) | Fourier convention in (1) only. |
| [Finding](#finding) | [v32 statement](../../claims/Yin_C_G0917_v32.md#statement) | Folded data and signs in (1) with dyadic parameter replaced by \(qa\). |
| [Finding](#finding) | [v32 layer](../../claims/Yin_C_G0917_v32.md#layer) | Odd part of (7) for the integral comparison. |
| [Finding](#finding) | [v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | Ordered distance and smoothed folded series estimate. |
| [Finding](#finding) | [v31 mesh](../../claims/Yin_C_G0917_v31.md#mesh) | Nonmonic Eisenstein attribution after clearing only. |
| [Finding](#finding) | [v29 lists](../../claims/Yin_C_G0917_v29.md#lists) | Constant scaling of the individual factor and sign convention. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single boundary logarithmic derivative and its mean. |
| [Finding](#finding) | [v25 rotation](../../claims/Yin_C_G0917_v25.md#dyadic) | Orientation of the corrected formal root in (14) only. |
| [Finding](#finding) | [v22 root](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence, binomial valuations and integral extraction. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents by successive removal at every finite order. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at two after reversal. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected convention and inverse divisor operators only. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for a power of two only. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | (SC16)–(SC17) versus the unit scope of (SC20), comparison only. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral matrix powering at two for the comparison with genuine minima. |
| [Finding](#finding) | [C345 v401](../../claims/Yin_C_G0345_v401.md#collision) | Folded distance comparison alone, without any section hypotheses or collision estimate. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength and actual leading coefficient. |
| [Finding](#finding) | [AV19](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 at the ordered support position before rational approximation. |
| [Finding](#finding) | [Sin07](../literature/Sin07/Yin_U001.md#sin07-fixed-degree-continuity) | Fixed coefficient-space continuity attribution, including degree drops. |
| [Finding](#finding) | [Sha23 disk](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison with multiplicity at each fixed input. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, circle zeros and removal of the monomial at zero. |
| [Finding](#finding) | [Con26d](../../literature/pdf/Con26d--author.pdf#page=6) | Appendix A, Theorems A.2 and A.4 after clearing and removing content. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke boundary formula and constant scaling. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel mass and radial mean comparison. |
| [Finding](#finding) | [Sha23 contour](../../literature/pdf/Sha23.pdf#page=73) | Residue formula on each lifted disk in the power coordinate. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) for the integral companion comparison only. |
| [Finding](#finding) | [Mah64 determinant](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 applied to the transposed normalized matrix. |
| [Finding](#finding) | [Mah64 discriminant](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1, exact attribution of the upper bound proved at line 201. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9.1, (33) for comparison with the primary statement. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive integer normalization only. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer question for scope comparison only. |
