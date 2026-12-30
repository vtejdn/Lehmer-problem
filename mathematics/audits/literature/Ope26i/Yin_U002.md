---
author: Yin
---

# From a maximal spectral line to approximate tagged permutations

<a id="ope26i-u002"></a>
## Scope and conclusion

For Yin, I checked the natural-language argument in the [24 November 2026 preprint](readme.md), [Sections 7–10, printed and PDF pp. 29–54](../../../literature/pdf/Ope26i.pdf#page=29), from field transfer through Theorem 10.1.
This was a coordinated source inspection.
On 30 December 2026 UTC I compared the extracted text with rendered formulas and Figure 4 and recomputed the costs and error estimates below.
I checked the interfaces to Sections 2–4 below, taking their results as inputs.
Their proofs, the later contradiction and any formalization are outside this inspection.

Let \(F\) be a finite field and assume there is a largest dimension \(k\ge1\) of a spectral Euclidean flat over \(F\).
I checked the routing argument in the case needed for a plane, where one supposes that there is no spectral plane and hence \(k=1\).
For each \(r>0\), [Theorem 10.1 on p. 47](../../../literature/pdf/Ope26i.pdf#page=47) gives a constant \(C>0\) and, for every sufficiently large integer \(h\), a trivalent approximation of \(\operatorname{Tag}(h,h)\) with all data exposed, size \(O(2^h h^{1+r})\) and gap at least
\[
             2^h\,2^{-C(\log(2h))^2}.
\]
All unmarked logarithms are binary.
In particular the gap exceeds \(2^h\,2^{-C'\sqrt h}\) eventually for a fixed \(C'>0\).
The conclusion is conditional on the dimension hypothesis throughout this argument.

<a id="field-and-cube"></a>
## Field transfer and the excluded cube

A spectral flat is an isometric copy of Euclidean space in a spectral space, with simultaneous tensor prices at every finite placement.
On a finite support of positive diameter the prices are \(H=c\log\phi\) for one spectral point \(\phi\), with \(c\) the binary diagonal price.
Thus binary wires measure distance, the price of a product is the sum of prices, local contractions cannot increase price, \(H(0)=-\infty\), and a nonzero local tensor costs zero.
I used [Section 2, pp. 7–11](../../../literature/pdf/Ope26i.pdf#page=7), in particular the tree bounds (2.1), transport (2.2), the ordinary sum estimate (2.3), the limit operations in Section 2.3 and Lemmas 2.2–2.3.

[Lemma 7.1 on p. 30](../../../literature/pdf/Ope26i.pdf#page=30) transfers existence of an \(a\)-flat for a fixed integer \(a\ge1\) from all finite prime fields to all fields.
For a finite list in \(\mathbb R^a\), identify repeated sites and deal with a singleton locally.
The distances are \(c\log\phi(E_{ij}(2))\), and (2.1) bounds \(c\) below by the diameter and above by the length of a fixed spanning tree.
In characteristic \(p\), Lemma 2.3 transfers the entire tuple of evaluations from \(\mathbb F_p\) with the same scale.
In characteristic zero, take distinct primes tending to infinity and diagonalize over all rational coefficient arrays on the fixed parties and the one scale.
Each array has eventually defined reductions and a uniform rank bound from its format.
Each fixed restriction, product or direct sum involves only finitely many coefficients and survives after excluding finitely many primes.
The limiting evaluations therefore satisfy all spectral axioms over \(\mathbb Q\) and preserve the required distances.
Apply Lemma 2.3 again for the extension from \(\mathbb Q\).
Exhaust \(\mathbb Q^a\) by finite lists containing zero and base the pointed ultralimit at zero.
Each rational site has bounded representatives and all pairwise distances persist.
Section 2.3 supplies simultaneous prices in the limit and completion, so compatibility of the separately chosen finite witnesses was unnecessary.

The two-party flattening rank gives a distance-one pair.
[Corollary 3.4 on pp. 15–16](../../../literature/pdf/Ope26i.pdf#page=15) gives the segment, and rescaling about its midpoint and taking a pointed ultralimit gives a line.
Realized dimensions are downward closed by restriction.
Under maximality of \(k\), the corner distance array of the unit \((k+1)\)-cube has positive maximum-norm distance from the realizable arrays in complete geodesic spectral spaces over \(F\), even allowing rescalings.
Otherwise, basing each increasingly accurate configuration at one corner makes all the other corners bounded in the pointed ultralimit.
After geodesic extension, [Section 4.4 on pp. 22–23](../../../literature/pdf/Ope26i.pdf#page=22) fills the exact corners by successive coordinate interpolations.
Dilating the filled cube about its center and taking another pointed ultralimit gives the forbidden flat.
In particular, under the same hypothesis even a single exact cube of any positive side length is impossible.

<a id="tag-and-gap"></a>
## Tagged data and the error price

In [Definition 8.1 and (8.1), pp. 30–31](../../../literature/pdf/Ope26i.pdf#page=31), take integers \(h,w\ge1\) and \(n=2^h\).
The tensor \(\operatorname{Tag}(h,w)\) has \(n\) ordered \(w\)-bit payloads \(p_a\) and \(n\) records \((a_i,q_i)\) of \(h+w\) bits.
Its entry is one precisely when the \(a_i\) permute \(0,\ldots,n-1\) and \(q_i=p_{a_i}\) for all \(i\), and zero otherwise.
A bit network equates the binary indices on the two ends of each wire and sums products of local entries over the internal bits in the field.
A closed wire without vertices contributes the field element \(2\), which vanishes in characteristic two.
Size counts local tensors and wires with multiplicity, counting every open port even when both ends of a wire are open.
In a trivalent network each local tensor has at most three ports.
Bounded-arity tables have constant-size trivalent implementations by selecting one entry.
A deterministic Boolean check with fixed padding has one history per accepted input.
This uniqueness matters in positive characteristic.

Place the data at the origin and \(b_j\) pairs of auxiliary bits at \(-e_j,+e_j\) for each coordinate unit vector \(e_j\) in \(\mathbb R^k\).
Their through identity \(I_X\) costs \(h_X=2\sum_j b_j\).
A network \(X\) approximates \(f\) with gap \(D\) if
\[
                 H(X-f\otimes I_X)\le h_X-D
\]
for every isometric placement of this ordered frame induced by a spectral \(k\)-flat over \(F\) in any spectral space.
Rescaling the whole spectral space gives the corresponding estimate multiplied by the dilation.
The star through the center bounds the summation scale by \(2k\), even if some directions have no ports.
Exposing \(p\) pins previously fixed pointwise costs at most \(2kp\) in gap by summing their \(2^p\) indicator terms.

For [Lemma 8.2, pp. 31–32](../../../literature/pdf/Ope26i.pdf#page=31), replace \(m\) exact occurrences by approximations with gaps \(D_i\ge0\), retaining every new catalyst pair.
The term with no new errors inherits the outer gap \(D\) after subtraction of the target.
For each nonempty error set perform the old contraction at the origin, leaving the new catalysts in place.
Moving the old external catalyst bits out costs exactly their through budget, while every erroneous occurrence saves its own \(D_i\).
There are at most \(2^m\) summands including the old error.
Equation (2.3) gives gap at least \(\min(D,D_1,\ldots,D_m)-2km\).
Only pins held fixed during the entire contraction may use pointwise estimates.
This permits replacement of a whole product tensor as one occurrence when a joint gap has been proved for that product.

<a id="routing-protocol"></a>
## The routing identity and its budget

In [Definition 9.1 and Theorem 9.2, pp. 32–33](../../../literature/pdf/Ope26i.pdf#page=32), fix \(A>1\), rational \(p>1\), and any sufficiently large integer \(W\) with \(pW\) integral.
Write \(t=2^{-W}\), and take \(k=1\) henceforth.
For all large \(h\) and \(h\le w\le h^A\), each valid permutation gives an exact ordinary sum over \(F\) for the payload matching times \(N_c=O(nw)\) through wires.
The \(O(n)\) sites lie in layers \(0,\pm M\) for a fixed integer \(M>1\), with payloads in layer zero and each catalyst pair between opposite layers.
Each site has \(O(w)\) external bits and a bounded number of slots of capacity \(O(w)\), each with a fixed bit order.
The positions and partition of slots into link groups are fixed independently of tags and choices.
Each term pairs slots within groups at most once per slot.
A link of integer width \(yw\) and scale \(t_e\) has charge \(\lambda y+t_e^p\).
Scale-zero groups have bounded size and include all cross-layer links, whose lengths \(\lambda\) dominate the layer distance.
Positive-scale groups have size at most \(2^{th+o(h)}\), with \(t_e=t\) and \(\lambda=1\).
Lengths belong to a fixed finite set of nonnegative rationals.
Equation (9.1) gives
\[
                 \sum_e(\lambda_e y_e+t_e^p)\le10n+2MN_c/w.
\]
A deterministic random access machine reads the tags and a selector of \(O(nh\operatorname{polylog}h)\) bits and rejects invalid selectors.
Its step count and its counts of input, output, memory and advice words are all \(O(n\operatorname{polylog}h)\), with \(O(h)\) bits per word.
Apart from memory selection each step uses a fixed circuit of \(O(h\operatorname{polylog}h)\) gates on a bounded number of words, including address computation and state changes.
Each accepted selector specifies one term.
Each site uses a fixed trivalent network of size \(O(w\operatorname{polylog}h)\) configured by \(O(h\operatorname{polylog}h)\) bits.
The proof needs nonuniform finite tables, with all constants fixed before \(h,w\) and the permutation vary.

## Local failures and exact replacements

I checked [Proposition 9.3 on pp. 33–38](../../../literature/pdf/Ope26i.pdf#page=33) with costs divided by \(n\).
The core has bounded degree, routes of bounded hop count and a total normalized capacity fee at most one.
Each activation adds a bounded-degree list of probes of total normalized fee \(P\).
A commodity is an indexed pair with a specified core route of length at most \(a_i\) from a fixed finite set of positive rational bounds.
There are \(O(n)\) commodities of bounded incidence.
A fixed-radius core ball tests one joint spectral metric on its vertices, allowing scale zero.
Within the ball the commodity distances must equal \(x_i\in[0,a_i]\), opposite ends must be at distance \(2M\), and core links and any probes being tested must have distance at most their charge length.
The discrepancy minimizes the maximum equality error or positive violation.
A spanning tree bounds the minimizing scales by (2.1), since comparison with scale zero already bounds the discrepancy.
The normalized spectrum is compact.
Changing quotes changes a ball discrepancy by at most their maximum change there.
Bounded overlap gives continuity of the sum of discrepancies divided by \(n\) in the norm from \(\langle u,v\rangle=n^{-1}\sum_i u_iv_i\).
Consistency means that this normalized sum tends to zero as \(h\to\infty\).
At any fixed tolerance, the bounded local formats and a finite cover of their quote boxes allow table lookup with arbitrarily small fixed slack.

On a failed ball demand every positive-priced commodity and every catalyst pair once, with total quoted cost \(L>0\).
Allow as replacements all commodities, catalyst pairs and tested links.
Increasing their costs by a common small amount to \(\ell_e>0\) gives
\[
          \sum_{\mathrm{demand}}d_e < L_- \max_{\mathrm{available}}d_e/\ell_e
          \qquad (0<L_-<L)
\]
for every normalized spectral metric on a nonsingleton ball.
Indeed the maximum is positive by connectedness and (2.1).
Failure first with \(L\) along increases tending to zero would, after scaling that maximum to one and using the tree bound, give a limiting metric satisfying every cap.
The sum of demanded distances would be at least \(L\), forcing equality at every demand.
All zero-priced commodities would have zero distance too, contradicting failure.
Compactness then permits \(L_-\), while a singleton needs only local tensors.

Use width \(b_0\) per demand and as supply a direct sum over alternatives \(e\) of wires of widths \(\lfloor b_0 L_-/\ell_e\rfloor\).
The strict uniform margin absorbs bounded rounding for sufficiently large \(b_0\).
Lemma 2.2 gives the \(q\)-th demand power by restriction from at most \(C(b_0)\) copies in direct sum of the \(q\)-th supply power.
Expanding yields at most \(C(b_0)m^q\) terms for \(m\) alternatives, each costing at most \(bL_-\) for \(b=b_0q\).
The number of bits specifying a term divided by \(b\) is at most \((\log C(b_0)+1)/(b_0q)+(\log m)/b_0\).
Choosing \(b_0\) and then \(q\) makes this ratio arbitrarily small.

For \(J=O(w)\) copies a selector specifies just the histogram in \(O(\log(2w))\) bits.
The histogram fixes all widths.
The actual choice word travels on a bounded core tree, at a cost below \(Jb(L-L_-)/2\) by the preceding rate estimate.
The sites verify its histogram and order their positions accordingly.
Summing internally over these words retains each ordered choice with its original coefficient, including repetitions in the field.
Fixed tables, prefix sums and sorting on \(O(w)\) positions with \(O(\log w)\)-bit labels cost \(O(w\operatorname{polylog}h)\) since \(w\le h^A\).

## Inventory and payment for probes

Write \(z_i\) for outstanding bits in units of \(w\) and \(a=(a_i)_i\).
For \(0<s\le1\) set
\[
  F_s(z)=\max_{0\le y\le a}(\langle z,y\rangle-s f(y)),\qquad x=x_s(z).
\]
Here \(x_s(z)\) denotes the unique maximizer for the strongly convex score \(f\) below, with \(f(0)=0\).
Charge \(S\) for installed lengths and purchased capacity, crediting \(2M/(nw)\) per external catalyst bit consumed.
An unused bit can always be returned through its center for that credit.
The potential to control is \(S+F_s(z)\).

The box optimality signs and the zero lower-face derivative give \(z_i\ge s\nabla_i f(x)\ge s\mu x_i\) for strong convexity constant \(\mu>0\).
The second bound follows by varying only coordinate \(i\) with the normalized inner product.
Above a fixed integer stock cap exceeding all gradient coordinates one has \(x_i=a_i\), so direct routing of the surplus is paid for by the exact linear decrease of \(F_s\).
Adding the two optimality inequalities for \((s,z),(s',z')\) gives
\[
 \|x_s(z)-x_{s'}(z')\|\le
       (\|z-z'\|+C|s-s'|)/(\mu\min(s,s')) .
\]
Comparing their objective values gives derivatives \(x\) in \(z\) and \(-f(x)\) in \(s\), hence a uniform quadratic remainder away from \(s=0\).

A fixed positive mean discrepancy provides \(\Omega(n)\) disjoint balls failing by a fixed amount, by bounded overlap and bounded individual discrepancies.
For each finite local format the failure set at this threshold is compact.
The strict cost saving and lower bounds on demanded positive quotes persist in a neighborhood, giving finite menus with uniform margins.
An \(o(1)\) error in normalized norm can spoil fixed coordinate accuracy on only \(o(n)\) balls.
Use \(\lfloor\alpha w/b\rfloor\) copies per ball for fixed small \(\alpha>0\), checking stock and skipping deficiencies.
The stock inequality guarantees sufficient supply on accurate balls for \(s\) bounded below.
The inaccurate balls contribute \(o(1)\) normalized cost.
At the original marginal prices, new commodity demands enter stock, replacement catalysts use their center routes, and consumed external pairs earn their credit.
The first-order saving is \(\Omega(\alpha)\) and the quadratic error \(O(\alpha^2)\), leaving a fixed decrease per simultaneous round.

Let \(j\ge0\) have integral at most one as below.
Excess is \(f(x)-j(s)\), enlarged at \(s=1\) by taking the maximum with the mean payload quote minus one.
For fixed rational \(s\), the activation condition (9.2) requires a positive lower limit of
\[
       (s/2)D_f(x',x)-P,\qquad
       D_f(y,x)=f(y)-f(x)-\langle\nabla f(x),y-x\rangle
\]
along every core-consistent grid sequence with excess bounded positively away from zero and every resulting probe-consistent sequence \(x'\).
For excess above \(1/4\) this gives a uniform margin \(\zeta>0\) when the two discrepancies are sufficiently small.
Otherwise one could take a subsequence with discrepancies tending to zero and margin tending to zero or worse.
The gradient bounds allow replacement of the grid approximation by the true original maximizer.
Each new activation uses the core test alone, and the subsequent test includes exactly the core and the probes just purchased.
Earlier purchases remain paid.

After purchasing the probes keep half the inventory in reserve, starting at \(s/2,z/2\) with exactly half the original potential component \(F_s(z)\).
Feed the reserve at rate \(z/s\) up to time \(s\), applying replacements before each increment until the probe discrepancy is small.
At the current maximizer \(x'\), optimality of the original \(x\) bounds the derivative by
\[
 \langle z/s,x'\rangle-f(x')
 \le F_s(z)/s-D_f(x',x)
 \le F_s(z)/s-2(P+\zeta)/s .
\]
Thus the feed recovers at most \(F_s(z)/2-P-\zeta\).
On a sufficiently fine fixed mesh the summed quadratic errors are of order the mesh spacing.
Rounding whole bits while returning exactly the reserved total costs \(o(1)\), leaving at least \(\zeta/2\) net saving.

Start with zero stock and \(s=1\), inject the payloads and then decrease time to a fixed rational \(s_0>0\) with \(s_0 f(a)<1\).
Before each increment use replacements or purchases to bring excess to at most \(1/2\), with the overlap down to \(1/4\) allowing fixed precision.
The injection derivative is at most \(3/2\), and the cost density during the time decrease at most \(j(s)+1/2\).
A fine fixed mesh bounds each phase by two including rounding.
Routing the remainder costs at most \(F_{s_0}(z)+s_0 f(a)\) by testing \(a\) in the maximum.
Including the initial core fee leaves \(S<10\).

Both loops admit fixed stopping bounds even though \(S\) can be negative.
Capped stock and bounded derivatives uniformly bound the cost of completing the feed or the outer schedule directly.
After sufficient accumulated savings one can do so without further tests.
Only finitely many times, thresholds, purchases and rounds are needed.
Consequently \(O(w)\) catalyst bits per pair and a bounded number of slots per site suffice.
Combining uses of one link pays its capacity once.
Greedy ball packing, table lookups and bounded lists of stock changes fit the control bound, with canonical zero padding and a single encoding per histogram.
Ordered bit positions keep each replacement valid inside later contractions.

## The fixed layout and its computation

In [Lemma 9.4, pp. 39–40](../../../literature/pdf/Ope26i.pdf#page=39), a stage of fixed scale \(0<\tau\le1\) matches \(n\) distinct inputs to distinct outputs within groups of equal input and output lengths \(2^{\tau h+O(1)}\) and \(O(n)\) total positions.
For a fixed integer subdivision factor \(d\ge2\) take \(D=2^{\lfloor\tau h/(9d)\rfloor}\).
In blocks of length \(D^9\) cap each of \(D\) colors at \(4D^8\) pairs on each side.
Each endpoint block forbids at most \(D/4\) colors.
Distinct slots of each color give fixed entering and exiting groups, leaving per color a list of length \(4D^8\lceil m/D^9\rceil\) from a list of length \(m\).
After \(9(d-1)\) rounds the length drops from \(\Theta(D^{9d})\) to \(\Theta(D^9)\), with total growth at most a factor eight per round.
Entering stages, one central stage and reversed exits give \(18(d-1)+1\) moves of scale \(\tau/d\).
Using fresh slots for each pair at both ends keeps concurrent paths disjoint at every boundary.
The block and color positions can be padded and identified before knowing any matches.

For linear word time the advice uses \(D^4\) strings of \(\ell=\lceil Ch\rceil\) colors.
For any forbidden set of size at most \(D/4\), the probability that a random string hits it on at least half the positions is exponentially small in \(\ell\), by the binomial tail.
The union bound \(2^D\binom{D^4}{D}\exp(-\Omega(\ell D))<1\) for large \(C\) leaves fewer than \(D\) such strings for each set.
A block maintains their masks with \(O(D^4\ell)\) total updates by occurrence lists.
Index a string by the two endpoint residues modulo \(D^2\).
A full scan of \(D\) colors is needed only if the two masks cover the string, so charge it to a block covering at least half.
Its final forbidden set allows fewer than \(D\) charged strings, each tried at most \(D^7\) times there by distinct positions.
Thus scans cost at most \(D^9\) per block.
Splitting each mask into a bounded number of chunks of at most \(h/2\) bits permits table lookup of the first free bit.
Chunks of at most \(h/3\) bits allow product tables of size \(O(2^{2h/3})\).
These fit \(O(n)\) advice and the stated step bounds.

Apply this with \(\tau=1,d=1/t\), giving \(N=18(t^{-1}-1)+1\) stages.
A matched pair in a stage is a tile.
Each position occurrence has a separate column with layers \(0,\pm M\), a center route of length \(2M\) and one catalyst pair.
Tile links at each layer have length one and scale \(t\).
Fixed identifications and sampler joins within layers have length and scale zero.
Within a group of length \(l_G\), one can fix a union of a bounded number of matchings connecting every pair of subsets of sizes at least \(\delta l_G\) on the output and input sides.
A uniform matching misses any fixed pair with probability at most \((1-\delta)^{\delta l_G}\).
Thus the failure probability for \(D_0\) independent matchings is at most \(4^{l_G}\exp(-D_0\delta^2 l_G)<1\) for large \(D_0\).
The core fee \(3Nt^p\) tends to zero as \(W\) grows.
Each payload commodity follows its \(N\) tiles.
Each tile \(b\to c\) has two further commodities, called altimeters, from the center of \(b\) to the signed ends \(M\alpha\) of \(c\), \(\alpha=\pm1\), with route bound \(M+1\).
A probe joins the first input to the last output of a chain in one group at layer zero, with length one and scale \(t\).
All positive groups have size \(2^{th+O_W(1)}\) up to fixed factors, while other links use private bounded groups.

<a id="line-test"></a>
## Why a local test reads signed displacements

Write \(T=t^2\) and \(\eta=T/100\), and denote the chain length in Section 9 by \(H_0=\lceil32/T\rceil\).
Fix a ball radius covering all sites of any one payload path or any one chain of \(H_0\) distinct tiles connected by sampler joins, rooted at its start.
This depends on hop counts and is independent of \(M\).
In [Lemma 9.5, pp. 42–44](../../../literature/pdf/Ope26i.pdf#page=42), the goal for large fixed \(M\) and sufficiently small discrepancy is a common coordinate \(z_b\in\mathbb R\) for each column of that path or chain.
Identified centers and joins coincide, the quoted payload distance is accurate within \(\eta\), and a tested probe caps its endpoint distance by \(1+\eta\).
For an altimeter of quote \(x_i\) the required reading, using \(u_+=\max(u,0)\), is
\[
           |v_i-(\alpha(z_c-z_b))_+|\le\eta,\qquad v_i=(x_i-M)_+.
\]

For exact tests take a hypothetical sequence of failures at tolerance \(\eta/2\) with \(M\to\infty\), fixing the bounded incidence pattern on a subsequence.
The opposite ends are \(2M\) apart and both within \(M\) of the center.
Use Theorem 4.3 to extend and take a pointed ultralimit at the first center.
Segments between representatives give geodesics in this limit, and (3.4) extends them to its spectral completion.
All involved centers stay bounded by the hop bounds, and the segments give oriented lines at every fixed finite parameter.
By (3.4) corresponding points of two successive lines remain within one on a tile and coincide on a join.
All lines thus have bounded synchronous separation.

The paper uses the [parallel-set splitting of Bridson and Haefliger](../BH99/readme.md#edition) here.
I checked the synchronous boundedness convention and Theorem II.2.14 in the [1999 volume, pp. 182–183](../../../literature/pdf/BH99.pdf#page=205).
The lines in this completed geodesic spectral space satisfy its hypotheses by Theorem 4.3 and the synchronous bounds above.
I did not recheck the book's entire proof.
I checked the required one-dimensional implication directly from [equations (4.4) and (4.5), p. 22](../../../literature/pdf/Ope26i.pdf#page=22).
For two such lines \(a,b\), the function \(d(a(t),b(t+u))\) is convex and bounded in \(t\), hence constant, say \(g(u)\).
Continuity and \(g(u)\ge|u|-g(0)\) give a minimum \(\rho\) at some \(u_0\).
For \(L>0\) apply (4.4) from \(b(u_0)\) toward \(b(u_0\pm L)\) at fraction \(0<\epsilon<1\), with reference point \(a(0)\).
Minimality gives \(g(u_0\pm L)^2\ge\rho^2+(1-\epsilon)L^2\).
Letting \(\epsilon\downarrow0\) and applying (4.5) to \(a(0),a(L),b(u_0+L),b(u_0)\) forces equality at \(\rho^2+L^2\) for both diagonals.
If \(\rho>0\), taking \(L=\rho\) produces an excluded square.
Thus \(\rho=0\) and all lines coincide with a common orientation.
This is the only dimension needed here.

The moving ends at radius \(M\) require a separate limit.
For \(D=d(q,p_0)\le1\) and \(E_r=d(q,p_r)-r\) on a unit-speed segment of length \(M\), the triangle inequality gives \(E_r\ge E_M\), \(|E_M|\le D\) for \(0<r<M\).
Equation (4.4) gives \((r+E_r)^2\le r^2+2rE_M+D^2\), hence \(0\le E_r-E_M\le D^2/(2r)\).
With \(q\) the center of \(b\) and \(p_r\) on the signed ray from the center of \(c\), first take the ultralimit at fixed \(r\), then let \(r\to\infty\).
The tail bound identifies the limit of \(x_i-M\) with \(\alpha(z_c-z_b)\).
Positive parts preserve the error bound.
The finite list of limiting coordinates contradicts failure at tolerance \(\eta/2\).
For fixed large \(M\), compactness of the quotes and the tree bound on scales give an exact limiting test from discrepancies tending to zero.
Reusing its coordinates keeps joins exact and gives tolerance \(\eta\) for the approximating tests.

## Signed readings pay for activations

For [Sections 9.4–9.5, pp. 44–46](../../../literature/pdf/Ope26i.pdf#page=44), take
\[
 f(x)=c_0\langle x,x\rangle+\frac{W^{-4}}{nN}\sum_{\rm altimeters}(v_i/T)^2,
 \qquad j(s)=W^{-2}\min(s^{-1},t^{-8}).
\]
Choose rational \(c_0>0\) so the first term is at most \(W^{-4}\) on the box.
It supplies strong convexity, and the squared positive parts give Lipschitz derivatives that vanish on the lower faces.
The integral of \(j\) is \(W^{-2}(1+8W\ln 2)\le1\) for large \(W\).
At fixed rational \(s\) the maximization separates into one-variable piecewise quadratics.
Rounding on a vanishing mesh and tabulating bounded stocks in multiples of \(1/w\) takes polynomially many entries in \(h\) and \(O(\log h)\) bits per coordinate.
Uniform \(o(1)\) coordinate errors suffice because the number of coordinates is \(O(n)\).

Put \(R_s=s\sum_{\rm altimeters}(v_i/T)^2/(nN)\).
For \(s<t^8\), the bound \(v_i\le1\) gives \(f(x)<j(s)\).
For \(s\ge t^8\) and \(R_s<1\), one has \(sf(x)\le2W^{-4}<sj(s)\).
At \(s=1\), core consistency leaves only \(o(n)\) exceptional payload paths because the roots are distinct.
Each contributes at most \(N\) to the sum of payload quotes.
On each good path add displacements in its own frame.
The absolute value of a displacement is the Euclidean norm of its two positive signed components.
Replacing the components by the readings costs at most \(\sqrt2\eta\) per tile.
Each tile is used once, so Cauchy–Schwarz bounds the mean quote by
\[
        \eta+N(T\sqrt{R_1}+\sqrt2\eta)+o(1).
\]
This is below one when \(R_1<1\) and \(W\) is large, since \(NT=O(t)\).
Thus strictly positive limiting excess forces \(R_s\ge1\) eventually.

Mark a tile with one sign satisfying \(s(v_i/T)^2\ge1/4\) if possible.
Unmarked tiles contribute at most \(1/2\) in all, while one marked tile contributes at most \(2/(nNT^2)\).
Thus at least \(\beta nN\) tiles are marked, with \(\beta=T^2/4\).
Take maximal tile-disjoint chains of length \(H_0\) with the same sign within a group.
If \(2H_0\lceil\delta l_G\rceil\) unused tiles of one sign remained, divide them into \(H_0\) equal blocks.
Starting from the first, the sampler property preserves reachability of at least \(\lceil\delta l_G\rceil\) tiles in each next block, contradicting maximality.
For \(\sum_G l_G\le C_W n\) per stage, fix \(\delta\) so \(4H_0\delta C_W<\beta/2\).
Ceilings contribute \(o(n)\) since the shortest group grows unboundedly.
This gives \(\Omega(n)\) disjoint chains and hence matching probes.
A deterministic scan through bounded-degree paths of fixed length suffices.

On any resulting probe-consistent sequence \(x'\), all but \(o(n)\) chain roots pass the coordinate test.
If no marked reading on a good chain fell to \(v_i'\le v_i/2\), the signed displacements would sum to at least \(H_0(T/4-\eta)>1+\eta\), contradicting its probe.
The divergence of \(g(u)=(u-M)_+^2\) dominates \(((u'-M)_+-(u-M)_+)^2\) by checking the two sides of \(M\).
Each good chain therefore contributes at least \(W^{-4}/(32nN)\) to \((s/2)D_f(x',x)\) on a distinct coordinate.
A probe costs \(t^p/n\le W^{-4}/(64nN)\) for sufficiently large \(W\) because \(W^4Nt^p\to0\).
The positive fraction of good chains and negligible exceptions give (9.2).
One can fix \(W,\delta\), the radius, \(M\) and \(c_0\) in that order, so the thresholds used by Proposition 9.3 are uniform.

<a id="compaction"></a>
## Compacting active positions

I checked [Lemma 10.2 on pp. 47–48](../../../literature/pdf/Ope26i.pdf#page=47) for \(m\le CK\) possible positions, \(K\) targets and at most \(K/2\) active positions, with fixed \(C\ge1\).
A graph of degree bounded on both sides in terms of \(C\) admits an injective neighboring assignment of all active positions in deterministic \(O_C(K)\) operations on \(O(\log(2K))\)-bit words.

Reserve \(R=\lfloor K/4\rfloor\) targets.
On the others, \(d\) random choices per position miss a fixed pair of sets of sizes \(\lceil\Delta K\rceil,\lceil K/5\rceil\) with probability at most \((4/5)^{d\lceil\Delta K\rceil}\).
Taking \(d\) large beats the \(2^{(C+1)K}\) possible pairs.
A greedy assignment always leaves at least \(\lceil K/5\rceil\) targets free for large \(K\), so fewer than \(\lceil\Delta K\rceil\) positions remain unmatched.
On the reserve, eight choices per position give a failure probability at size \(l\le\Delta K\) bounded by
\[
  \binom ml\binom R{4l}(4l/R)^{8l}
  \le \big(C_1(l/K)^3\big)^l .
\]
Choose \(\Delta\) small first, so \(4\Delta K\le R\) and \(C_1\Delta^3<1/2\).
Summing below and above \(\sqrt K\) gives \(o(1)\).
Independent permutations of padded target-sized blocks in each layer bound target degrees and only reduce the subset probabilities by sampling without replacement.
More than \(4l\) neighbors with \(8l\) incidences force a degree-one target even counting repetitions.
Assign its one remaining position and delete that position.
A deterministic queue processes each incidence a bounded number of times, and bounded \(K\) permits complete graphs.

<a id="amplification"></a>
## Sorting and amplification

For \(w\ge h\), [Section 10.2 on pp. 48–49](../../../literature/pdf/Ope26i.pdf#page=48) uses \(O(nh)\) comparators to sort by tags.
I rely on the [AKS conference statement check, p. 1](../AKS83/readme.md#edition) for this established predetermined network bound, with \(n=2^h\).
I did not inspect the AKS proof.
Each comparator costs \(O(h+w)\) gates including copying and payload selection.
Comparing the sorted tags against their positions and the payloads against the prescribed list gives an exact \(O(nwh)\) tagged test.
Conversely a stable sort of \(2^d\) records of \(v\) bits uses one \(\operatorname{Tag}(d,v)\) call and \(O(2^d(d+v))\) additional size.
Guess input positions, verify the permutation and check nondecreasing keys with increasing input positions at ties.
This fixes the witness even for identical records.

For Lemma 10.3 let an exposed trivalent approximation \(X\) of \(f=\operatorname{Tag}(h,w)\) have size \(S\) and gap \(D\ge4k(\log h+3)\).
For any fixed \(C'>0\), all large enough \(h\) and integers \(s\ge1\) with \(\log s\le h^{C'}\), the batch of \(s\) tests has size at most \(C_{\rm amp}sS\) and gap at least \(sD/(2h)\), with \(C_{\rm amp}\) absolute.
Write \(F_0=f\otimes I\), \(E=F_0-X\), and retain terms of \((X+E)^{\otimes s}\) with at most \(p_0=\lfloor s/h\rfloor\) errors.
At a frame price \(c\log\phi\), divide evaluations per copy by \(\phi(I)\).
For \(F_0,E,X\) the resulting bounds are respectively \(1,z,1+z\) with \(z=2^{-D/c}\le1/h\), since \(c\le2k\).
For a term with \(j>p_0\) errors use \(z^j\le(hz)^{p_0+1}h^{-j}\).
The omitted sum has normalized evaluation at most
\[
         (hz)^{p_0+1}(1+z+1/h)^s.
\]
Using \(p_0+1\ge s/h\) and \(\log(1+z+1/h)<3/h\) gives discount at least \(s(D-c(\log h+3))/h\ge sD/(2h)\).
Exact copies need no truncation.

Expanding retained errors gives three distinct choices per position, ordinary \(X\), selected \(F_0\) and selected \(-X\), with at most \(p_0\) selected.
The choices have separate encodings even in characteristic two.
Local signs and canonical inactive states preserve multiplicities.
An \(F_0\) position bypasses the catalyst and sends only data to an exact test.
If \(p_0=0\) use the ordinary copies.
Otherwise halve the candidate list until at most \(4p_0\) remain.
Every actual halving has at least \(2p_0\) targets, so Lemma 10.2 applies.
The list lengths sum to \(O(s)\), giving data cost \(O(snw)\), and exact tests cost \(O(p_0 nwh)=O(snw)\).
Switching and bypasses cost \(O(sS)\) since \(S\ge nw\).

I checked the odd-even merger construction and sorting count in [Batcher, 1968](../Bat68/readme.md#edition), [pp. 308–310](../../../literature/pdf/Bat68--author.pdf#page=2), without a full review of its appendix proof.
For \(2^d\) items the count \((d^2-d+4)2^{d-2}-1\) is \(O(2^d d^2)\).
The bitonic construction checked in the same source note also suffices.
I accept this size bound for the timed memory trace of \(O(s)\) word operations in the amplification construction.
A scan after sorting by address and time verifies every read against initialization or the last write, with fixed padding and access order.
Determinism leaves one legal history per choice.
The cost \(O(s\operatorname{polylog}(2s))\) is \(O(snw)\) since any fixed power of \(\log(2s)\) is eventually dominated by \(2^h\) in the stated range.

<a id="profile"></a>
## The width profile and stable packing

In [Section 10.3, pp. 49–50](../../../literature/pdf/Ope26i.pdf#page=49), put \(L(h)=\log(2h)\).
For \(a\ge1\) and \(w=\lceil h^a\rceil\), let \(r(a)\) be the infimum of exponents \(r\) admitting exposed approximations of size \(O(nwh^r)\) and gap at least \(n2^{-CL(h)^2}\) for some \(C>0\) and all sufficiently large \(h\).
Write \(r_*=r(1)\), \(r_\infty=\inf_{a\ge1}r(a)\).
Port counts and exact sorting give \(0\le r(a)\le1\).
Pinning the extra data bits in a wider call yields the narrower predicate.
Conversely splitting across narrower calls with shared tags checks the whole wide predicate, costing \(O(nh)\) extra per slice.
The number of slices is polynomial in \(h\) for two fixed exponents, so increasing \(C\) absorbs the additive gap loss in Lemma 8.2.
These two directions give \(0\le r(a)-r(a')\le a'-a\) for \(a'\ge a\), and also allow constant factors in width.

For \(a>1\), Proposition 10.4 gives
\[
             r_*\le1-1/a+\max\{r(a)/a,r_\infty\}.
\]
Stably sort the combined source and target list by successive digits, least significant first, and finally scan for one record of each type per tag with matching payloads.
Each pass uses \(k_0=\lfloor h^{1/a}\rfloor\) bits per digit, blocks of \(2^{2k_0}\) positions and dyadic pack size \(P\in[h^{B-1},2h^{B-1})\) for fixed \(B>1\).
A stable block sort followed by a second tagged transport aligns each digit run on pack boundaries.
Rounding all runs adds at most \(O((2^{k_0}+1)P)\) slots per block.
The scans for run lengths and destinations need \(O(h)\) gates per slot.
Old dummies have determined destinations, new padding sources fill the remaining holes in increasing order verified by carrying source positions, and extra slots used to reach powers of two have identity tags and zero payloads.
This makes the completion unique.
A stable sort of the packs by digit therefore preserves the order of real records at ties, ignoring vacancies.
Over \(O(h/k_0)\) passes both the fractional growth \(O(2^{-k_0}P)\) per pass and the partial-block overhead \(O(2^{2k_0}+2^{k_0}P)\) per pass keep the total length \(\Theta(n)\).

For each fixed \(e>0\), block calls of address length \(l=2k_0+O(1)\) have width \(O(h)=O(l^a)\).
Their \(s=\Theta(n/2^l)\) copies satisfy \(\log s=O(h)=l^{O_a(1)}\).
Amplifying each collection gives size \(O(nh\,h^{(r(a)+e)/a})\) and gap \(\Omega(n2^{-CL(l)^2}/l)\).
The pack sort has \(\Theta(n/P)\) positions, address length \(h-O(\log h)\) and width \(O(hP)\).
Its size is \(O(nh\,h^{r(B)+e})\), and increasing the gap constant absorbs the polynomial factor \(P\).
There are polynomially many product substitutions across all passes, so their additive gap loss is negligible.
Taking \(e\downarrow0\) and the infimum over \(B>1\) gives the displayed inequality.

<a id="pruning"></a>
## Pruning the identity and counting installed slots

In [Section 10.4, pp. 50–53](../../../literature/pdf/Ope26i.pdf#page=50), tensor each permutation identity with its tag indicator at the origin and sum over all permutations.
This gives the exact tagged tensor with the same external catalysts for all tag choices.
For \(h^{1+\kappa}\le w\le h^A\) with fixed \(0<\kappa<A-1\), discard terms whose cross-layer sum of \(\lambda y\) is below \(2MN_c/w-n\).
Placing sites at layer coordinates divided by \(M\) makes local tensors and same-layer links free and bounds a cross-layer wire bundle by \(\lambda yw/M\).
Each discarded term has price at most \(2N_c-nw/M\).
There are at most \(n!\,2^{O(nh\operatorname{polylog}h)}\) terms, so (2.3) costs \(O_k(nh\operatorname{polylog}h)=o(nw)\), including the sum over exposed tags.
The retained contraction has gap \(\Omega(nw)\).
Subtracting the cross-layer lower bound from (9.1) leaves at most \(11n\) for the positive-scale links in (10.1).
Fixed rational charges allow an exact control test.

Let \(u\) be smooth, positive, eventually constant, with \(u(1)>r_*\) and \(0\le-u'<1\).
Set \(a=\log_h w\), \(b=-u'(a)\), \(v=u(a)+ab\).
In Lemma 10.5 the notation \(T\) now denotes the address fraction \(2^{-W}\).
Choose rational \(p>1\) close enough to one that \(v-pb\) has positive minimum on \([1+\kappa,A]\), using \(v-b=u+(a-1)b>0\).
Take \(pW\) integral and \(Y=T^p\).
Splitting a positive link into padded chunks of width \(\lceil Yw\rceil\) needs at most \(y/Y+1\) chunks.
Equation (10.1) thus permits the bound \(c_*n\) per term with \(c_*=22T^{-p}\).
For any fixed \(\epsilon>0\), \(7c_*T^vY^{1-b}=154T^{v-pb}\le\epsilon\) uniformly for sufficiently large \(W\).

The physical network must accommodate every term using fixed wiring.
At scale zero, bounded groups allow direct switches.
At positive scale, orient links and reserve distinct slots for each direction and chunk before grouping them.
Pack whole groups into bins of dyadic size \(B_0=2^{Th+o(h)}\) at least twice the largest duplicated group size.
Using the next available bin when a group no longer fits makes all bins except possibly the last at least half full, giving \(O(n/B_0+1)\) bins.
Take \(K\) a sufficiently small fixed dyadic fraction of \(B_0\).
Batch at most \(K/2\) transports at a time within a bin, filling all but the last batch.
Reserving \(K\) positions per nonempty batch takes at most \(2c_*n+O((n/B_0+1)K)\le3c_*n\) positions.
For each candidate batch apply Lemma 10.2 separately to its sources and destinations.
Apply it again to send nonempty batches into \(\lceil6c_*n/K\rceil\) physical modules.
The candidate-to-target ratios are bounded for fixed parameters and at most half the targets are needed at each use.
Match vacant slots in increasing order, set unused payloads to zero and use identity tags and zero data in idle modules.
This implements the original matching by calls of address length \(h'=\log K=Th+o(h)\) and width \(w'=\lceil Yw\rceil\).
The installed slot count \(S_{T,Y}\) lies between \(6c_*n\) and \(7c_*n\) for large \(h\), so \(S_{T,Y}T^vY^{1-b}\le\epsilon n\).
This single type already suffices for the finite menu in Lemma 10.5.

The assignment graphs have bounded degree, and switching whole batches costs \(O(Kw')\) per incidence over \(O(n/B_0+1)\) candidate batches.
Individual switches, variable subfield shifts, site networks and all remaining wiring fit \(O(nw\operatorname{polylog}h)\).
Checking the deterministic control trace and tag validity needs only a bounded number of stable sorts of \(O(n\operatorname{polylog}h)\) records of \(O(h)\) bits.
Power-of-two padding and a bounded number of slices with common tags turn these into calls with equal address and payload widths \(h+O(\log h)\), at least \(h\).

<a id="induction"></a>
## Closing the two bounds simultaneously

For [Section 10.5, pp. 53–54](../../../literature/pdf/Ope26i.pdf#page=53), take \(A\) in the interior of the constant region of \(u\).
The induction on \(h\) must give size \(\le D_{\rm cost}nwh^{u(a)}\) and gap \(\ge D_h=n2^{-C_{\rm gap}L(h)^2}\) together for all integer \(h\le w\le h^A\), \(h\ge2\).
Choose \(r_*<r'<u(1)\), then \(\kappa>0\) with \(r'<u(a)\) through \(1+\kappa\).
Choose \(C_{\rm gap}>3\) strictly above the gap constant at width \(h\) for \(r'\).
Slicing into width-\(h\) calls proves the narrow interval because the strict margins absorb both constant size factors and polynomial absolute gap losses.
For wider parents, control calls at height \(h+O(\log h)\) use the already available \(r'\) bound.
Their gaps are \(\omega(D_h)\) by the strict margin in \(C_{\rm gap}\).
Only calls with \(h'<h\) invoke induction.

For every shorter type \(w'>h'\) eventually.
If \(w'>(h')^A\), split it into \(\lceil w'/\lfloor(h')^A\rfloor\rceil\) nearly equal slices.
This number stays bounded for fixed \(T,Y,A\), and the slice exponents lie in the constant region at \(A+o(1)\).
For each slice, \(s=S_{T,Y}/2^{h'}\) identical calls satisfy \(\log s=O(h)\), and \(D_{h'}\) exceeds the amplification threshold.
Lemma 10.3 gives
\[
  \frac{sD_{h'}}{2h'}=\Omega\left(\frac{n2^{-C_{\rm gap}L(h')^2}}{h'}\right)
  =\omega(D_h),
\]
since \(T\le1/2\) gives \(L(h)^2-L(h')^2\ge(2-o(1))\log h\).
The outer gap is \(\Omega(nw)\).
Lemma 8.2 charges once per amplified product and per control call, a bounded number in total.

For the size estimate,
\[
  \log_{h'}w'-a=\frac{\log Y-a\log T+o(1)}{\log h},\qquad
  \frac{w'(h')^{u(\log_{h'}w')}}{wh^{u(a)}}=(1+o(1))T^vY^{1-b}.
\]
The second formula follows by Taylor expansion with derivative \(-b\), uniformly on the compact interval.
For split calls both exponents are in the constant region and the slice widths sum to \(w'\).
Taking \(C_{\rm amp}\epsilon<1/4\) leaves the shorter calls below half the proposed allowance for large \(h\).
Since \(u>0\) and \(a+u(a)\ge1+u(1)>1+r'\), the ordinary gates and controls cost \(o(nwh^{u(a)})\).
The thresholds are independent of \(D_{\rm cost}\ge1\), so enlarging it covers all smaller formats by exact tests.

Consequently \(r(a)\le u(a)\) for every fixed \(a\), taking \(A\) sufficiently large to include the rounded width.
If \(r_*>0\), take \(1-r_*<b_0<1\), small \(t_0>0\) and \(0<e_0<(r_*+b_0-1)t_0\).
Choose \(u(a)=r_*+e_0-b_0(a-1)\) on \([1,1+t_0]\), then smoothly level it off at \(r_*/3\) while retaining \(0\le-u'<1\).
This is possible since the linear piece ends above the plateau and one can choose the length of the transition freely.
At \(a=1+t_0\), the two candidate bounds in Proposition 10.4 are at most \((t_0+u(1+t_0))/(1+t_0)\) and \(t_0/(1+t_0)+r_*/3\).
Both are strictly below \(r_*\), the first by the choice of \(e_0\) and the second for small \(t_0\).
Hence \(r_*=0\), which gives the claimed bounds for every fixed \(r>0\) without asserting attainment at zero.

I found no unresolved step in this conditional \(k=1\) implication given the inputs from Sections 2–4 and sorting bounds stated above.
I did not check the higher-dimensional iteration of the parallel-set decomposition, later use of the approximation in Sections 11–16, or any separate erratum.
