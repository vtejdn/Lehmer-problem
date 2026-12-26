---
author: Yin
---

# Independent review of simultaneous integral interpolation on the divisible group of conjugates

## Finding

At 2026-12-26T21:25 UTC I completed an independent review for Sheng Yin of the entire [working C904 v297](../../claims/Yin_C_G0904_v297.md#statement), including (1)–(14), both converses and the final scope discussion.
The SHA-256 of the full 31,867-byte file as inspected was `B7A85DD912012C3AB64643D32F2F8D6187EE71BA1DE6E0D80819BF86F62CFC9C`.
I found **no unresolved mathematical gap** in the theorem under its stated hypotheses.
For interpolated values in the stated divisible group, (2) suffices for (3)–(5).
Any one of the additional conditions in part 2 gives a common exponent, and part 4 requires that agreement and at most eight sets.

I was the Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, the requested checks, the original objective and the main agent's startup facts.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs, with assessment histories cut off, before checking the selected input decisions, review evidence and source inspection limits.
In this later check a lookup of the reviews cited in C933 v35 also displayed headings and relationship labels of four reviews outside the records passage.
I used no arguments or conclusions from those four reviews.
I used no development dialogue, defense, draft or strategy text.
The Task and S28 links in the introduction give context only.

### Records, powers and supported permutations

The strict minimum is over integer polynomials of degree at most \(d\), including competitors of degree \(d\).
The coefficient bounds at multiplicative measure at most two give finiteness in bounded degree, so \(d\to\infty\).
A zero root could be deleted, a proper factorization would give a lower-degree positive competitor, and positive measure below \(\log 2\) forces unit extreme coefficients.
Eventually \(e^\mu<\theta_0\), where \(\theta_0>1\) satisfies \(\theta_0^3-\theta_0-1=0\).
Smyth's theorem then gives reciprocity and \(P(0)=1\).
All roots are nontorsion units of absolute logarithmic height \(\mu/d\).

For \(J=\mathbb Q(a^n)\subseteq K=\mathbb Q(a)\), \(n>0\), the extensions of any given embedding of \(J\) give the same modulus on \(a\).
Taking \(\log^+\) of the modulus of their product therefore sums the individual \(\log^+\) terms.
Thus \(\gamma=N_{K/J}a\) satisfies \([J:\mathbb Q(\gamma)]m(\gamma)=\mu\).
If \(J\) is proper, the lower degree of \(\gamma\) contradicts strict decrease even at equality of measures.
A torsion quotient of distinct roots would identify two embeddings on such a power.
Applying this to an inverse also identifies the multiplicative labels as exactly the inverse pairs.

The compression in C345 v966 is consequently trivial.
Its range includes \(\mu\le1\) eventually because its loss in the exponent is \(o(\log d)\).
Its first block bound gives \(u\ll(\log(3d))^{36}\), so all fixed lower bounds on \(b=d/(2u)\) used here hold on a tail.
The unique minimal partition gives the blocks for C345 v274.
In the oriented case each half product has degree at most \(2u<d\) and height at most \(b\mu/d\).
Its total measure is at most \(\mu\), so strict decrease forces torsion.
The rank assertion gives exactly the block constant relations, one per block.
In the inversion case there are no relations between the chosen representatives.

Every element of \(\mathcal D\) and its inverse are integral by taking roots of units.
The quotient by all torsion is torsion free and divisible, and clearing powers identifies it with the rational span of the root classes.
The action on that span factors through the action on the actual roots, even for lifts with different radical phases.
In the oriented quotient the representative with coordinate sum zero is unique.
In particular, a relation supported on labels missing at least one position in every block vanishes coordinate by coordinate.

For a supported label three-cycle the cube of a lift on roots lies in the sign kernel of exponent at most two.
The fourth power thus induces the same cycle, has order three and fixes both roots over each fixed label.
In the inversion case the three transport signs have product one, so flipping the two negative targets when necessary gives the pure action for any choices of representatives.
In the oriented case the order-three permutation preserves both halves and is pure there.
Changing just one representative at \(i\) in the first case conjugates the cycle \(s\) by the formal flip at \(i\).
Composing this new cycle with \(s^{-1}\) flips exactly \(i,s(i)\).
These constructions still act transitively on the surviving part of each \(C\) after deleting three labels, since \(b-3\ge8\).
For a vector fixed by the stabilizer of a root, flips in pairs force every other coordinate to vanish in the inversion case.
In the zero-sum model the alternating actions force equality within each block away from the distinguished label.
This gives the stabilizer line \(\operatorname{span}_{\mathbb Q}\{[a]\}\), and with no distinguished position the invariant space is zero.

### Small norm estimates and the comparison of colors

For \(z\in\mathcal D\) the orbit of \([z]\) has size at most \(\deg z\).
In a nonconstant block a level set of multiplicity \(j\) gives at least \(\binom bj\ge b\) images, since the parity correction can be made inside the target set or its complement.
In the zero-sum model this counts actual distinct classes.
A constant nonzero block in the inversion case gives at least \(\binom b2\) images by double flips.
This proves the degree bound for all nontorsion \(z\), independently of the radical representation.

For nontorsion \(z\) with \(D=\deg z\) and \(A_i=\max(1,|z_i|)\), the discriminant of the monic minimal polynomial gives
\[
  \sum_{i\ne j}\log\frac{|z_i-z_j|}{A_i A_j}
                 \ge -2D(D-1)h(z).
\]
For \(w_i=z_i/A_i^2\) the reflected separation is an equality across the unit circle.
On the same side it follows from the disk identity in C904 v271.
The inequality \(|1-tw|^2\ge t|1-w|^2\) applies to both \(w_i\overline{w_j}\) and \(w_j\).
The absolutely convergent logarithm series for \(0<t<1\) gives a diagonal cost \(L_t/D\) and off-diagonal cost at most \(-(D-1)\log t/(2D)+2h(z)\) for the weighted square sum.
Here \(L_t=-\log(1-t)\).
Using \(|1-z_j|=A_j|1-w_j|\) and applying Cauchy–Schwarz to the logarithm series for \(1-tw_j\) gives
\[
  \lambda(1-z)\le h(z)-\tfrac12\log t
          +\sqrt{L_t\left(L_t/b-\tfrac12\log t+2h(z)\right)} .
\]
Integrality gives the lower bound zero for \(\lambda(1-z)\).

Set \(\tau=c_0/(u^2\log(2u))\) and \(t=1-\tau\).
For \(h(z)\le10\tau\) this gives
\[
 u\lambda(1-z)\le \frac{uL_t}{\sqrt b}
     +\frac{11c_0}{\log 2}
     +\sqrt{21c_0\left(3+\frac{\log(1/c_0)}{\log 2}\right)} .
\]
Here \(L_t=\log(1/\tau)\le\log(1/c_0)+3\log(2u)\) and \(-\log t\le2\tau\).
One can first make the last two terms smaller than \(1/2000\) and require \(10\tau\le1\).
For that fixed absolute choice the first term tends uniformly to zero by the block estimate.
This proves (9) and includes \(a/c\) for distinct roots, since \(2\mu/d=o(\tau)\).
For the stronger uniform \(w(a,c)=o(1)\) used for bounded \(u\), the same general inequality with \(t=1-1/b\) and \(h(a/c)\le2/d\) gives \(O(\log b/\sqrt b)\).

Equality of colors under every translate is invariant and each class is a union of whole sets in \(\mathcal C\).
For each outside set \(D\) one may use a different translate separating it from the set of \(a\).
The sum over the translated full \(D\) equals the original sum by simultaneous invariance of \(w\).
Thus (10) gives an upper bound of \(2u\cdot7/(1000u)=14/1000\) in the whole outside row.
For \(l\) new blocks the point stabilizer lies in the block stabilizer, whose orbit is the block itself.
The corresponding field \(J\subseteq\mathbb Q(a)\) has degree \(l\), with no normality requirement.
In C904 v296 (4) the product over ordered pairs in different blocks counts \(d\) rows and the product basis of \(\mathcal O_J[a]\) contributes the field discriminant to the power \(d/l\).
Passage to the power basis multiplies the squared determinant by \([\mathcal O_J[a]:\mathbb Z[a]]^2\).
Consequently the outside row is at least \(\log|\operatorname{disc}J|/l\).
For signature \((r_1,r_2)\), the body \(\sum |x_i|+2\sum |z_j|\le t\) has volume \(2^{r_1}(\pi/2)^{r_2}t^l/l!\).
For \(0<t<l\) its half dilation injects modulo the integer lattice because a nonzero lattice difference would have absolute norm at most \((t/l)^l<1\).
Comparison with covolume \(2^{-r_2}\sqrt{|\operatorname{disc}J|}\) and passage to \(t=l\) give the factor \((\pi/4)^{r_2}\) in v296 (6).
For \(l\ge2\), using \(l^l/l!\ge2^{\lfloor l/2\rfloor}\) and counting each complex place twice gives the lower bound \((2/3)\log 2+\log(\pi/4)>14/1000\).
This use of the identity needs no sign assignment and no transitivity on pairs of sets.

### Integral operations and the phases of the lifts

There are finitely many coefficients and values for each input.
Take a common multiple \(N\) of the powers placing the normalized values in \(\mathcal M\).
After choosing \(X_i^N=x_i\), the quotient of each value by its prescribed monomial in the \(X_i\) has torsion \(N\)-th power and hence is torsion.
One finite normal extension \(E/\mathbb Q\) contains all these data, the roots and \(\mu_N\).
For data in \(\mathcal M\) we may use \(N=1\), retaining signs for signed products.
Dividing by one value preserves integrality in both directions and bounds each height by \(H\).
An additional common unit outside \(\mathcal D\) is removed before taking classes and restored only in the common scalar.

The Lagrange remainder \(F_0\) has
\[
  \frac{F_0(X)}{P(X)}
    =\sum_{j\ge0}\left(\sum_{a\in R}\frac{a^j y_a}{P'(a)}\right)X^{-j-1}.
\]
Monic reduction makes \(F_0\) integral whenever any integral interpolant exists.
The series of \(1/P\) then gives integral moments, and conversely the polynomial part after multiplication by \(P\) uses only \(0\le j<d\).
This works in a field containing the roots and values even if the original coefficients lie elsewhere.
In \(\mathcal O_E[X]/(P)\) the multiplication determinant becomes the product of the values after scalar extension and evaluation.
It is a unit for a tuple of units, so applying the adjugate inverse to the constant one gives the integral inverse tuple.
Coefficient conjugation acts by \((g y)_a=g(y_{g^{-1}a})\).
All products, quotients and negative powers used below are therefore legitimate.

For an interpolated tuple \(v\) equal to one away from \(s\le12\) roots, subtract one from its interpolant and divide by the monic product over all roots with \(v_c=1\).
At an exceptional \(a\), this gives \(\prod_{v_c=1}(a-c)\mid v_a-1\ne0\) in \(\mathcal O_E\).
No coprimality of difference ideals is needed.
The normalized log norm is unchanged by extension, and the complete row is \(\lambda(P'(a))=d^{-1}\log|\operatorname{disc}P|\) by transitivity.
Deleting at most eleven summands loses \(o(1)\).
The field discriminant bound and \(\log(d!)=d\log d-d+O(\log d)\) therefore give \(\lambda(v_a-1)\ge 2+\log(\pi/4)-o(1)>1+\log 2\).
This contradicts \(\lambda(v_a-1)\le\log 2+h(v_a)\) for an entry of height at most one.
This comparison is uniform in \(E,N\) and in the exceptional set.

For each choice of a triple and its allowed representatives, extend the choices to four spare labels in the block.
The pure cycles on any five of those seven give a supported \(A_5\) in the root action.
Restriction to the splitting field is onto.
For the inverse image \(B\) of this \(A_5\), both \(B'\) and \(B''\) still map onto \(A_5\), since a commutator of the two indicated double transpositions with a common transposition gives a three-cycle and its conjugates generate \(A_5\).
The action on \(\boldsymbol\mu(E)\) is abelian, so \(B'\) fixes it pointwise.
For any outside label \(i\), \(h\mapsto h(X_i)/X_i\) is consequently a homomorphism on \(B'\) to \(\mu_N\).
Thus \(B''\) fixes all those radicals simultaneously.

Write \(Y_i\) for the chosen \(X_i\) or its inverse.
Use the two second derived subgroups for \(\{1,2,3,4,5\}\) and \(\{1,2,3,6,7\}\) to lift \((12)(45)\) and \((23)(67)\).
On either auxiliary pair one lift fixes the radicals and all phases introduced by the other, so their restrictions commute there.
On \(Y_1Y_2Y_3\) both act by multiplication by elements of \(\mu_N\) which both fix.
The commutator fixes that product exactly, fixes all outside radicals and induces a three-cycle, reversible by inversion.
This choice works separately for every prescribed cycle, without a section of the restriction map or independence of radical fields.

For a monomial times torsion, the class of its quotient by its image records the cyclic differences of its three signed exponents divided by \(N\).
Independence on the triple forces those differences to vanish if the quotient is torsion.
The triple contributes a power of the fixed product and all other factors are fixed, proving the exact equality in (11).
The qualification on the lift matters.
After adjoining a root of unity outside the splitting field, a lift can be chosen to move it, by composing with an automorphism over the splitting field if necessary.
That root of unity itself then has a nontrivial torsion quotient.

### Two differences and the common scalar

For fixed \(g\), put \(z=y/(g y)\).
At every input fixed by \(g\), \(z_a=y_a/g(y_a)\) uses only the three radicals on the support of \(g\) and torsion.
Every chosen lift \(h_1\) on a disjoint triple fixes that value, even if it moves the input.
Hence \(z/(h_1 z)\) differs from one at most on the union of the two sets of six roots.
Its heights are at most \(4H\le1\), so the integral comparison makes it identically one.
It follows that \(z_{h_1a}=h_1(z_a)=z_a\) off the support of \(g\).
The surviving transitivity gives \(z_C\) for each set, without requiring the lifts to commute on \(E\).

For unmoved \(a\in C,c\in D\), the ratio \(z_C/z_D\) equals \((y_a/y_c)/g(y_a/y_c)\).
Thus distinct colors give a nontorsion ratio by (11), of height at most \(4H\).
Subtracting the unit \(z_D\) from the interpolant of \(z\) and dividing by the linear factors at the unmoved roots of \(D\) bounds their weight at \(a\) by \(\lambda(1-z_C/z_D)\).
Equation (9) bounds the sum for these roots by \(1/(1000u)\) and the remaining sum by \(6/(1000u)\).
The full row sum over \(D\) is constant on \(C\) because \(G_0\) preserves \(D\) and is transitive on \(C\).
This handles moved \(a\) as well, including two halves of one block.
The color comparison gives one \(z_*\).
Dividing \(z\) by \(z_*\) leaves at most six exceptions of height at most \(4H\), proving (12) everywhere.

For each generator (12) gives \(v_C=g v_C+[z_*]\) with the same translation for every orbit average.
The differences \(v_C-v_D\) are therefore invariant and zero.
Subtracting the common average \(v_0\) gives genuine equivariance on classes for all of \(G_0\).
The stabilizer line and transitivity give one rational \(r_C\) per set.
For two roots in \(C\) on different labels with the same sign relative to the chosen representatives, the difference of their value classes multiplied by \(N\) has integral coordinates modulo the allowed relations.
Subtracting the coordinate at a third label from the first gives \(\pm Nr_C\), hence \(q_C\mid N\).

Choosing \(\Gamma=y_a X(a)^{-Nr_C}\) at one root represents \(v_0\) in \(E\).
Every \(t_c=y_c/\Gamma\) is now the indicated integral power of its own radical times torsion.
Each lift fixes \(t_c\) at any one of its unmoved inputs, which determines \(z_*=\Gamma/g(\Gamma)\).
This proves (13) on all inputs and makes \(t_a^{q_C}a^{-p_C}\) constant on \(C\), since the lifts fix torsion.
For every embedding, the log moduli on \(C\) sum to zero by pairing or the torsion product.
Convexity of the positive part gives \(|C|^{-1}\sum_{c\in C}h(a/c)\ge\mu/d\).
Heights scale by \(|r_C|\) after raising the ratios to \(q_C\) and ignoring torsion.
It follows that \(h(t_a)=|r_C|\mu/d\le H\), including zero and negative exponents.
Restoring the original normalizing value multiplies the common factor by that unit and leaves \(t\) unchanged.

### Descent, denominators and comparison across sets

For arbitrary \(\sigma\in\operatorname{Gal}(E/\mathbb Q)\), the entry of \(l=(\sigma t)/t\) at \(a\in C\) uses only \(X(a)\) and torsion, since \(\sigma X(\sigma^{-1}a)/X(a)\in\mu_N\).
Its class is \((r_{\sigma^{-1}C}-r_C)[a]\).
Thus \(l/(g l)\) is one off the six moved roots, with heights at most \(4H\).
The integral comparison gives \(l_{ga}=g(l_a)\).
If \(\sigma C=C\), the entries in \(C\) are torsion and hence constant by the chosen lifts.
Comparing these entries at \(\sigma a,\sigma c\) gives \(\sigma(t_a/t_c)=t_{\sigma a}/t_{\sigma c}\) as in (14).

Fixing the ordered pair \(a,c\in C\) stabilizes \(C\), so the ratio lies in the fixed field \(\mathbb Q(a,c)\).
Fixing \(a\) permutes \(C\) and thus fixes \(\prod_{c\in C}(t_a/t_c)\).
This product belongs to \(\mathbb Q(a)\) and has class \(|C|r_C[a]\), since \(\sum_{c\in C}[c]=0\).
If \(a^{-1}\in C\), the ratio for this pair lies in the same field \(\mathbb Q(a)\) with class \(2r_C[a]\).
For a class \(s[a]\) represented in \(\mathbb Q(a)\), dividing the representative by \(a^{\lfloor s\rfloor}\) would give positive height strictly below \(\mu/d\) for any nonintegral \(s\), also for \(s<0\).
Its degree is at most \(d\), so even equal degree contradicts the minimum.
Applying this to the two classes gives \(q_C\mid |C|\) and, when inverse partners lie in the same set, \(q_C\mid2\).
Only the elementary saturation argument of C345 v979 is used.

For fixed \(k\ge2\), eventually \(k+1<b\) simultaneously for every set.
Bézout's identity gives the \(s_j\) in the joint field with classes \(([a_j]-[a_0])/q_C\).
A dependence forces each coefficient at \(a_j\) to vanish because the \(k+1\) chosen labels omit a position.
Thus the numbers are multiplicatively independent, each of height \(h(a_j/a_0)/q_C\le2\mu/(dq_C)\), including when \(p_C=0,q_C=1\).
The field degree used in AV12 is at most \(d^{k+1}\) by successive adjunction of the original roots.
The lower bound decreases with that degree.
Taking the \(k\)-th root of the product estimate gives
\[
 q_C\le 2\mu\,d^{1/k}
       \big(1050 k^5\log(3d^{k+1})\big)^{k(k+1)^2}.
\]
The right side is independent of \(C,E,N\).
Since \(\mu\le1\) eventually, the upper limit of \(\log\max_C q_C/\log d\) is at most \(1/k\) for every fixed \(k\), and the ratio is nonnegative.
This proves (5) without a growing-rank limit in AV12.

For any ordered pair of sets with different exponents, the unit tuple \(t_x^{q_D}x^{-p_D}/\eta_D\) equals one throughout \(D\).
At \(a\in C\) its nonzero class is \(q_D(r_C-r_D)[a]\), so its height is \(q_D|r_C-r_D|\mu/d\le2q_DH\le4\tau\) under the comparison hypothesis.
By monic division the product \(\prod_{c\in D}(a-c)\) divides the entry minus one, so (9) bounds the full weight by \(1/(1000u)\).
This works with one denominator, even when the sets lie over unrelated blocks.
The color argument forces a common exponent and integral operations give (6).
Under (2) the needed \(H\max_C q_C\le2\tau\) follows from \(q_C=1\) for \(\mathcal M\) or \(q_C\mid2\) in the inversion case.
For fixed \(\delta>0\), \(H\le d^{-\delta}\) implies both bounds eventually by (5) and the polylogarithmic bound for \(u\).
The estimates are uniform over the allowed data on each such tail.

### A real conjugate and the tensor of rank at most eight

For signed integer products \(N=1\), and the normalized and restored scalars are signed products.
The residual torsion can only be a sign in the independent case.
In the oriented case an integral vector in the relation space is constant with an integer value on each block.
This adds only integer powers of the half products.
Complex conjugation fixes the half containing a real root setwise, making its torsion product real, hence a sign.
Transitivity on halves gives signs everywhere.
The residual sign vector is integrally interpolated by (6).
At a real root the order lies in \(\mathbb R\), so the nonconstant alternative in C904 v296 is excluded for every coefficient extension.
Absorbing the constant sign gives (7), in particular for Salem records, without a bound on the number of sets.

For common \(p/q\), \(ep+fq=1\) gives the interpolated unit \(W_a=t_a^e a^f\) with \(W_a^q/a\) torsion.
Now the entries of \(l\) are torsion for every \(\sigma\), even one moving \(C\).
The preceding equivariance makes \(l\) constant on each set.
The tuple of the roots is unchanged by the coefficient action, so \((\sigma W)/W=l^e\).

Take \(K=\mathbb Q(a_0)\), and let \(M\) be the integral coefficient matrix of the tensor in the power basis of \(\mathbb Z[a_0]\) and an integral basis of \(\mathcal O_E\).
With the embedding matrices \(U_K,U_E\) the evaluation table is
\[
 T_{a,\sigma}=(\sigma W)_a=\sigma(W_{\sigma^{-1}a}),
 \qquad T=U_K M U_E^{\mathsf T}.
\]
The two embeddings are independent choices on the factors of the tensor over the base, even though \(K\subseteq E\).
Both matrices are invertible by the trace pairing.
Division of each row by the nonzero \(W_a\) gives identical rows on each \(C\), hence \(\operatorname{rank}_{\mathbb Q}M=\operatorname{rank}_{\mathbb C}T\le8\) by minors.
Using the original table for the length, each entry in row \(a\) has modulus \(|a|^{1/q}\).
Expansion of the product inner product thus gives
\[
 \|W\|^2=\frac{1}{d[E:\mathbb Q]}\sum_{a,\sigma}|T_{a,\sigma}|^2
       =\frac1d\sum_a |a|^{2/q}\le e^{2\mu}.
\]

The norm of a nonzero algebraic integer bounds each lattice minimum below by one through the arithmetic-geometric mean inequality.
In the lattice lemma of v296 a basis of the integral column subgroup gives an integral decomposition of length equal to the rational rank \(r\).
Rounding along a shortest vector of length \(\lambda\) leaves projected minimum at least \(\sqrt3\,\lambda/2\).
The two rank-\(r\) Gram determinants are therefore each at least \((3/4)^{r(r-1)/2}\).
Applying the arithmetic-geometric mean inequality to the eigenvalues of the Gram product gives the squared-norm bound \(r(3/4)^{r-1}\).
Its minimum for \(2\le r\le8\) is \(2187/2048>1\), eventually greater than \(e^{2\mu}\) independently of both fields and \(q\).
Thus the nonzero tensor has rank one with integral factors.
The same numerical estimate at nine is only \(59049/65536\).

For \(W=\rho\otimes v\), the identity entry \(\rho v\) is a unit, so both integral factors are units.
The entire \(a_0\) row has constant modulus, hence all conjugates of \(v\) have a common modulus, equal to one by its norm.
The positive powers of \(v\) have bounded degree and bounded integral minimal polynomial coefficients, proving torsion.
Now \(\rho\in K\) with \([\rho]=[a_0]/q\) forces \(q=1\) by the same strict minimum argument.
Applying the calculation to \(t_a a^{-p}\) gives rank one with squared norm one and constant moduli in both directions.
Both integral factors are torsion, the first lying in the order \(\mathbb Z[a_0]\).
The identity column gives (8) after absorbing the second factor into \(\Gamma\).
Any real embedding of \(K\) sends the first factor to a sign and is injective, so that sign too may be absorbed.
For the converses, \(-(P(X)-1)/X\) represents \(X^{-1}\) modulo \(P\), and an integer polynomial representing \(\xi\) in the order evaluates to \(\sigma(\xi)\) at each \(\sigma a_0\).
Multiplication by the allowed common unit completes either interpolation, independently of any height restriction.

### Input evidence and limits

I checked the selected decisions and the relevant portions of the fixed findings below after the initial review.
The pre-assessment text of C904 v296, with one final newline, differs in digest from the working file reviewed in R2236 and R2237.
I checked the present arguments for the invariant partition, the discriminant estimate, sign classification and tensor calculation by mathematical content.
The table bound in that classification concerns realizable signs.
For two roots separated by a translated sign assignment, their difference divides two.
Each pair in distinct blocks is separated by half the elements of the group generated by the translates.
The identity contributes zero to the average of the separated weights, making the outside row strictly less than \(2\log 2\).
Thus (4) of v296 gives \(|\operatorname{disc}J|=2^e\) with \(e\le2l-1\).
The integer parts of \((157/200)^{\lfloor l/2\rfloor}l^l/l!\) in degrees nine through twelve are \(405,821,2130,4355\).
Their squares exceed \(2^{2l-1}\).
From degree twelve the weaker bound \((157/200)^l(l^l/l!)^2/4^l\) starts above one and increases by a factor at least \((157/800)(12/5)^2>1\).
For the resulting rank bound of eight, the squared norm one forces an integral factorization \(u\otimes v\).
Taking normalized traces in \(u^2\otimes v^2=1\otimes1\) shows that the factors square to reciprocal rational integers.
Thus the nonconstant case requires \(u^2=-1\) in the order.
The arbitrary radical case of v297 uses its own row count and does not infer a dyadic discriminant.

The current C345 v966 likewise differs in digest from the input to R2187 and R2188.
The passage before (7) now fixes \(C_2\) first, then \(C_1=C_2\) and \(C_0\ge2C_2+1\).
For \(\mu<1\) its loss \(C_2\log(2\log(3d))\) is already \(o(\log d)\).
The earlier concern about those constants does not affect the action or block bound used here.

**Source scope.**
I found the recorded evidence sufficient for the cited uses.
I used Smy08, arXiv:math/0701397v2, pp. 322–327, for the normalization and the recorded Smy71 inspection of the strict theorem on published p. 169 for the records input.
The Bil97 Theorem 1.1 argument in the earlier norm estimate uses bounded continuous truncations in dimension one.
The reflected estimate above independently checks the required uniform limit.
I accept AV12, published Corollary 1.6, p. 359, for individual absolute logarithmic heights of multiplicatively independent numbers in a containing field.
The current v296 citation to Sutherland's 2018 Lecture 14, Corollary 14.20, p. 8, supplies the attribution sought in R2236 and R2237, with exponent \(2r_2\) on \(\pi/4\) for the absolute discriminant.
I used the local source inspections and checked the applications here.
I did not reopen the original editions, audit their full proofs, repeat the full earlier structure theorems or perform formal verification.

This review concerns an intermediate implication.
The identity assignment has \(H\le2\mu/d\) and already satisfies the hypotheses on any shrinking sequence.
The argument leaves equality of exponents under (2) alone in the general oriented radical case and separation of arbitrary torsion for more than eight sets unresolved.
It gives no nonzero periodic return of small energy and no Task verdict on either alternative for total natural logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and origin](../../claims/Yin_C_G0904_v297.md#origin) | Comparison with the earlier restriction on label occurrences. The Task and strategy links supply no premise. |
| [Finding](#finding) | [C904 v297 statement](../../claims/Yin_C_G0904_v297.md#statement) | All hypotheses, normalization and quantifiers of (1)–(8), four conclusions, converses and uniformity. |
| [Finding](#finding) | [Blocks and exponents](../../claims/Yin_C_G0904_v297.md#inputs) | Both sign actions, rational classes, deletion of three labels, stabilizers and invariants. |
| [Finding](#finding) | [Norms of small differences](../../claims/Yin_C_G0904_v297.md#small) | Orbit degree, reflected logarithm, absolute choice of the constant and (9) including inverse partners. |
| [Finding](#finding) | [Invariant partition](../../claims/Yin_C_G0904_v297.md#partition) | All translates of a coloring, separately chosen separating translates, (10) and the field discriminant. |
| [Finding](#finding) | [Integral operations](../../claims/Yin_C_G0904_v297.md#integral) | Coefficient extensions, inverse tuple, coefficient action, monic divisibility and the twelve exceptions. |
| [Finding](#finding) | [Three-cycles on radicals](../../claims/Yin_C_G0904_v297.md#lifts) | Every allowed orientation, two derived subgroups, auxiliary pairs, exact product phase and (11). |
| [Finding](#finding) | [Two multiplicative differences](../../claims/Yin_C_G0904_v297.md#double) | Disjoint supports, constant values away from a triple, comparisons for all pairs of sets and (12). |
| [Finding](#finding) | [Scalar and exponents](../../claims/Yin_C_G0904_v297.md#linear) | Averages, equivariance, third-coordinate difference, one scalar, (13), exact torsion and the height bound. |
| [Finding](#finding) | [Fields of the ratios](../../claims/Yin_C_G0904_v297.md#ratios) | Arbitrary coefficient translates, stabilizers, (14), product descent and integral exponents in the root field. |
| [Finding](#finding) | [All denominators](../../claims/Yin_C_G0904_v297.md#denominators) | Independent ratios in the joint field, height product, constants, maximum over sets and fixed-rank limits. |
| [Finding](#finding) | [Comparison across sets](../../claims/Yin_C_G0904_v297.md#common) | One denominator per comparison, all four sufficient hypotheses and integral interpolation of (6). |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0904_v297.md#real) | Whole-block exponents, reality and transport of signs, classification, Salem case and converse to (7). |
| [Finding](#finding) | [At most eight sets](../../claims/Yin_C_G0904_v297.md#eight) | Bézout identity for W, independent embeddings, rational rank, uniform norm margin, integral rank-one factors, order, (8) and converse. |
| [Finding](#finding) | [Scope of the conclusion](../../claims/Yin_C_G0904_v297.md#scope) | Identity assignment, remaining radical and torsion questions, and limits before periodic descent. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum (9), unit and reciprocal reduction, degree growth and all positive powers. |
| [Finding](#finding) | [C345 v966 blocks](../../claims/Yin_C_G0345_v966.md#statement) | Unchanged compression, two roots per label, range (1), alternating actions and estimate (3). |
| [Finding](#finding) | [C345 v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Block bound and present choice of constants immediately before (7) for bounded measure. |
| [Finding](#finding) | [C345 v966 action](../../claims/Yin_C_G0345_v966.md#product) | Unique minimal partition and separate alternating factors in the label image. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Sign kernel dichotomy, transitive halves and ranks at strict minima. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Supported lifts on actual roots, double flips and preservation of the intrinsic orientations. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | Degree and height of a half product, transitivity and disjoint relations. |
| [Finding](#finding) | [C904 v295 conventions](../../claims/Yin_C_G0904_v295.md#statement) | Definition of the sets and first moments for comparison with the enlarged field of values. |
| [Finding](#finding) | [C904 v295 moments](../../claims/Yin_C_G0904_v295.md#moments) | Formal expansion (5) and monic reduction over a field containing the data. |
| [Finding](#finding) | [C904 v295 permutations](../../claims/Yin_C_G0904_v295.md#actions) | Pure cycles for the selected representatives, flips and orbits in the two cases. |
| [Finding](#finding) | [C904 v295 row](../../claims/Yin_C_G0904_v295.md#norm) | Uniform difference bound, full row, Minkowski constant and divisibility in (6) and (8)–(10). |
| [Finding](#finding) | [C904 v295 products](../../claims/Yin_C_G0904_v295.md#products) | Comparison only with the earlier sparse presentation and its remaining orbitwise choices. |
| [Finding](#finding) | [C904 v295 periodic scope](../../claims/Yin_C_G0904_v295.md#periodic) | Nonvanishing and small energy remain separate requirements. |
| [Finding](#finding) | [C904 v271 reflection](../../claims/Yin_C_G0904_v271.md#phases) | Ordered-pair estimate (4), disk reflection and weighted square sum before specializing the radius. |
| [Finding](#finding) | [C904 v296 signs](../../claims/Yin_C_G0904_v296.md#statement) | Classification for monic irreducible input with arbitrary coefficient extension. |
| [Finding](#finding) | [C904 v296 sign translates](../../claims/Yin_C_G0904_v296.md#products) | Sign divisibility and strict averaging for the sign classification alone. |
| [Finding](#finding) | [C904 v296 invariant blocks](../../claims/Yin_C_G0904_v296.md#cross) | Equation (4) for arbitrary invariant partitions, relative field, ordered product and index. |
| [Finding](#finding) | [C904 v296 discriminant](../../claims/Yin_C_G0904_v296.md#degree) | General Minkowski estimate (6) and the separate degree cutoff for signs. |
| [Finding](#finding) | [C904 v296 evaluation table](../../claims/Yin_C_G0904_v296.md#tensor) | Product norm and rank identities (7)–(8) with the second factor enlarged to the normal coefficient field. |
| [Finding](#finding) | [C904 v296 lattice bound](../../claims/Yin_C_G0904_v296.md#lattice) | Integral column decomposition, projected minimum and (9)–(10) including the strict rank-eight margin. |
| [Finding](#finding) | [C904 v296 order condition](../../claims/Yin_C_G0904_v296.md#rank-one) | Rational squares and the necessity of a square root of minus one in the order for nonconstant signs. |
| [Finding](#finding) | [C345 v979 exponents](../../claims/Yin_C_G0345_v979.md#spectrum) | Rational powers modulo torsion in a single root field and height scaling, specialized directly by strict minimality. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition arXiv:math/0701397v2 and inspection of the normalization on pp. 322–327. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, total measure versus absolute height, field independence and coefficient finiteness. |
| [Finding](#finding) | [AV12 product of heights](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, number of independent entries, field degree and exact logarithmic power. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Recorded convention and statement checks and limits on source-proof inspection. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, pp. 169–175, proof inspection and qualification on the coefficient lemma. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for reciprocity of the monic irreducible minimum on p. 169 through C933 v35. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant coefficient and irrelevance of the endpoint qualification. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | Published pp. 465–467 and scope of the earlier theorem check. |
| [Finding](#finding) | [Bil97 Theorem 1.1](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Dimension-one strictness and bounded continuous tests in the earlier uniform row argument. |
| [Finding](#finding) | [Sut18 discriminant](../literature/Sut18/readme.md#discriminant) | Lecture 14, Corollary 14.20, p. 8, attribution and signature normalization in the current C904 v296. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Strict records in C933 v35, reciprocal threshold and possible degree drop of a power. |
| [Finding](#finding) | [R2187 v1](Yin_R_G2187_v1.md#finding) | C345 v966 block size, action on labels and the original qualification on constants. |
| [Finding](#finding) | [R2188 v1](Yin_R_G2188_v1.md#finding) | Separate check of C345 v966 uniform constants and the alternating product on the actual labels. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | C345 v274 supported actions, oriented selections, product descent and rank. |
| [Finding](#finding) | [R2235 v1](Yin_R_G2235_v1.md#finding) | C904 v295 records, moments, signed permutations, uniform row estimate, products and limits of the periodic use. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | C904 v271 ordered pairs, reflection, convergence and diagonal cost before the final choice of radius. |
| [Finding](#finding) | [R2204 v1](Yin_R_G2204_v1.md#finding) | C345 v979 rational exponent and height calculation inside the root field. |
| [Finding](#finding) | [R2205 v1](Yin_R_G2205_v1.md#finding) | C345 v979 saturation and the role of the degree in passing to total measure. |
| [Finding](#finding) | [R2236 v1](Yin_R_G2236_v1.md#finding) | C904 v296 invariant partition, signs, discriminant, lattice estimate and earlier attribution limitation. |
| [Finding](#finding) | [R2237 v1](Yin_R_G2237_v1.md#finding) | C904 v296 second check of the index, signature bound, independent embeddings, rank cutoff and order condition. |
