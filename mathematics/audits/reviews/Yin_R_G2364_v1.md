---
author: Yin
---
# Independent review of the primitive span bound for four powers of a strict record

## Finding

I found no mathematical gap in (1)–(3) or the further assertions on rational maps in [C901 v619](../../claims/Yin_C_G0901_v619.md#statement) for each fixed $0<\eta<32^{-18}$.
The hypotheses of (4) hold in the original root field, and C901 v618 supplies exactly (4).
The conclusion imposes no upper bound on the rational coefficient height or the common dilation.

I completed this intermediate review at 2026-12-27T19:15 UTC for Sheng Yin, the record author under the key Yin.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0901_v619.md` at SHA-256 `91CF506F8D23E4C2D767A210B64EED0F3082E340E6A306D9AC6CF2450663B4AB`.
I first read the candidate and the relevant mathematical bodies with assessment histories withheld.
The source passages included inspection notes and U001's conclusion about ND26 §2.
I formed my initial findings on v619 before consulting project decisions or R findings and then checked the applicable evidence at the interfaces below.
I used no development dialogue or author defense.

### Records and the two choices of sublist

I used natural logarithms, the leading coefficient and all roots with multiplicity, so $h(\alpha)=\mu/d$ for an irreducible monic record.
At bounded degree the coefficient bounds for $m(P)\le\log 2$ give finiteness.
Along a hypothetical failure with $\mu\to0$, we therefore have $d\to\infty$.
Strict decrease rules out a zero root and a factorization into lower degrees by additivity and nonnegativity.
The nonzero constant coefficient has modulus at most $e^\mu<2$, and the root is nontorsion.
Smyth's strict threshold gives reciprocity on this tail.
For $E=\mathbb Q(\alpha^m)$ with any nonzero signed $m$, the extensions of one embedding of $E$ give equal moduli of $\alpha$.
Consequently the sum of the positive parts of their logarithms equals the positive part of the logarithm of the modulus of the relative norm $\zeta$ at that embedding.
The minimal polynomial of $\zeta$ has total measure $\mu/[E:\mathbb Q(\zeta)]$, positive and at most $\mu$.
A proper $E$ would violate the strict decrease even at equality.
This proves degree preservation simultaneously for all nonzero powers, without any restriction on $g\mu$.

For (1) one can choose new primitive coefficients on a minimally linearly dependent sublist.
Every difference in the sublist is divisible by the original gcd and its span cannot increase.
Thus the new primitive span is still at most $d^{1+\eta}$.
After translation and division of exponents by the new gcd $g$, the evaluated powers of $\beta=\alpha^g$ differ from the chosen powers of $\alpha$ by a common nonzero factor.
We have $K=\mathbb Q(\beta)=\mathbb Q(\alpha)$ and $h(\beta)=g\mu/d$, and divisibility by the minimal polynomial gives $d\le W$.
A second independent relation would eliminate a label.
The vector obtained by multiplying each coefficient by its exponent is independent of the chosen vector since the exponents are distinct and all coefficients are nonzero.
Hence $\beta f'(\beta)\ne0$, and no proper nonempty subsum vanishes.
The later argument for (2) requires the original coefficients.

### From the intersection to the signed graph

Two terms would give a rational nonzero power of degree $d$.
For three or four terms, one nonconstant coordinate already distinguishes all $d$ conjugates of the tuple.
Reciprocity puts them on the linear equation and its inverse.
Both are geometrically irreducible in the torus, and translation of a simplex of dimension at least two cannot identify it with its negative.
For a proper section of an integral projective component the difference of Hilbert polynomials gives degree at most the old degree times the cutting degree, counting reduced components and discarding the boundary.
Thus three terms give $d\le2$ for arbitrary exponents.
Four give curves of total degree at most three.

The kernel lattice of a primitive column $z$ has covolume $\lVert z\rVert_2$ by completing a basis with a column pairing to one.
Reduction against a shortest vector gives an angle with sine at least $\sqrt3/2$, hence the claimed product of lengths.
For $z=m$ the two character equations cut out precisely the image of $T\mapsto T^m$ by this completion.
A curve lying in both would force $f$ to vanish identically.
Choosing a proper cut on each curve gives $d\le3\sqrt3\lVert c_2\rVert_2$ and $\lVert c_1\rVert_2\le6\lVert m\rVert_2/d$.
The shortest vector is primitive in the ambient lattice.
Repeating the basis construction orthogonally to it gives $m=Vw$ with integral $w$ and entries of $V$ bounded by $12d^\eta$, since every nonzero integral vector has length at least one.

Pairing with $w$ keeps the four terms distinct and the two independent columns give full affine rank.
After a monomial shift of $J$, each coset part of $D$ for the support difference lattice of $J$ is a multiple of $J$.
Two nonempty parts would contradict the subsum condition, so $J$ has rank two.
Each coordinate width is at most $24d^\eta$ by additivity, giving total degree at most $48d^\eta$ after translation for each of $J,J^\iota$.
A shared geometric factor would give a common rational divisor by multiplying its distinct normalized conjugates.
Coordinate factors disappear on translating the minima to zero.
If the rational factors were nonassociate, the $d$ conjugates of $\beta^w$ on both would give $d\le48^2d^{2\eta}$, impossible since $2\eta<1$.
Here $w\ne0$ and inversion preserves the orbit.

The resulting centrally symmetric polygon of $J$ has at least two opposite pairs of edge normals.
Every exposed edge contributes a parallel edge with the same outward normal in the Minkowski sum since the maximal forms multiply without cancellation.
The four available support points of $D$ must therefore be the vertices of a parallelogram.
Its unique extrema under pairing with $w$ are opposite.
Their sum gives $W=u+v$ with $0<u<v$ and $\gcd(u,v)=1$.

Reversal preserves the ordered support as a set and acts on its one-dimensional relation space by $\epsilon=\pm1$.
Making the leading coefficient positive gives outer coefficients $q,\epsilon q$ and inner coefficients $-\sigma p,-\epsilon\sigma p$ in descending order, with $\gcd(p,q)=1$.
When $p=q$, the graph factors as $q(X-\sigma)(Y-\epsilon\sigma)$ and all specialized roots are torsion.
Otherwise the two linear forms have no common zero.
At an exterior conjugate the identity $|B|^2-|A|^2=(p^2-q^2)(|x|^2-1)$ forces $p>q$ for both choices of each sign.

### Sizes and the divisor input

I used C944 v4 (2) with $s=4$ on the primitive $f(T^g)$ at the original $\alpha$.
This gives $L=\log p\ge(c_4/6)\log d$ eventually.
I checked the two rational substitutions behind this use.
In v4 (11) the simplex in v1 has maximum norm within a fixed factor of the Euclidean size, primitive direction, distinct exponents, a simple root and no vanishing proper subsum.
The coefficient length is $N^{o(1)}$ and the required degree lower bound follows from $N\le d\log^4(3N)$ in that substitution.
In v4 (12) one takes $(G,G_0,L,N)=(J,J_0,L_x,N_4)$ over the rationals in v2 with all the specified cover irreducibilities.
The monic irreducible divisor is squarefree with nonzero constant term and its finite Gauss norms are one, so the discriminant there is $\log|\operatorname{disc}P|$.
The small coefficient hypothesis in these substitutions belongs to the contradiction inside v4.
The resulting bound of v4 requires only a fixed upper bound on the number of terms.

In C901 v409 the exponents are $gu,gv$ and the nontorsion unit factor is $P$.
Its lower bound $\mu\ge(\log 2)/(24(1+k))$ forces $k=v/u\to\infty$.
The projective ratio giving $p/q$ up to sign costs at most $(u+v)h(\beta)+\log 2$, and the linear forms giving $\beta^v$ cost at most $uh(\beta)+\log(p+q)$.
As $p+q<2p$ and $L\to\infty$, these bounds squeeze $(u+v)h(\beta)/L$ to one even for $q=1$ or $q/p\to1$.
Thus $vh(\beta)\sim L$ and $uh(\beta)=o(L)$.
Vou96 gives $\mu>2/\log^3(3d)$ for $\alpha$, hence $N/d\ll L\log^3(3d)$.
Together with $d/2\le v\le N\le d^{1+\eta}$ this gives $\log N=O(L)$ and $\log(2+N/d)=o(L)$ without an upper bound on $L$.

Substitution into the derivatives gives $\theta_XF=\epsilon\Delta x/A(x)$ and $\theta_YF=-\epsilon B(x)$ since $qB+\sigma pA=-\Delta$.
Thus $R$ is a nonzero algebraic integer and its image is $\epsilon Q(x)/A(x)$ with $Q(X)=u\Delta X-vA(X)B(X)$.
At finite places $y$ is a unit, so $A(x)$ and $B(x)$ have equal order $a_w$ in the normalization $v_\ell(\ell)=1$.
The two identities involving $x^2-1$ bound $a_w$ by $v_\ell(x^2-1)$ since one of $p,q$ is a unit.
The full weighted average costs at most $h(\beta^{2u}-1)\le2uh(\beta)+\log2=o(L)$.

For $\ell\mid C$ dividing $p$, divisibility of $v$ by $\ell$ would leave $uq^2$ nonzero modulo $\ell$ in the middle coefficient up to sign.
Thus $v$ is a unit and reduction modulo $\ell^{v_\ell(p)}$ gives $m_\ell=\min(v_\ell(p),v_\ell(v+u))$.
The analogous unit test for $\ell\mid q$ leaves $-up^2$ and gives $m_\ell=\min(v_\ell(q),v_\ell(v-u))$.
Equation (5) gives the signed congruences for $\gamma^{v+u}$ and $\gamma^{v-u}$ respectively, in the latter case after division by $\sigma p\gamma^u$.
Multiplication by the other signed factor yields at least the required order, including at two.
For $\ell\nmid pq$, we have $\ell\mid v$ and $\ell\nmid u$, so $v(p^2+q^2)-u\Delta$ gives $m_\ell=\min(v_\ell(v),v_\ell(\Delta))$.
Here $y^2-1=\Delta(x^2-1)/A(x)^2$ gives order at least $v_\ell(\Delta)-a_w$.
All three cases give $m_\ell\le v_\ell(n_\ell)$, $n_\ell h(\beta)=O(L)$ and $C\mid v(v-u)(v+u)$, hence $\log C=O(L)$.

I checked the uniformity of C901 v618 (2) at these parameters.
Its local unit is $\gamma^{2n_\ell/\ell^{m_\ell}}$, and each group of $ef$ embeddings contributes $f$ times the integral different exponent.
The odd prime extraction uses $1-c>1/2$ even at three, and the dyadic extraction discards at most $a_w+3$ levels with an additional loss at most one.
In the odd case of v618 with residual root of unity $\xi$ of order $\ell^j>1$, the derivative of the integral representative of $\xi-1$ has valuation $\partial_F-j+1/(\ell-1)<\partial_F$.
Changing representatives preserves this valuation modulo the different, so the approximation by an $\ell$th power recovers the additional level up to the stated losses.
For trivial residual order at an odd prime with at least one retained level, the last term contributes at least $1/e$ and the different supplies $1-1/e$.
The normalized different has coefficient one.
For $Y=L/\sqrt{\log L}$ the small prime powers cost $O(Y)$ by the dyadic binomial coefficient bound.
Beyond the first remaining level $h_0$, the binomial valuation inequality telescopes, so the entire remaining sum at each embedding is at most twice the order at $h_0$.
The single nonzero norm then costs $O(1+L/Y)$ per prime after averaging and including $\log\ell$.
There are $O(L/\log L)$ primes by the factorial bound, giving $o(L)$ in total without a bound on the largest multiplicity.
This proves applicability of (4), also when $C=1$.

### Critical points and the range of the exponent

The integral complement has determinant one with $\mathbf u$ and can be reduced to $|c'|\le1/2$.
The inverse rows $(b_2,-b_1),(-v,u)$ give exactly (12).
At each root of $Q$, the identity $vA(\xi)B(\xi)=u\Delta\xi\ne0$ gives a unique point, and the determinant gives $D_r=-\epsilon B(\xi)/u\ne0$.
The first four binomial coefficient rows have determinant equal to the nonzero Vandermonde divided by $\prod_{i=0}^3i!$.
The first two evaluations vanish, so $j_r$ is two or three and $\lambda_r\ne0$ even for a repeated quadratic root.
If $S_r=1$ this gives a multiple root $T_r$ distinct from all the simple conjugates under study.

The sum of absolute coefficients of $Q$ is at most $4vp^2$.
Primitive divisibility and the one-variable measure formula bound $h(\xi)$ by its logarithm.
In the irreducible case scaling by the leading coefficient of $Q=aX^2+bX+c$ gives the integral generator $a\xi$ with polynomial discriminant $b^2-4ac$, whose absolute value bounds the absolute field discriminant.
The rational case costs zero in logarithms.
The graph formula, $D_r$ and the binomial coefficients of order at most three therefore give heights $O(L)$ for $\psi,D_r,\lambda_r$.
Thus $h(S_r)\ll vL$ while the support of its nonunit primes gives $\rho_{M_r}(S_r)\ll L$.

For $S_r\ne1$, the product formula for $S_r-1$ and subtraction of one copy per zero prime give (14) with the full complex embedding count.
I checked ND26 Theorem 2.1 with the integer $U=\lceil(1+v/d)\log d\rceil$ and the field $M_r$ of degree at most two.
The three costs are bounded by constant multiples of $dL/\log d$, $U^3L$ and $U^{C_{\ast}}(1+L)$.
Since $U^{C_{\ast}}\ll d^{\eta C_{\ast}}(\log d)^{C_{\ast}}=o(d)$ and $C_{\ast}>3$, their sum over at most two points is $o(dL)$.
This needs strict $\eta C_{\ast}<1$ and gives no endpoint assertion.
The exclusion of primes above $6Cpq$, ramified primes and nonunits among $\xi,\psi,D_r,\lambda_r$ costs $O(L)$ in unnormalized log norms by (13) and the primewise different bound.

### Finite contacts and disjoint discriminant terms

The Gauss norm of $Q/C$ is one.
In the linear factorization each negative root valuation cancels its contribution to the evaluation at a unit $x$.
This gives (17) with the subtraction of $a_w$ and with multiplicity.
Write $a=a_w$.
For $t=v_\ell(x-\xi)>4a$, the critical point has unit coordinates, and the two linear forms at $\xi$ retain order $a$.
The ratios for the second coordinate and both inverse characters are congruent to one to order at least $t-a$, since inversion and integral powers preserve this congruence.
In particular $0\le v_\ell(D_r)=a-v_\ell(u)\le a$, where the lower bound follows from the integral direction at unit coordinates.
For $S_r\ne1$, the binomial series along $\mathbf b$ is integral even at negative exponents.
At $Z=S_r^{-1}-1$ the linear term has strictly lower valuation than every higher term since $v_\ell(Z)>a$.
This gives (19) and excludes $T_r=\gamma$.
For $S_r=1$ the multiplicity argument gives the exclusion.

At a good simple contact, the constant term of $f(T_r(1+Z))$ has order one in the unramified completion, its leading coefficient is a unit and the reduction has exact order $j=j_r$ by the unit $\lambda_r$.
Hensel lifting separates $Z^j$ from the coprime complementary factor, whose lift is a unit at the displacement.
The first lift is Eisenstein, giving $v_\ell(\gamma/T_r-1)=1/j$ and total ramification of degree $j$ over the unramified completion.
The index of $\mathbb Q_\ell(\gamma)$ divides $j$.
The common residue of $\gamma$ and $T_r$ has a unique lift $\theta$ of the same prime-to-$\ell$ order in both completions.
As $v_\ell(T_r-\theta)\ge1$, the valuation of $\gamma-\theta$ is $1/j$ in the root completion, proving equality of the index with $j$.
Since $\ell>4>j$, only the leading derivative term attains $(j-1)/j$ and all the chain rule factors are units.
Removing the entire derivative once per such pair costs at most $jf_w(j-1)\log\ell/j$ over a prime $w$, the tame different contribution.
Every removed pair lies over $\ell\nmid C$.

For any remaining pair each of at most two terms outside the contacts costs at most $4a$.
A contact costs at most twice the valuation of the displacement, with one further factor of two sufficient for a repeated root.
Within a group for the embedded $r$ the distinct embeddings give distinct $\gamma$ since $\beta$ generates $K$.
Scaling by the unit $T_r$, translating by one and deleting the exact initial power preserve unit Gauss norm, including at primes dividing $pq$.
Factoring the resulting polynomial gives (20) from its nonzero constant coefficient, which is $\lambda_r$ for $S_r=1$.
For a prime of $M_r$ of index $e$ and residue degree $f_0$, the $ef_0$ embeddings multiply an order $b/e$ by at most $ef_0$, giving $b\log\mathrm N\mathfrak p$ after weighting.
This counts one representative per orbit and requires no factor of $d$.
The $D_r,\lambda_r$ costs are $O(L)$, and each remaining positive order $b$ of $S_r-1$ is at most $2(b-1)_+$ plus the bad prime indicator.
Indeed a good order one would have removed the entire pair.
Equations (14)–(16) bound those terms by $o(dL)$, and (10) pays for the noncontacts.
The content costs at most $d\log C$.
This proves the finite half of (9) with only $d(\mathcal D(K)-\mathcal D_C(K))$ from the removed pairs.

### The two complex thresholds

The unit condition gives $\sum_\gamma\big|\log|x|\big|=2duh(\beta)$, and the height of $\beta^{2u}-1$ controls the other negative logarithms.
The graph on the unit circle has one interior zero and no interior pole, so the circle quotient has winding $v-u$.
The lift traverses at least $v-u$ distinct multiples of $2\pi$ on a half-open period, leaving at most $2u$ roots off the circle with multiplicity.
For $k\le\log^6(3d)$ the additional cost is $O(d\log\log(3d))$.
Above this threshold $2u\log k/(dL)\ll\log^3(3d)\log k/k=o(1)$ since $\log k=O(\log d)$.
This proves (21), while $\sum_\gamma\log M_\gamma=dL+dvh(\beta)=(2+o(1))dL$ keeps both main contributions.

Suppose $\Lambda>100E$.
The identity for $A-xB$ gives $m_1\ge e^{-3E}$ and $|\theta_YF|/M_\gamma=m_0$.
If $m_0<e^{-10E}$ then $\min(|y|,|y|^{-1})<e^{-7E}$, so $u/v\ge e^{-E}$ by the off-circle term in $E$.
For $|y|>1$ the normalized $X$ derivative is at least $1-|A|/p-|x/y|\ge1/2$.
For $|y|<1$ it is at least $|x|(1-|y|)\ge e^{-E}/2$.
Subtracting the $Y$ contribution gives $|\tau R|/(vM_\gamma)\ge e^{-4E}$, a contradiction.

Thus both forms have modulus at least $pe^{-10E}$.
The middle coefficient of $Q$ has modulus at least $vp^2/2$ eventually, and every coefficient is bounded by $2vpq\prod_i\max(1,|\xi_i|)$.
Using $|A|M_\gamma=p^2m_1$ gives the normalized product bound $4m_1e^{-\Lambda}$ in the proof of (23).
One root has normalized distance at most $2e^{E-\Lambda/2}<1/2$, hence ordinary distance at most $e^{4E-\Lambda/2}$.
Both form ratios change by at most $e^{14E-\Lambda/2}$ from one.
Taking their quotient yields (24), including $|D_r|\ge pe^{-10E}/(2N)$ from the lower bound on $B$.
Local logarithms cost at most twice the distances, and orthogonal coordinates give $|s|,|w|\le e^{20E-\Lambda/2}$.
The inverse rows give $S_r=e^{Nw}$ and $T_r=\gamma e^{s/N-c'Nw}$ exactly.

The first cutoff costs $o(dL)$ outside $\mathcal A$ by (6) and (21).
Inside, $|s|,|w|\le b_0$ and the possible $w$ for fixed $r$ have spacing $2\pi/N$.
For fixed $r,w$ the four distinct frequencies give a nonzero vector of derivatives of orders zero through three at zero by Vandermonde invertibility.
After normalization the first-order system has maximum row sum at most $3^4$ even when the frequencies approach one another.
Averaging the Taylor series against the corresponding circle character gives a point of the closed unit disc where the normalized function has modulus at least $1/6$.
The matrix exponential bounds its modulus by $\exp(4\cdot3^4)$ on the disc of radius four.
Jensen at radius three about the selected point charges at least $\log(3/2)$ per zero in the unit disc.
The triple determines $\gamma$, giving $O(1+Nb_0)=O(1+d/\log^5(3N))$ embeddings.
This makes the intermediate range up to $200(E+\log(3N))$ cost $o(dL)$ even for unbounded $N/d$.

Above the second cutoff, $6Ne^{20E-\Lambda/2}\le e^{-\Lambda/3}$ bounds $|\lambda|$ and both displacements.
For $S_r\ne1$, the sum of absolute term values at $r$ is bounded by $pe^{20E}$ since $|y|\le e^{12E}$ and (24) controls both ratios.
The frequencies along $\mathbf b$ have modulus at most $2N$.
The exponential remainder relative to $|\lambda D_r|$ is at most $4\exp(1)N^3e^{30E-\Lambda/3}=o(1)$ uniformly.
Using $|S_r-1|\le3|\lambda|/2$ gives (27).
Together with simplicity in the case $S_r=1$, this ensures $Z_\gamma=\gamma/T_r-1\ne0$.
The inequality $\Lambda/12\ge2\log N$ now gives $\Lambda\le4\log(N^{-2}/|Z_\gamma|)$.

For each nonempty group the same center $T_r$ works for all distinct displacements.
At radius $N^{-2}$ the factors from $S_r^{-\mathbf b}$ are bounded since $N|\lambda|=o(1)$, and $(1+Z)^m$ costs at most $\exp(2/N)$ for $0\le m\le u+v$.
The degree at most two controls the individual positive logarithms of the coordinates by (13).
Removing the initial power costs at most $6\log N$ on this circle, so the boundary log supremum is bounded above by $O(L+\log N)$.
The constant term costs at most $\log^-|\lambda_r|$ in negative logarithm for $S_r=1$, and at most $\log 2+\log^-|D_r|+\log^-|S_r-1|$ otherwise.
Jensen applies once per point with a nonzero center value and zero weight for boundary zeros.
Equations (13)–(15) give $\sum_\gamma\Lambda_\gamma=o(dL)$, proving the infinite half of (9).

### Contradiction and rational maps

The two sums in (9) compute the logarithm of the same absolute norm divided by $d$.
The trace determinant on the power basis of $\alpha$ differs from the field discriminant by the square of the index.
Bounding the Vandermonde determinant by the product of the row lengths through orthogonal projection gives $\mathcal D(K)\le\log d+2(1-1/d)\mu$.
Using $\alpha$ here is justified by equality of the fields and avoids replacing $\mu$ by $g\mu$.
Since $v\ge d/2$, the deficit $\log C-\mathcal D_C(K)$ must be at least $2L-o(L)$.
Even before (4), $C\le v^3$ forces $L\asymp\log d$, so (6) gives $v\ll d\log^4(3d)$ and $L\le(3/2+o(1))\log d$.
Equation (4) makes the same deficit at most $o(L)$, which is impossible.
Choosing a sequence of exceptions if no uniform threshold existed proves (1).

For (2) I kept the original primitive coefficients on a minimal nonempty vanishing subsum.
Its gcd is a multiple of the original $g$, so its actual span $W'$ exceeds $gd^{1+\eta}$ by (1).
At a gap $a<b$ after translation, the integral tail evaluated at $\alpha$ is nonzero.
It is bounded by $4H$ at nonexpanding embeddings and by $4H|\alpha'|^{a-b}$ at expanding ones by the equation.
Taking its norm and summing at most three gaps gives $g\mu d^\eta<W'h(\alpha)\le3\log(4H)$.

At equal or opposite exponents the quadratic identities vanish identically because $\alpha^i$ has degree greater than two, giving respectively identity and inversion.
For distinct absolute exponents the four labels $0,i,j,i+j$ are distinct and their extrema differ by $|i|+|j|$ for every sign pair.
Deleting zero coefficients leaves a primitive relation with at least two labels, span at most this difference and gcd divisible by $g_0$.
This proves (3).
The unrestricted two- and three-term exclusions force all four coefficients to occur and give linear minimality.
Translation puts the middle exponents at $|i|,|j|$ up to order, so reversal and the exterior argument give (5) with maximum coefficient $H_M$.
C901 v409 at the actual absolute exponents gives the diverging ratio and $\log H_M\sim(|i|+|j|)\mu/d$.
The row containing a maximum coefficient has circle mean log modulus $\log H_M$ even for a constant row, and both rows are bounded by $2H_M$.
The joint height has the same asymptotic since C944 v4 forces $\log H_M\to\infty$.

For a conjugate image, composing with inversion on either side handles the signs.
Inverting the map if necessary and applying a splitting-field automorphism gives the larger positive input $I$ and smaller positive output exponent $J$ with the same $g_0,H_M$.
The determinant condition gives coprime rows, and a nonzero rational linear denominator cannot vanish at the irrational input.
The pullback of $P_J$ is nonzero, vanishes at $\alpha^I$ and retains divisibility by $P_I$ after removal of content.
The image conclusion of C345 v1005 has no bounded-cost hypothesis.
Its label argument applies at growing full degree, since a torsion quotient of distinct conjugates would give a power collision.
The alternating group on a different label's block still has at least five letters after omitting the input label if present.
Its preimage fixes the input label and a derived subgroup still surjects onto that perfect group while fixing both roots over the input label.
Moving the other label would then move the rational image of a fixed input, an impossibility.
The two classes over the original label are singletons and the only possible images are $\alpha^{\pm J}$.
The preceding bounds therefore transfer, with uniformity again by contradiction along a sequence.

### Evidence and limits

I matched the mathematical bodies of C901 v618, C944 v4, v1 and v2, and C345 v1005 to the candidate digests in R2361, R2356, R2355, R2353 and R2348 respectively by cutting immediately before the blank line preceding each assessment history.
I checked the selected decisions and used the earlier proofs and reviews at their stated interfaces.
In particular R2356 checks the two substitutions, with the underlying estimates covered separately by R2355 and R2353.
The alternating group input to the image assertion retains its earlier proof and review scope.
I found the source evidence sufficient for the mathematical uses here.

I checked the cited pages 6 and 10 of the public Hexagon 2612.05226v1 preprint by Nguyen-Dang against the local statements.
The PDF, ND26 U001, Ser26 U001 and R2334 digests agree with R2337, and ND26 U002 agrees with R2340.
I used the two Witt steps at the recorded transcription of Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, subject to the reported build, export correspondence and external kernel checks.
The reference traversal in J218 supplies no type check.
I did not repeat those checks, prove Witt vanishing or independently re-audit all external proofs.
The cited alternatives for the covering and different estimates suffice without relying on the unchecked sharper covering attribution or the Serre locator in ND26.
The result gives no exclusion for arbitrary primitive span and supplies no reason that every shrinking record admits a relation on at most four powers.
This finding makes no adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0901_v619.md#statement) | I checked all quantifiers, (1)–(3), both height assertions and the conjugate-image extension. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0901_v619.md#origin) | I distinguished the stated factor problem and its two inputs from the research motivation. |
| [Finding](#finding) | [Divisor estimate](../../claims/Yin_C_G0901_v619.md#charge) | I matched (4) to the uniform embedding version of C901 v618 (2). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0901_v619.md#records) | I checked norm descent, minimal linear dependence, simplicity and preservation of the primitive span bound. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0901_v619.md#shape) | I checked both intersection counts, lattice constants, cosets, reciprocity and the projected parallelogram. |
| [Finding](#finding) | [Signed graph](../../claims/Yin_C_G0901_v619.md#graph) | I checked every sign, the ordering of the coefficients and (6) at the original dilation. |
| [Finding](#finding) | [Directional derivative](../../claims/Yin_C_G0901_v619.md#derivative) | I checked (7)–(9), the derivative numerator and the two normalizations. |
| [Finding](#finding) | [Prime divisors](../../claims/Yin_C_G0901_v619.md#divisor) | I checked (10)–(11) and the three high congruences with their errors, including at two. |
| [Finding](#finding) | [Critical points](../../claims/Yin_C_G0901_v619.md#critical) | I checked the inverse characters, nonzero transverse derivative, orders and height bounds. |
| [Finding](#finding) | [Critical values](../../claims/Yin_C_G0901_v619.md#excess) | I checked (14)–(16), the weighted excess, exceptional primes and the strict exponent range. |
| [Finding](#finding) | [Local contacts](../../claims/Yin_C_G0901_v619.md#finite) | I checked the exact Gauss norm formula, displacement bounds and the dominant linear term. |
| [Finding](#finding) | [Good simple contacts](../../claims/Yin_C_G0901_v619.md#simple) | I checked coprime lifting, the root field index, derivative valuation and exclusion of divisor primes. |
| [Finding](#finding) | [Remaining contacts](../../claims/Yin_C_G0901_v619.md#groups) | I checked multiplicity, translation, orbit weights and the summed finite bound. |
| [Finding](#finding) | [Complex normalization](../../claims/Yin_C_G0901_v619.md#normalization) | I checked the two slope ranges, circle count and both main terms in (22). |
| [Finding](#finding) | [Complex proximity](../../claims/Yin_C_G0901_v619.md#proximity) | I checked both modulus cases, normalized quadratic factorization and (23)–(24). |
| [Finding](#finding) | [First threshold](../../claims/Yin_C_G0901_v619.md#count) | I checked the spacing, uniform exponential sum zero count and the dependence on the ratio of size to degree. |
| [Finding](#finding) | [Second threshold](../../claims/Yin_C_G0901_v619.md#jensen) | I checked (26)–(28), the Taylor error and Jensen at the shrinking radius with both center cases. |
| [Finding](#finding) | [Original field](../../claims/Yin_C_G0901_v619.md#conclusion) | I checked the product formula, discriminant deficit, contradiction and the fixed-coefficient subsum for (2). |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0901_v619.md#returns) | I checked all exponent signs, possible zero entries, height asymptotics and the image label after inversion. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0901_v619.md#scope) | I checked what survives before use of (4) and the remaining restrictions on sparse relations. |
| [Finding](#finding) | [C901 v618 statement](../../claims/Yin_C_G0901_v618.md#statement) | I used (2) for the same unit, field, scale and averaged errors in (4). |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the trace dual, normalization and derivative congruence modulo the different. |
| [Finding](#finding) | [C901 v618 derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the extra level obtained from the representative of the cyclotomic uniformizer. |
| [Finding](#finding) | [C901 v618 lifting](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the odd and dyadic losses in the truncated local inequality. |
| [Finding](#finding) | [C901 v618 sum](../../claims/Yin_C_G0901_v618.md#sum) | I checked the split by prime powers, telescoping and one norm per prime. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I used the strict minima in (9), irreducibility, reciprocity and the degree of every nonzero power. |
| [Finding](#finding) | [C345 v1000 cuts](../../claims/Yin_C_G0345_v1000.md#cuts) | I used only the proper projective section bound from the Hilbert polynomial difference. |
| [Finding](#finding) | [C944 v4 component](../../claims/Yin_C_G0944_v4.md#component) | I checked the support coset argument for a rational factor through the point. |
| [Finding](#finding) | [C345 v236 rank](../../claims/Yin_C_G0345_v236.md#rank) | I checked the Newton sum identity and the effect on opposite edge normals. |
| [Finding](#finding) | [C944 v4 statement](../../claims/Yin_C_G0944_v4.md#statement) | I used the second bound of (2) for four terms at the original record. |
| [Finding](#finding) | [C944 v4 inputs](../../claims/Yin_C_G0944_v4.md#inputs) | I checked the identification of both rational arithmetic inputs. |
| [Finding](#finding) | [C944 v4 ramification](../../claims/Yin_C_G0944_v4.md#ramification) | I matched (11) with the simplex, degree and height hypotheses of v1. |
| [Finding](#finding) | [C944 v4 comparison](../../claims/Yin_C_G0944_v4.md#comparison) | I matched (12) with the covers and squarefree divisor in v2. |
| [Finding](#finding) | [C944 v4 powers](../../claims/Yin_C_G0944_v4.md#powers) | I checked where the auxiliary subpower bound and field equality enter the proof of (2). |
| [Finding](#finding) | [C944 v4 application](../../claims/Yin_C_G0944_v4.md#application) | I checked the order discriminant identity and the scope of the final primitive coefficient bound. |
| [Finding](#finding) | [C944 v1 statement](../../claims/Yin_C_G0944_v1.md#statement) | I used the rational simplex estimate at the small coefficient scale internal to v4. |
| [Finding](#finding) | [C944 v2 statement](../../claims/Yin_C_G0944_v2.md#statement) | I checked the rational specialization with the same divisor and every required cover. |
| [Finding](#finding) | [C901 v409 statement](../../claims/Yin_C_G0901_v409.md#statement) | I used (2)–(3) for the unit factor at the original exponents with both signs free. |
| [Finding](#finding) | [C901 v409 gaps](../../claims/Yin_C_G0901_v409.md#gaps) | I checked the coefficient ratio and the lower bound for bounded slope. |
| [Finding](#finding) | [C901 v409 allocation](../../claims/Yin_C_G0901_v409.md#allocation) | I checked the two projective bounds uniformly up to a coefficient ratio tending to one. |
| [Finding](#finding) | [C345 v869 radius](../../claims/Yin_C_G0345_v869.md#radius) | I checked the radial bound at an exterior root used for the slope gap. |
| [Finding](#finding) | [C345 v869 degree](../../claims/Yin_C_G0345_v869.md#degree) | I checked the house bound on the nontorsion unit in that argument. |
| [Finding](#finding) | [C345 v869 count](../../claims/Yin_C_G0345_v869.md#count) | I checked the winding and multiplicity bound on roots off the circle. |
| [Finding](#finding) | [C940 v1 application](../../claims/Yin_C_G0940_v1.md#application) | I checked the role of the closed-disc limit in the earlier sparse input. |
| [Finding](#finding) | [C944 v1 finite](../../claims/Yin_C_G0944_v1.md#finite) | I traced the closed-disc use through v1 and checked the separate calculation by the quadratic in v619. |
| [Finding](#finding) | [C944 v1 tame](../../claims/Yin_C_G0944_v1.md#tame) | I compared the lifted factor, tame index and charge per prime with the present absolute normalization. |
| [Finding](#finding) | [C944 v1 groups](../../claims/Yin_C_G0944_v1.md#groups) | I checked the conversion from valuations to log ideal norms over the critical orbit. |
| [Finding](#finding) | [C944 v1 complex](../../claims/Yin_C_G0944_v1.md#complex) | I compared the local estimate with the direct normalized argument for unrestricted coefficients. |
| [Finding](#finding) | [C944 v1 radii](../../claims/Yin_C_G0944_v1.md#radii) | I checked the zero count for four frequencies without a separation bound. |
| [Finding](#finding) | [C944 v1 jensen](../../claims/Yin_C_G0944_v1.md#jensen) | I checked the grouped Jensen argument with the actual coefficient bound in v619. |
| [Finding](#finding) | [C345 v189 upper](../../claims/Yin_C_G0345_v189.md#upper) | I checked the integral norm at each gap for a subsum with unchanged coefficients. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the jointly primitive coprime normalization and removal of content. |
| [Finding](#finding) | [C345 v1005 statement](../../claims/Yin_C_G0345_v1005.md#statement) | I checked the joint height convention and the image statement for varying exponents. |
| [Finding](#finding) | [C345 v1005 labels](../../claims/Yin_C_G0345_v1005.md#labels) | I checked the power-preserving case of the image conclusion with no cost assumption. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the growing alternating blocks used for the image label at measure ceiling one. |
| [Finding](#finding) | [Smy08 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total natural logarithms, primitive minima and finite and complex weights. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocal threshold for the irreducible algebraic integer. |
| [Finding](#finding) | [Smy08 smy08-house](../literature/Smy08/Yin_U001.md#smy08-house) | I used the recorded Dim19 house bound at statement level in the slope check. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 on the original degree and total measure. |
| [Finding](#finding) | [Hun74 primitive-products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma over the integers for the quadratic and the pullback. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched the public Hexagon version and the printed page numbers. |
| [Finding](#finding) | [ND26 nd26-u001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the exact asymmetric estimate, both prime sums and the field dependence. |
| [Finding](#finding) | [ND26 witt](../literature/ND26/Yin_U001.md#witt) | I identified the two Witt steps used for this estimate. |
| [Finding](#finding) | [ND26 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the parameter range and absorption of the constant term. |
| [Finding](#finding) | [Ser26 parameters](../literature/Ser26/Yin_U001.md#parameters) | I compared the numerical range of the two-step input with the exponent in ND26. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the recorded order of quantifiers for the point and the valuation tests. |
| [Finding](#finding) | [Ser26 verification](../literature/Ser26/Yin_U001.md#verification) | I used the recorded transcription and reported external checks at their stated limits. |
| [Finding](#finding) | [ND26 nd26-u002-different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the bound on ramified primes and the tame equality prime by prime. |
| [Finding](#finding) | [ND26 nd26-u002-base-change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked coprime Hensel lifting, local degrees and the ramification conventions. |
| [Finding](#finding) | [Con26g con26g-u001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the norm of the different and its tame exponent with residue degree weights. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked both uses of centered Jensen including possible boundary zeros. |
| [Finding](#finding) | [ND26 Theorem 2.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | I checked the uniform estimate for every number field, nonzero value different from one and integer parameter at least four. |
| [Finding](#finding) | [ND26 proof](../../literature/pdf/ND26--hexagon-v1.pdf#page=10) | I checked the choice of the absolute exponent and the final parameter dependence. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I used the review of the local inequality and uniform prime sum in C901 v618. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked the scope of the sparse coefficient conclusion and its two input substitutions. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I used the independent coverage of C944 v1 at the rational simplex and its source limits. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I used the reviewed cover implication from C944 v2 with its actual hypotheses. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I checked the earlier closed-disc application including zero local error. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I used the checked deduction of ND26 (2.1) with its stated covering and Witt inputs. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I used the reviewed two-step specialization subject to the reported external checks. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I matched the ND26 U002 digest and checked the scope of the local input bindings. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and norm descent calculation with the reviewed scope. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | I checked coverage of the elementary projective section calculation. |
| [Finding](#finding) | [R562 v1526](Yin_R_G0562_v1526.md#finding) | I checked coverage of the signed estimates for varying coefficients and common dilations. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I checked the scope of the label argument in C345 v1005 for full degrees. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I used the reviewed alternating action at its stated group theoretic inputs. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared only the unrestricted scope of the original question with the four-term conclusion. |
