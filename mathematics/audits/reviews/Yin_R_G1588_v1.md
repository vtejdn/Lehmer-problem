---
author: Yin
---

# Independent review of the scale alternative for long Taylor agreements

<a id="finding"></a>
## Whole-proof finding on C0917 v59

At 2026-12-13T00:58 UTC I found **no mathematical gap in the whole argument of [C0917 v59](../../claims/Yin_C_G0917_v59.md#statement)**, SHA-256 A14990819ADCD9EEDE3E1DA4429C478C059051E5AE7003563459DA9F043CDDC1.
I recommend acceptance of (3) and conclusions 1–3 under (1), the pole budget and (2), on a subsequence of the indices in (2).
The proof needs no hypothesis on pole probabilities at any scale.
This finding makes no Claim or Task decision.

I was the separate Codex reviewer for Yin, the human record author, and took no part in development or repair.
I received the fixed candidate, review instructions and access to the rules and mathematical inputs, without proposer discussion or defense.
I checked the argument, the required reasoning of C0917 v36–v40 and the underlying collision directly before consulting the corresponding findings.
I then compared the relevant scopes and bindings of [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding), [R1562](Yin_R_G1562_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding).
I assessed the current dependency texts at the anchors below without assuming byte identity with the earlier drafts.
No earlier verdict supplies the modified inductions.

### Quantifiers and translation

On the selected indices \(D_i=o(m_i)\), \(m_i=o(N_i)\) and \(m_i\to\infty\), with no need for \(D_i\to\infty\).
Write \(M_i\) for the actual pole sum with orders.
Its upper limit is at most \(M_0\) on every further subsequence.
The negation used in the descent excludes **any** further subsequence giving both 1 and 2 at \(1\le R_i=o(D_i)\), including one obtained by several translations.
It says nothing about the absence of poles.
If that negation fails, the smaller-scale conclusion already holds.

In (5) regularity of \(K_i^\circ\) is formal, i.e. absence of negative powers in the integral series.
There is no convergence assumption on the tail of \(K_i\).
Regularity of \(F_i^\circ\) is holomorphic.
Suppress the index and write \(K-V=z^l K^\circ\).
The identity
\[
 (1+\partial/N)(z^l f)=z^l(1+l/N)(1+\partial/(N+l))f
\]
shows that the analytic numerator of the translated germ vanishes to order at least \(l\) by (1), since \(l<m\).
It gives the second congruence up to \(m-l\), hence at every allowed shorter horizon.

For another shift \(0\le e<h\), the agreement of \(U/W\) below \(e\) makes the next series integral after division by \(z^e\).
Each binomial in \(W\) has constant one and no zero in the open disk, so this subtraction is rational, holomorphic there and integral at zero.
The new total subtraction is \(V+z^l U/W\).
The two scalar factors multiply to \(1+(l+e)/N\), the new parameter is \(N+l+e\), and \(1\le h'\le h-e\le m-l-e\).
At every nonzero point a holomorphic subtraction leaves the pole order unchanged and the dividing factor is a local unit.
Thus the entire pole divisor, and in particular \(M_i\), is preserved.

The new clearing factor \(B^\circ W^2\) has the old constant and supremum at most \(\|B^\circ\|_\infty\ell(W)^2\).
Before division, the cleared numerator is
\[
 W^2 A^\circ-B^\circ\left(UW+
       \frac{W\partial U-U\partial W}{N+l}\right).
\]
Its integral means are bounded by
\[
 \ell(W)^2\|A^\circ\|_{H^1}
 +\|B^\circ\|_\infty\ell(U)\ell(W)
 \left(1+\frac{\deg U+\deg W}{N+l}\right)
\]
for \(U\ne0\), with the second summand omitted for zero subtraction.
The degree bound \(O(m)\) suffices.
Dividing by \(z^e\) preserves the Hardy norm by taking the increasing radial means to their limit at one for each index, and the scalar divisor is at least one.
All bounds may depend on the fixed finite sequence of operations.
In particular \(h'/(N+l+e)\to0\).
The translated \(K^\circ(0)\) may vanish, and no Blaschke degree bound at the new scale is needed.

### The stopping argument and the torus inputs

Consider first a completed quotient with the initial scalar and zero face prescribed in v59.
This check applies also at \(R_i=D_i\) once those properties have been proved there.
Eventual strict signs give the finite order separations in v36 and eventual injectivity on every fixed finite support.
The assumed ratio limits then give a nondecreasing \(\lambda\) and, with the normalized supports, ordinary polynomial specializations of degrees \(O(R_i)\).
The kernel splits off since the image is finitely generated and torsion-free.
Restriction of characters therefore pushes Haar probability to Haar probability on the dual of the kernel.
Each allowed binomial has logarithmic measure zero.
By separating finite supports in an integral coordinate and applying Jensen on its circle, the extremal coefficients give lower bounds by their log moduli.
This proves integrability of the logarithm and nonnegativity for nonzero integral Laurent polynomials, so additivity gives \(m(Q_0)=0\).

I checked the following parts of v36.

* For a rationally coprime pair a primitive separating coordinate gives unit end coefficients after monomial removal.
  Gauss's lemma gives a nonzero resultant over the complementary variables, still nonzero over \(\mathbb C\), and the ends exclude factors in the base alone.
  This proves complex coprimality.
  In any complex parameter neighborhood one can choose complementary coordinates with resultant nonzero at \(s=0\).
  Along their flow only countably many \(s\) remain possible for common zeros, each forbidding finitely many last coordinates.
  On a rational disk with denominator nonzero on the boundary, the product of numerator values at the denominator zeros, with repetition, is holomorphic in nearby parameters by the contour power sums and Newton identities.
  The preceding choice makes this product nontrivial.
  Its zero set on the real torus is null by the identity theorem on arcs and Fubini.
  Countably many disks and neighborhoods suffice, and evaluation at zero discards identically zero restrictions on a null set.
  Monomial pairs and rank zero cause no exception.
* If almost surely there are no right half-plane zeros, Haar translation makes the average of the harmonic logarithms a function of the real part alone.
  A uniform upper bound on any compact disk allows averaging the mean identity by subtraction and Tonelli.
  Continuity at finite parameters follows from the one-variable root formula with fixed nonvanishing extreme coefficients on compact parameter intervals.
  The average is affine, nonnegative by the initial unit, and has upper limit at infinity at most \(m(Q_0)=0\) by truncating the logarithm below.
  It vanishes through the endpoint zero.
  Boyd's measure-one characterization after a monomial shift then gives divisibility by binomial products, using one binomial per cyclotomic occurrence and reversing negative exponents by units.
  This verifies the implication of assertion 1 needed here.

Consequently failure of full divisibility forces a positive Haar measure set of characters with a right half-plane zero.
Testing the minimum modulus on countably many compact rectangles makes the event measurable and gives one rectangle of positive probability bounded away from the imaginary axis.
The identically zero exceptional restrictions do not contribute.

For v37 use \(h_i,N_i+l_i,R_i\) in place of its \(m_i,N_i,R_i\).
Both ratios to \(R_i\) diverge since \(h_i/R_i\to\infty\) and \(h_i\le m_i=o(N_i)\).
The Euler operator preserves the congruence ideal, so both agreements in (5) give v37 (1).
The following checks of parts 2 and 3 do not use its exclusion assertion.

* The random characters from \(\nu_i\) tend in law to Haar since every fixed nontrivial Fourier mode has eventually zero mean.
  The finite restricted sums converge locally uniformly along convergent phases.
  Clearing by \(Q_i^2\) leaves a numerator bounded in \(H^1\) and vanishing through order \(h_i-1\) after subtraction of the derivative term.
  That term costs \(O(R_i/(N_i+l_i))\) by the degree and length bounds.
  Thus at \(s=v+it\), \(v>0\), the mean absolute residual \(q_i^2a_i-b_i p_i q_i\) is \(O(e^{-v h_i/R_i}+R_i/(N_i+l_i))\) in v37 notation.
  Disk averaging on a slightly larger compact neighborhood gives convergence of the expected compact supremum to zero.
* With \(D_*\ge1\) bounding the clearing factors and \(c_*>0\) bounding their constant moduli from below, centered Jensen bounds the loss from \(|b_i(1)|<\delta\) by \(\log(D_*/c_*)/\log(D_*/\delta)\) for \(0<\delta<1\).
  Off this event and an event of probability tending to zero for the residual, subsequential limits \(b\) are holomorphic and nontrivial.
  About a denominator zero of order \(k\) choose a disk with numerator zero-free and boundaries avoiding zeros of \(b,q_\chi\).
  If \(b\) has \(u\) zeros there, the three strict disk comparisons for \(b_i,q_i,q_i^2a_i\) give counts \(u,k,u+k\).
  Thus \(a_i\) has \(u-k\) zeros and at least \(k\) actual poles survive cancellation in \(a_i/b_i\).
  For a nonnegative continuous compact test, the disks can be chosen to keep the sum of their weighted lower bounds above any strict threshold below the limiting count.
  A contrary sequence of retained phases tending to that character would contradict the disk comparison.
  Taking increasing open unions of these neighborhoods with bounded starting indices, then sending \(\delta\) to zero, gives the probability inequality in v37 (6).
  Integration over thresholds and Fatou give the expectation inequality.
* For the averaged logarithm \(\mu(v)\), a separating circle coordinate keeps a coefficient of fixed nonzero modulus from exponent zero and uniformly bounded degree \(d\).
  The estimate of every coefficient by \(2^d e^{m(T)}\) bounds the fiber means below, and the length bounds them above.
  The centered root logarithms have uniformly bounded second moments by the integrability of \(1+\log^2|t|\) near zero.
  Truncation now gives both endpoint limits \(m(Q),m(Q_0)\), and justifies Fubini also under imaginary translation.
  Integration off small circles about the zeros gives \(+2\pi k\) for an order \(k\) in the distributional Laplacian.
  For a nonnegative smooth compactly supported imaginary weight \(\psi\) of integral one, summing **all** lifts of a pole \(a\) gives mean weight \(1/(2\pi R_i)\) at \(v=R_i\log(1/|a|)\), preserving order.
  Hence smooth real tests \(0\le\phi(v)\le v\) of compact support in the open ray give \(\int\mu\phi''\le\liminf M_i\).
  The tests of v37 increase to \(v\), and their second derivatives have integrals \(1,-1\) on the two transition intervals with bounded absolute integrals.
  The resulting identity is
  \[
    m(Q)-m(Q_0)=2\pi\int_{\widehat\Gamma}
      \sum_{q_\chi(s)=0,\ \Re s>0}(\Re s)\psi(\Im s)\,d\chi
       \le\liminf_i M_i .
  \]
  Choosing \(\psi\) positive on the imaginary projection of the rectangle makes this strictly positive.
  In particular \(0<m(Q)\le M_0\), and the last exponent must have positive weight since otherwise \(Q=Q_0\).

Finally \(2^{1/8}<5/4<\theta\), where \(\theta^3-\theta-1=0\), by the eighth power and the cubic's value \(-19/64\) at \(5/4\).
The truncation from below of the fixed logarithm and weak convergence give \(\limsup m(Q_i)\le m(Q)<\log\theta\).
For large \(i\) the leading coefficient is a unit since the multiplicative measure is below two.
Every monic irreducible factor has measure below \(\theta\).
The constant excludes zero, \(z-1\) reverses with sign, and Smyth gives reciprocity for the others.
Injectivity on the support and its reflection about half the last exponent lifts the identity with sign as in v36 (3).
This completes the stopping test without restricting zeros to a line.

### Why the three descents work without pole exclusion

Assume henceforth the smaller-scale conclusion is unavailable on every subsequence.
The use of v39 is through its constructions.
I use neither its original hypotheses \(\mathcal P(m)\) and \(\mathcal P(R)\) nor its invocation of v37 part 1.

**Expansion and reduction.**
Normalize the least denominator exponent to zero and remove the gcd with this normalization in the integral Laurent ring, including any common integer content.
Least exponents add, and specialization keeps every fixed leading comparison eventually.
The common factor has nonzero specialized constant and cancels in the rational Taylor ring.
A negative initial exponent of the quotient would contradict agreement with an integral power series.
A positive numerator shift remains allowed.

At any scale \(S_i\ge1\) used for the expansion let \(\Lambda=\ker\lambda\) for the corresponding weight limit.
The finite positive weights of \(Q\), if present, have a positive minimum.
Thus only finitely many powers and weights in v38 (1) contribute below each fixed cutoff, even for dense image.
For a nonzero coefficient write \(C_v=X^{\alpha_v}D_v\) with both polynomials of \(D_v\) starting at zero in \(\Lambda\).
With the lift \(\widetilde v\) the ordinary shift \(d_{i,v}=\nu_i(\widetilde v+\alpha_v)\) has ratio to \(S_i\) tending to \(v\).
It is eventually nonnegative by positive weight or, at zero, by the initial order of \(P_0/Q_0\).
The specialized kernel degrees are \(o(S_i)\).
In v39 (9) the exact finite geometric remainder and omitted groups have denominators with nonzero constant and numerators of finitely many weights strictly above the cutoff.
This gives a strict margin \(\eta S_i\) for some fixed \(\eta>0\) beyond that cutoff in ordinary orders, also when the remainder vanishes.
One never specializes an uncontrolled infinite tail.

Localized predecessors give a sum \(U_i/W_i\) of the required form after shifting and clearing their finitely many denominators.
The normalized numerators start at zero since the binomials and \(D_v\) do.
Lengths and factor counts are bounded for this step, and degrees are \(O_v(S_i)=O_v(m_i)\).
Subtracting the full predecessor fractions removes their later contributions as well.
The margin at \(v\) ensures agreement below \(d_{i,v}\) and agreement with the normalized \(D_v\) after shifting for any positive length \(b_i\) satisfying
\[
 d_{i,v}+b_i\le h_i,\qquad d_{i,v}+b_i-1\le(v+\eta)S_i .
\]

**The face criterion.**
I checked v38 (2) for the reduced pair.
For any prime \(\pi\) of \(\mathbb Z[\Lambda]\) avoiding all allowed products, localization of every coefficient puts the series in its valuation ring coefficientwise.
Some \(Q_v\) has valuation zero, since otherwise multiplication by the series puts every \(P_v\) in the same prime by contraction, contradicting integral reduction.
An integer grading positive on the finite positive supports exists by rational approximation and gives finite sums in each degree.
Independent Laurent parameters preserve a valuation-zero term even at coincident degrees under the Gauss valuation.
The twist \(t_j\mapsto t_jz^{w_j}\) is invertible before passage to the parameter field, and \(Q^*(0)=Q_0\ne0\) excludes a common power of \(z\).
The coprime polynomial Bézout identity thus gives \(Q^*(S^*U+V)=\pi^a\) after clearing valuations.
Nonzero reduction of \(Q^*\) in the residue series domain permits division of the other factor by \(\pi\) successively \(a\) times.
The resulting integral inverse forces \(v_\pi(Q_0)=0\).
Repeating allowed products with multiplicities proves divisibility in the kernel ring, hence initial scalar \(\pm1\).
Conversely the expansion is coefficientwise localized if \(Q_0\) divides an allowed product.
This includes integer primes and the cases of trivial kernel or trivial image.

**Complete agreement at \(h_i=O(D_i)\).**
The zero quotient is localized and rank zero gives an integer by the constant term.
For positive rank the maximum \(R_i\) of absolute basis images is eventually at least one.
The complete hypothesis gives \(R_i=o(h_i)\), hence \(R_i=o(D_i)\).
A convergent subsequence of the normalized basis vectors has maximum norm one in the limit.
The kernel therefore has strictly smaller rank.
Use \(S_i=R_i\) and induct in increasing weight, beginning with the empty predecessor sum.
If \(R_i\to\infty\), take \(b_i=\lfloor\eta R_i/2\rfloor\).
Both displayed inequalities hold eventually since \(h_i/R_i\to\infty\).
The translated data satisfy the preceding bounds, \(b_i=O(D_i)\), and every fixed kernel image is \(o(b_i)\).
The lower rank assertion localizes \(D_v\), hence \(C_v\).
For bounded \(R_i\), integer kernel images tend to zero and eventual signs force \(\Lambda=0\).
Here \(d_{i,v}=vR_i+o(1)\), so \(b_i=1\) fits and the translated constant gives integrality.
One can always select one of these subsequences.
Each conclusion concerns a fixed algebraic coefficient with finitely many predecessors, so no simultaneous cutoff or uniform bound over all weights is required.

The face criterion now applies.
If full divisibility fails and the numerator starts at \(\gamma>0\), translate with zero subtraction by \(e_i=\nu_i(\gamma)=o(h_i)\).
The earlier terms vanish, the remaining horizon still dominates \(R_i\), and multiplying the numerator by \(X^{-\gamma}\) preserves reduction and the denominator.
With initial exponent zero no extra shift is required.
The stopping test gives a prohibited smaller-scale witness with the **original** shift and subtraction composed as above.
This proves localization in every rank.

**Zero face at the long horizon.**
Here \(D_i=o(h_i)\) replaces the short horizon restriction for the parent.
For \(S_i=D_i\to\infty\) use the same coefficient induction and \(b_i=\lfloor\eta D_i/2\rfloor\) at each fixed weight.
These new horizons are \(O(D_i)\), and the complete case now applies even if \(\Lambda=\Gamma\).
For bounded \(D_i\) the same one-coefficient argument applies.
Selecting a subsequence suffices since the prescribed weight map and face are fixed.
The face criterion gives exactly the desired divisibility and sign.
No conclusion of full divisibility at scale \(D_i\) has been used.

**Finite agreement.**
For length sum bounded by \(L\) and bounded horizon, division by a constant of modulus at least one bounds the sum through degree \(j\) by \((1+L)^{j+1}-1\) by coefficient recursion.
Take \(T_i=1\).
Otherwise take \(h_i\to\infty\), truncate both polynomials below \(h_i\) and treat a zero truncated numerator by \(L_i=0,T_i=1\).
The nonzero coefficient lists stabilize by integrality and bounded length.
Diagonal sign selection for countably many integer combinations of all remaining exponents **and the horizon** gives a finite rank ordered torsion-free group modulo eventual equality.
Basis representatives give actual homomorphisms, with the original finite list of identities valid eventually.
All fixed images are \(O(h_i)\).
Induct on the rank of such a representation, which cannot be zero since the horizon is positive.

At scale \(S_i=h_i\) take a subsequence on which the bounded basis ratios converge.
The horizon element \(\mu_*\) has weight one.
For each of the finitely many nonzero coefficients at \(v<1\), in increasing weight, use \(b_i=\lfloor c_v h_i\rfloor\), \(0<c_v<\min(1-v,\eta)/2\).
This fits both inequalities and gives complete agreement for the kernel problem since its fixed images are \(o(h_i)\) and \(h_i=O(D_i)\).
Subtract the localized sum \(U_i/W_i\).
The margin at one leaves nothing below the horizon if \(C_1=0\) or its shift \(d_i\ge h_i\), including equality.
Otherwise the residual horizon \(h_i-d_i>0\) is \(o(h_i)\) and represented by \(\mu_*-(\widetilde 1+\alpha_1)\) in the kernel.
Translation gives the normalized weight-one fraction to precisely this length.
For bounded residual length use the recursion.
For growing residual length truncate both kernel polynomials below it, preserving the denominator constant.
The comparisons stabilize by signs, and the subgroup generated by the surviving exponents and the residual horizon has every fixed image \(O(h_i-d_i)\).
Its rank is strictly smaller because the old weight map takes value one.
The translated bounds persist and the finite induction applies on a further subsequence.
If its answer is \(T_i^*,L_i^*\), the original answer is
\[
 T_i=W_i T_i^*,\qquad L_i=U_i T_i^*+z^{d_i}W_i L_i^* .
\]
Factor counts add and lengths are submultiplicative, giving (7) through precisely the required orders.

### Collision and first disagreement

Use the original analytic pair for normalization.
For \(b=\inf_i|B_i(0)|\) one may take \(c=b/(1+H)\).
The Poisson majorant of \(|A_i(re^{it})|\) dominates \(|A_i(rz)|\) by reproduction and positivity.
Its analytic completion with real constant is real in Taylor coefficients by symmetry.
The reciprocal of one plus this completion has norm at most one, as does its product with \(A_i(rz)\).
A compact limit for each \(i\) gives the common multiplier with value at least \(1/(1+H)\) at zero.
Since \(\|B_i\|_\infty\le1\), the two normalized entries have summed coefficient energy at most two by Parseval.

I checked the collision in C0147 v199 up to the restoration of the tails.
With threshold \(c/2\) take mesh \(q=c/8\).
For a centered independent digit sum of squared weight \(v\) the second and fourth moments are at most \(M^2v,3M^4v^2\).
The rounded index \(J\) satisfies \(J^2\le4Z^2/q^2\) and \(J^2\le16Z^4/q^4\) for digit sum \(Z\), including ties.
Entropy comparison with masses proportional to \(e^{-t j^2}\) at \(t=M^{-2}\) and \(t=\log(1+1/v)\) gives the two bounds in v199 (4), for example with \(C_q=8/q^2+\log(1+\sqrt\pi)\) and \(C_{q,M}=48M^4/q^4+2\).
The Gaussian sums are at most \(1+\sqrt\pi M\) and \(1+2v\) respectively, \(v\log(1+1/v)\le1\), and zero energy costs zero.

Choose \(M\) large and then \(\epsilon\) small for v199 (5).
Polynomial growth \((k+1)^D\) of the iterated sumsets forces some growth ratio at most \(3/2\), giving shifts \(S\) of bounded cardinality regardless of position.
The thresholds can now be chosen with \(4M N(D_j)t_{j+1}<c/4\).
Among more than \(2/\epsilon\) disjoint bands one has energy at most \(\epsilon\).
The retained lists are finite and the total output energy outside \(S+\Lambda\) in v199 notation is at most \(|S|\epsilon\).
Summing marginal entropies bounds joint entropy by
\[
 |S|\big(\tfrac32(\log M+C_q)+C_{q,M}\epsilon\big)<2|S|\log(2M+1).
\]
Distinct inputs collide, with total difference length at most \(4M|S|\), rounding cost at most \(q\) and tail cost below \(c/4\) in each coefficient.
This gives the strict \(c/2\) bound for \(Z_i=W_iA_i'-U_iB_i'\).
Removing a common monomial preserves it.
At zero the integer \(W_i(0)K_i(0)-U_i(0)\) must vanish, so both constants are nonzero.
The length sum bounds \(\|Z_i\|_{H^2}\).
No exact separation of later coefficients is imported from v199.

For fixed \(C'>0\), suppose failure occurs along a subsequence at \(1\le j_i<\lfloor C'D_i\rfloor<m_i\) eventually.
Use (7) on a further subsequence at horizon \(j_i\).
With indices suppressed, put \(Y=WK-U\), \(u=[z^j]Y\ne0\).
The product rule gives
\[
 W(1+\partial/N)K-U=(1+\partial/N)Y+(\partial U-K\partial W)/N .
\]
Since \(\partial W\) has zero constant, replacing \(TK\) by \(L\) in the error costs nothing through degree \(j\).
There is no derivative of \(T\).
The first term after multiplication by \(B'T\) starts at \(j\) with coefficient \(B'(0)(1+j/N)u\) of modulus at least \(c\).
For \(k\) factors in \(T\) the quadratic norm of the error through \(j\) is at most
\[
 \frac jN\|B'\|_{H^2}\big(2^k\ell(U)+\ell(L)\ell(W)\big)=o(1)
\]
by truncating the differentiated factors first.

The inverse of \(T_r\) has constant one and supremum at most \((1-r)^{-k}\).
Each regularized ratio has supremum at most two and differs from one in squared quadratic norm by \((1-r)/(1+r)\) for every positive exponent.
Telescoping gives \(\|1-T/T_r\|_{H^2}\le(2^k-1)\sqrt{(1-r)/(1+r)}\).
First choose \(r\) so the coefficient error against \(Z\) is at most \(c/8\) by Cauchy–Schwarz, then take \(i\) large so the divided error costs at most \(c/8\).
This forces modulus at least \(3c/4\), a contradiction.
A bound for (7) only on the extracted failure subsequence suffices.
The original pair was fixed before \(C'\), so its first disagreement capped at \(m_i\) has ratio to \(D_i\) tending to infinity.

### Top scale and limits of the result

After stabilizing the bounded lists, extract limits in \([0,\infty]\) for all exponent ratios to \(D_i\).
Discarding exponents whose ratios tend to infinity preserves both constants.
The minimum of the old horizon and the finitely many discarded orders still gives \(h_i/D_i\to\infty\).
Sign stabilization on the retained exponents gives the required group and actual additive specializations, with limits on the whole group.
The integral gcd normalized to least exponent zero cancels with nonzero constant on specialization.
Both reduced initial exponents are zero.
The long-horizon face argument applies and (5) holds with \(l_i=0,V_i=0\).

For (6) use the **original** \(A_i,B_i\).
At radius \(e^{-v/D_i}\) each Blaschke factor costs at most \(v/D_i\) in negative mean logarithm by Jensen.
Thus \(\mathbb E(1-|b_i(v)|)\le C_1v\).
With \(T_L(p,q)=\min(L,|pq|/(|q|^2+L^{-1}))\), the cleared residual \(E_i\) gives \(|b_i|T_L(p_i,q_i)\le |a_i|+L|E_i|\).
Since \(T_L\le L\), this yields
\[
 \mathbb E T_L(p_i,q_i)\le \|A_i\|_{H^1}+L\mathbb E|E_i|+LC_1v .
\]
Pass to the Haar limit for fixed \(v,L\), then to \(v\downarrow0\), then by monotone convergence to \(L\to\infty\) off the null set \(Q=0\).
This gives exactly \(H\) as an upper bound, including bounded \(D_i\).

If \(Q\) divides an allowed product and is a nonunit, it has an absolutely irreducible factor \(x-\zeta\) in a primitive monomial coordinate, with \(|\zeta|=1\).
Complex coprimality makes \(P(\zeta,\cdot)\) a nonzero Laurent polynomial.
On almost every complementary fiber continuity bounds the numerator away from zero locally and \(|Q|\) is at most a constant times \(|x-\zeta|\).
The circle integral diverges, also in rank one, contradicting (6) by Tonelli.
A unit with the stated initial data is \(\pm1\), including the rank-zero case.

For this constant denominator every coefficient of \(P\) has modulus at most \(H\).
Its \(t\) nonzero terms eventually specialize distinctly, and the circle mean of \(|P_i|\) converges to the Haar integral of \(|P|\) by character convergence.
The integer-period case of JKS24 gives
\[
 H\ge\frac1{26}\sum_{a=1}^t\frac1{a+1}
 \ge\frac1{26}\log\frac{t+2}{2},\qquad
 \ell(P_i)\le Ht\le2H(e^{26H}-1)<2(1+H)e^{26H}.
\]
Here each nonzero integral coefficient has modulus at least one.
Since \(h_i>CD_i\) eventually, even a nonintegral cutoff in (2) is covered, giving the contradiction.
Thus full divisibility fails and the stopping test gives all of part 1 at \(R_i=D_i\).

This is an existence alternative.
The proof gives no canonical least scale or uniform cutoff in \(C'\).
For \(R_i=o(D_i)\) the degree estimate alone would cost \(C_1vD_i/R_i\), and the additional clearing factors need not be inner.
I find no assertion of (6) or of a counterexample to (6) there.
The argument supplies no construction of the input witnesses for the [unrestricted Task](../../tasks/Yin_T_G0001_v1.md#contract) and no resolution of that Task.

### Source completeness and inspection depth

I found adequate identification and support for the inputs at the scopes used.
I accept the established external results at statement and applicability depth.
This is a mathematical review of the written argument, without proof-assistant verification or a new audit of the full external proofs.

* I checked [Boy81, published §3 (12), p. 457](../../literature/pdf/Boy81--published.pdf#page=5) for the upper estimate proved locally and [§5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) for Boyd's measure-one characterization, [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) for the strict product threshold and exclusions, and [JKS24, arXiv:2303.10919v2, Theorem 1.1(i), pp. 3–4](../../literature/pdf/JKS24.pdf#page=3) for the constant, index shift and period normalization.
  No finite-time inequality or house estimate enters.
* I checked [Den09 v1, §1](../../literature/pdf/Den09.pdf#page=1) for probability Haar measure, [Smy08, (1)–(5)](../../literature/pdf/Smy08.pdf#page=1) for total measure versus height, and [Hay59, Part I, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) and [Lemma 1, p. 13](../../literature/pdf/Hay59--tifr17.pdf#page=17) for the centered and root formulas including boundary zeros.
  Neither the degree omission in Den09's height sentence nor the general display defect in Hay59 affects these uses.
  I checked [Sha23, Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) and [Corollary 7.44, p. 83](../../literature/pdf/Sha23.pdf#page=83) for order counts with strict boundary domination, and [Mas12, Problem 7(a)](../../literature/pdf/Mas12.pdf#page=2) for the Newton recurrence over characteristic zero before the modular application.
* The [ABR01 disk formulas](../literature/ABR01/readme.md#selected-poisson-attribution), [mean property](../../literature/pdf/ABR01.pdf#page=13) and [continuous converse](../../literature/pdf/ABR01.pdf#page=25) apply in dimension two.
  [Keh25, Lemmas 5.26–5.27](../../literature/pdf/Keh25.pdf#page=55) apply on the closed span of the nonnegative circle modes, first on smaller circles.
  I checked [PR04b, §2, (1), p. 482](../../literature/pdf/PR04b.pdf#page=2) for the Ronkin convention, now correctly located in v37 and the [source note](../literature/PR04b/readme.md#ronkin).
  I used [R1523](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) only for the CE11 attribution of the Laplacian normalization and checked the local calculation directly.
* I used [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#hun74-u005) over the integers and [III.3.9 and III.3.11](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) over the univariate parameter field, and checked [III.6.11 and III.6.14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) for contents and factorization before Laurent localization.
  I confirmed that v38 distinguishes [C0147 v201's direct argument](../../claims/Yin_C_G0147_v201.md#poles) from [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134), which gives the classical normalization by linear representations.
  The ordered coefficient criterion is proved locally.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v59 statement](../../claims/Yin_C_G0917_v59.md#statement) | All hypotheses and conclusions (1)–(6), the subsequence of exceptional indices, either scale, fixed reduced pair, exact pole divisor, formal and analytic agreements and the extra original-scale conclusion. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0917_v59.md#translations) | Full translation and composition proof, horizons, integrality, Euler parameter, scalar, norm and pole invariance. |
| [Finding](#finding) | [Completed quotient](../../claims/Yin_C_G0917_v59.md#stop) | Entire stopping argument, positive probability, strict positive mass, upper bound and reciprocity at both scales. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0917_v59.md#descent) | Complete, zero-face and finite assertions with all modified rank and weight inductions, positive initial shift, residual horizon and (7) under the negated smaller alternative. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0917_v59.md#collision) | Normalization through agreement for every fixed multiple, one pair, order of choices, error estimates and constants. |
| [Finding](#finding) | [Original scale](../../claims/Yin_C_G0917_v59.md#top) | Whole extraction, reductions, long horizon, (5)–(6), nonintegrability, coefficient contradiction and concluding use of the stopping test. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v59.md#limits) | Exact extent of the smaller-scale conclusion and the available clearing bounds. |
| [Finding](#finding) | [C0917 v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Order, coefficients and assertion 1 only, with face divisibility supplied in the kernel. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Rational to complex coprimality and the whole-plane almost sure result for v37. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Separation, Jensen, continuity, additivity and the limit at the face. |
| [Finding](#finding) | [v36 half-plane](../../claims/Yin_C_G0917_v36.md#half-plane) | Harmonic averaging and integral factorization in the zero-free case. |
| [Finding](#finding) | [v36 reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Independent implication (3), threshold and lifting to the lattice. |
| [Finding](#finding) | [C0917 v37 statement](../../claims/Yin_C_G0917_v37.md#statement) | Parts 2 and 3 with distinct witnesses and scale requirements, including bounded scales. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Character convergence, limits of restrictions and null sets. |
| [Finding](#finding) | [v37 residual](../../claims/Yin_C_G0917_v37.md#residual) | Analytic clearing, Hardy estimate, compact suprema and Jensen loss. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#transfer) | Both weighted inequalities in (6), including cancellation and multiplicities. |
| [Finding](#finding) | [v37 means](../../claims/Yin_C_G0917_v37.md#means) | Uniform square integrability bound on logarithms, both endpoint limits and imaginary translations. |
| [Finding](#finding) | [v37 lifts](../../claims/Yin_C_G0917_v37.md#lifts) | Full periodization, radial argument, multiplicity and (7). |
| [Finding](#finding) | [v37 mass](../../claims/Yin_C_G0917_v37.md#mass) | Distributional sign, (8)–(9), weighted first moment and its strict positivity in v59. |
| [Finding](#finding) | [v37 boundary](../../claims/Yin_C_G0917_v37.md#blaschke) | Original products only, degree loss and successive limits for (3). |
| [Finding](#finding) | [C0917 v38 statement](../../claims/Yin_C_G0917_v38.md#statement) | Ordered expansion, all coefficients, (2) and initial scalar after integral reduction. |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite sums, valuation units, independent parameters and collisions. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Coprime change of rings, Bézout descent and prime multiplicities. |
| [Finding](#finding) | [C0917 v39 statement](../../claims/Yin_C_G0917_v39.md#statement) | Orders, specialization, reduction, horizon conventions and identification of the hypotheses replaced in v59. |
| [Finding](#finding) | [v39 expansion](../../claims/Yin_C_G0917_v39.md#orders) | (8)–(9), shifts and finite Taylor margin. |
| [Finding](#finding) | [v39 translation](../../claims/Yin_C_G0917_v39.md#translation) | Earlier sums, (10) and analytic estimates without the pole probability condition. |
| [Finding](#finding) | [v39 complete case](../../claims/Yin_C_G0917_v39.md#complete) | Basis scale and nested inductions through the face criterion, replacing the final pole exclusion by v59's stopping test. |
| [Finding](#finding) | [v39 zero face](../../claims/Yin_C_G0917_v39.md#zero-face) | Prescribed scale construction using the modified complete case. |
| [Finding](#finding) | [v39 finite case](../../claims/Yin_C_G0917_v39.md#finite) | Group containing the horizon, truncations, terminal coefficient, smaller subgroup and recombination at subsequence scope. |
| [Finding](#finding) | [C0917 v40 statement](../../claims/Yin_C_G0917_v40.md#statement) | Taylor and Hardy conventions and separation of additional hypotheses absent from v59. |
| [Finding](#finding) | [v40 entropy](../../claims/Yin_C_G0917_v40.md#entropy) | Normalizing multiplier, real lists, (5)–(6), common power and constants. |
| [Finding](#finding) | [v40 disagreement](../../claims/Yin_C_G0917_v40.md#error) | Differential identity (7) and coefficient (8) with the replacement finite assertion. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Uniform quadratic estimates, order of limits and contradiction. |
| [Finding](#finding) | [v40 limit](../../claims/Yin_C_G0917_v40.md#limit) | Capping, discarding exponents, signs, gcd and scale limits only, excluding the line restriction. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | After the constant-denominator reduction only, Haar limit, JKS24 and the explicit bound (9). |
| [Finding](#finding) | [C0147 v199 rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Entropy bounds and choice of parameters. |
| [Finding](#finding) | [v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bounded set of shifts, finite thresholds and intermediate band. |
| [Finding](#finding) | [v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and tail restoration only, before exact separation. |
| [Finding](#finding) | [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair) | Eventual sign selection and binomial regularization as methods only. |
| [Finding](#finding) | [C0147 v201](../../claims/Yin_C_G0147_v201.md#poles) | Direct Bézout method for comparison with the attribution in v38. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, total measure and Haar probability. |
| [Finding](#finding) | [Boy81](../../literature/pdf/Boy81--published.pdf#page=7) | Published §5, p. 459, integral measure-one factorization. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Nonreciprocal threshold with the exact exceptions. |
| [Finding](#finding) | [Blaschke convention](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Unit boundary modulus, interior factors and empty product. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with nonzero center and circle zeros. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons counting orders. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) of v2 with the integer-period equality and denominator starting at two. |
