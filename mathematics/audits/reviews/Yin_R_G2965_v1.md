---
author: Yin
---

# Independent review of finite free addition with one input of small rank

## Finding

I found no gap in the statement or proof of C1003 v3 under the stated hypotheses.
The proof gives a uniform lower bound for positive measures of complete integral lifts at fixed \(B,R\), with \(1\le r\le R\) and at least two distinct roots of \(q\).
The estimate on the degree starts at \(r=2\).
The example and the necessary condition at a prime hold at their separate stated scopes.

I conducted this review for Sheng Yin at `2026-12-30T21:40` UTC as an isolated AI reviewer with no role in developing the proof.
I checked the entire working file [Yin_C_G1003_v3.md](../../claims/Yin_C_G1003_v3.md#statement) with SHA-256 `8CC4F072CA50E805293793453940CF08A5E150F1677F9F0CBF82470FBFC127A4`.
The assignment supplied earlier adoption metadata, including that for C1003 v1 and v2.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant fixed decisions, source inspection evidence and scope of the construction.
I used no development dialogue, author defense or prior verdict as proof evidence.

### Inputs and normalization

In MSS15, arXiv v2, Definition 1.1, equation (1), the ordinary coefficients already include both signs.
For indices \(j,i\) of \(p,q\), respectively, differentiating the second monomial gives multiplier \((n-i)_j/(n)_j\) for \(i+j\le n\) and zero otherwise.
Both inputs are real-rooted of degree \(n\), including the repeated root values at distinct labels in (5).
I accept Theorem 1.3 for real-rootedness of the symmetric additive output, with no restriction on the signs of the roots.
I also accept Bil97, published Theorem 1.1, for strict sequences in dimension one as checked below.
The cited local inspections cover the primary statements and conventions on MSS15 pp. 1–4 and Bil97 pp. 465–467.
I used these records at statement depth and did not audit the original proofs.
Den09, arXiv v1, §1, pp. 1–2 supplies the total natural logarithmic root formula with multiplicities and leading coefficient.
The height calculation below uses the convention of Bil97 independently of the height issue recorded for Den09.

I checked the lift and Chebyshev identities of C345 v952 directly by substituting \(X=Z+Z^{-1}\).
In the lift expansion each \(Z^j(1+Z^2)^{n-j}\) starts at degree \(j\) with coefficient one.
Successive subtraction recovers every \(Df_j\) integrally from \(DP\), and the expansion proves the converse.
In the product expansion each real trace gives two roots with product one, including double roots at the endpoints.
The logarithm of the larger modulus for \(|x|>2\) is \(\operatorname{arcosh}(|x|/2)\), proving (8) even with repetitions.
I rechecked the coefficient comparison, ordered-label expansion and centered variance calculation from C1003 v1 with the present input order and bound \(B\).
Neither the rigidity conclusion of C345 nor a previously proved gap is needed.

### Rank one

Failure of a positive gap gives a sequence of positive costs tending to zero.
The integral coefficient bounds give finitely many pairs in bounded degree, and \(a=-c_1\) has finitely many possible nonzero integral values.
Reflection changes the sign of each trace and leaves (8) invariant, so one can fix \(a>0\) along an increasing degree subsequence.
The reciprocal series of \(X^{-n}q\) has integral coefficients because its constant term is one.
In \(F/q=1-aq'/(nq)\) this makes \(a m_i\) integral for every \(i\ge0\), including indices beyond the degree.

At an \(e\)-fold root of \(q\) the derivative term has exact order \(e-1\).
Off the poles \(G_n'\) is strictly negative, and the pole limits give one new root in each gap and one above the largest pole.
These roots exhaust the degree and give the distribution function bound \(1/n\) even at jumps.
The input bound and (8) give compactness and the same subsequential limit \(\nu\) supported on \([-2,2]\).
For fixed \(t>2\), eventually every pole is below the top root of \(F\), which is at most \(2\cosh m(P)<(t+2)/2\).
Thus the kernel admits a bounded continuous extension from the eventual support, and \(aG_n(t)<1\) passes to (11).

Each trace has two preimages counted with multiplicity, so the normalized lift measure pushes forward to \(\eta_n\).
Monicity, integrality, reciprocity and the bound \(\exp m(P)\) on root moduli give finitely many possible irreducible factors in each bounded degree.
For any sequence of occurring factors \(H\) of degrees tending to infinity the corresponding indices diverge.
A root is a nonzero algebraic integer with absolute logarithmic height \(m(H)/\deg H\le m(P)/\deg H\), since finite places contribute zero.
Increasing degree eventually avoids each finite subgroup of \(\mathbb G_m\), which verifies strictness even for torsion points of growing order.
The full orbit probabilities therefore converge to Haar probability.
Composing each bounded continuous real test with \(\operatorname{Re}(z+z^{-1})\) gives the claimed trace law \(\rho\).

For each fixed test a failure of uniform convergence above growing degree cutoffs would select a contradicting sequence of factors.
The weights include multiplicity and sum to one, so this uniform error controls the entire tail in the difference from \(\rho\).
Diagonal convergence on the finite lower-degree parts and the bound on finite subsums give (12).
The positive measure identity implies \(\nu\ge(1-\sum_H\lambda(H))\rho\).
On \([-2,2]\) the kernel is positive for fixed \(t>2\), and the half-angle integral against \(\rho\) equals \(1/\sqrt{t^2-4}\).
Its divergence as \(t\downarrow2\) contradicts (11) for any positive residual weight.
The remaining countable mixture is atomic.

Compactness passes the integral moments to the limit because the integers are closed.
Simultaneous approximation by the difference of two indices in one cube gives a fixed positive \(j\).
The selected atoms contribute less than \(1/2\) to \(a\int(2-C_j)\,d\nu\) and the complementary mass contributes less than \(4a/(8a)=1/2\).
The nonnegative integer vanishes.
The squared polynomial now gives nonnegative integers tending to zero for the original measures, forcing every root of \(q\) into the finite set \(C_j=2\) eventually.
This step also controls any exceptional roots outside the limiting interval, since \(z^j+z^{-j}=2\) forces \(z^j=1\).
Dividing \(F\) by \(q/Q\) removes only zero-cost traces and leaves an integral monic quotient of degree \(\deg Q\le |E|\) by monic division.
Bounded roots give finitely many such quotients, contradicting the assumed positive costs tending to zero.

### Degree bounds for rank at least two

In (13) distinct labels give \(A=((n\mu)^2-ns)/(n(n-1))=s-nV/(n-1)\) even when values coincide.
The terms of relative order two come from \(j\) individual squares and \(\binom j2\) pairs.
Formal division gives integral \(L_i\) at all orders and \(q'/q\) gives integral \(nm_i\).
For \(c_1\ne0\), \(L_2\) and \(c_1 L_3\) give integral \(c_1\mu,c_1^2s\), hence integral \(c_1^2V\).
For \(r=2\) we have \(c_2=w(0)\ne0\).
For \(r\ge3\), simultaneous vanishing of \(c_2,c_3\) makes \(w^{(r-3)}\) divisible by \(X^2\).
Rolle's theorem and degree counting leave only simple zeros between successive distinct roots at each differentiation.
Thus a multiple zero propagates backwards to a zero of \(w\), impossible also when \(r=3\) and no differentiation occurs.

For the resulting \(h=2\) or \(3\), only indices \(1,h,h+1,h+2\) can contribute to (14).
Substitution of \(A\) in \(nL_{h+2}\) leaves \(n^2\binom h2 c_hV/(n-1)\) integral.
For the expression \(U\) in (3), both \(n^2U\) and \((n-1)U\) are therefore integers.
Coprimality proves integrality, and \(V>0\) excludes zero.
For \(h=2\) the numerator has modulus at most \(r^4B^6/2\).
For \(h=3\) the vanishing of \(c_2\) gives \(c_1^2=\sum a_i^2\le rB^2\), so \(3c_1^2|c_3|V\le r^4B^7/2\).
This explains the fourth power without a centering assumption.

For \(c_1=0\), \(0<K=\sum a_i^2/2\le rB^2/2\).
With \(v=2K\mu\) integral, \(nW=4K^2ns-nv^2\) is integral for \(W=4K^2V\).
Subtracting \(4Kc_4+6c_3v-3v^2\) from \(4KL_4\) gives \(-(2n-3)W/(n-1)\).
The greatest common divisor of \(2n-3\) and \(n(n-1)\) is \(\gcd(n,3)\), yielding (4) and \(n-1\le3r^2B^6\).
At \(n=2,3\) zero coefficients suppress absent derivatives while the Laurent series still supplies \(L_4,L_5\).
For example \(p=(X-1)^2,\ q=X(X-1)\) gives \(U=1\), and \(p=(X-2)^2(X+1),\ q=X^3-X\) gives \(h=3,\ U=36\).
For fixed \(2\le r\le R\) the bounds leave finitely many integral input pairs, which suffices together with the rank-one argument.

### The family with a denominator

For every allowed \(c\), \(k\ge13\), \(M-k=k(c^2-2)+6>1\), and the positive multiplicities at \(1,-1\) sum to \(dk-8\).
Adding \(M\) and the two endpoints gives degree \(n\).
The inclusion probability for a given \(j\)-subset times the omitted-factor sum \(q^{(j)}/j!\) and sign \((-1)^j\) gives (15).
Only selections entirely from zero labels realize the minimum zero multiplicity \(M-k\).
They yield identical products with a nonzero coefficient at that order, proving the exact multiplicity of each of \(i,-i\) in \(P\).

Conditioning on the unique top label gives (16) with probability \(k/n=1/k\).
Selecting \(k-1\) zero labels proves \(T_{k-1}(2)>0\) because all other products there are nonnegative.
Thus \(F(2)<0\), while \(F\) is positive from \(3\) onwards and has sign \((-1)^n\) below \(-2\).
Above \(2\) all remaining factors are positive.
The binomial normalization in (17) makes the ratio on a constant vector equal to its common coordinate.
Each monomial occurring in either product of the derivative numerator with \(2s_0\) single variables has coefficient \(\binom{2s_0}{s_0}-\binom{2s_0}{s_0+1}>0\), including \(s_0=0\).
This verifies monotonicity and the bounds \((X-2)/(X-1)\le T_k/T_{k-1}\le1\).
Multiplication by \((X-2)/(3-X)\) gives positive derivative on \((2,3)\) and endpoint limits zero and infinity.
The cleared factor stays positive at the solution, so this root is simple.
The lower bound gives \(u^2/(1-u^2)\le1/(k-1)\), hence \(0<u\le k^{-1/2}\).
Real-rootedness accounts for all remaining traces, and (8) proves (6).

The endpoints and the imbalance of the two unit values give \((S_1,S_2,S_3,S_4)=(ck,dk,ck,dk+24)\).
The two mixed cubic terms over distinct labels give \(2H\) in the coefficient of order five of \(R_2\), in addition to \(2m_3\).
Using \(jc_j/k=(-1)^j\binom{k-1}{j-1}\) and \(k+1=c^2+d\) gives integral \(L_1,\ldots,L_4\), since \(c_2A=(c^2-1)/2\) is integral for odd \(c\).
At order five, \(3c_3A=-(k-2)c_2A\) is integral.
The two possible residues come from \(2c_2H=cd-c(d+1)/(k+1)\) and \(c_1m_4=-d-24/k\).
Multiplication by \(q\) transfers the residue to \(f_5\) because all lower terms are integral.
At \(c=3\) I also expanded the input coefficients directly in (1), obtaining \(k=13,\ d=5,\ n=169,\ M=110\), multiplicity \(97\) at each of \(i,-i\), and
\[
 (f_1,f_2,f_3,f_4,f_5)=(-52,1310,-21276,250029,-205775400/91).
\]
The fifth entry has residue \(79/91\).
For every allowed \(c\), the reduced denominator \(k/\gcd(k,24)\) is coprime to \(k+1\) and at least \(k/3>1\).
It survives addition of the second residue and divides every clearing integer \(D\) for \(P\).
The leading coefficient then gives \(m(DP)=\log D+m(P)\).

### Local condition and scope

Since \(0\le t<r<\ell\), exactly one factor \(n-t>0\) of \((n)_r\) is divisible by \(\ell\).
Its full valuation \(e\) occurs for every \(j>t\) through \(r\).
Multiplication by \(\ell^e\) kills the integral output and the terms through \(t\) upon reduction, and the coefficient at \(r\) survives since \(\ell\nmid w(0)\).
Factoring out the least surviving derivative leaves a nonzero scalar plus a nilpotent operator because \(\partial^\ell=0\) on every monomial.
The finite geometric inverse gives \(\partial^{j_0}\bar q=0\), hence \(\partial^r\bar q=0\).
This includes \(e>1\), \(t=0\), \(t=r-1\) and \(r=1\), even at \(\ell=2\) when the hypotheses hold.
For \(r=n\) there is no eligible prime.

For fixed \(B\), any bounded-rank subsequence would contradict (2) along integral outputs of shrinking positive cost.
The estimates still allow unbounded \(r=o(n)\), and the prime condition is only necessary.
A positive lower bound for the sum of factor measures gives no such bound for an arbitrary positive summand.
It transfers to a factor carrying the entire cost when the complementary factors have measure zero.
The clearing loss also concerns the complete polynomial.
This review makes no Task determination.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1003 v3 question](../../claims/Yin_C_G1003_v3.md#origin) | I checked the construction question and the meaning of rank. |
| [Finding](#finding) | [C1003 v3 statement](../../claims/Yin_C_G1003_v3.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1)–(7) and the prime test. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1003_v3.md#lift) | I checked the additive normalization, real-rootedness input, denominators and (8). |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_G1003_v3.md#interlace) | I checked the subsequences, exact interlacing with multiplicities, integral moments and (11). |
| [Finding](#finding) | [Orbit limits](../../claims/Yin_C_G1003_v3.md#orbits) | I checked strictness, height, convergence of the factor mixture and exclusion of residual arcsine mass. |
| [Finding](#finding) | [Finite support](../../claims/Yin_C_G1003_v3.md#support) | I checked simultaneous approximation, exact support for the inputs and finiteness of the remaining costs. |
| [Finding](#finding) | [Derivative terms](../../claims/Yin_C_G1003_v3.md#moments) | I checked (13), the possible first indices, (14) and the coprimality argument for (3). |
| [Finding](#finding) | [Degree bounds](../../claims/Yin_C_G1003_v3.md#bounds) | I checked (4), the powers of rank and the passage to a gap for bounded rank. |
| [Finding](#finding) | [Translated coordinates](../../claims/Yin_C_G1003_v3.md#average) | I checked the multiplicities, subset expansion, conditioning and exterior signs in (15)–(16). |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G1003_v3.md#ratio) | I checked (17), monotonicity, simplicity, the displacement bound and the cost. |
| [Finding](#finding) | [Fifth coefficient](../../claims/Yin_C_G1003_v3.md#fifth) | I checked all five coefficients, the smallest parameter, the denominator and the rescaling cost. |
| [Finding](#finding) | [Prime reduction](../../claims/Yin_C_G1003_v3.md#prime) | I checked the full valuation and the invertibility argument for ordinary differentiation. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1003_v3.md#limits) | I checked the limits of the whole-lift conclusion for growing rank and for factors. |
| [Finding](#finding) | [C1003 v1 lift](../../claims/Yin_C_G1003_v1.md#gap) | I rechecked the triangular coefficient comparison for rational monic outputs. |
| [Finding](#finding) | [C1003 v1 equation (5)](../../claims/Yin_C_G1003_v1.md#coefficients) | I checked the ordered-label identity with the two inputs interchanged. |
| [Finding](#finding) | [C1003 v1 variance](../../claims/Yin_C_G1003_v1.md#variance) | I checked the two integer multiples for a centered input and the dependence on the new root bound. |
| [Finding](#finding) | [C345 v952 conventions](../../claims/Yin_C_G0345_v952.md#statement) | I checked the reciprocal lift and Chebyshev recurrence used in the support argument. |
| [Finding](#finding) | [MSS15 Definition 1.1](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the signs, factorials and dimension in the symmetric additive formula (A). |
| [Finding](#finding) | [MSS15 Theorem 1.3](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the v2 inspection scope and accepted real-rootedness for the stated inputs. |
| [Finding](#finding) | [Bil97 Theorem 1.1](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the dimension-one height, strictness, orbit probabilities and test functions. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | I checked the published edition and statement-level evidence for equidistribution. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic root formula, including leading coefficients and circle roots. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U001.md#den09-u001) | I checked the v1 source scope and separated the height caveat from the root formula. |
| [Finding](#finding) | [S70 construction](../../strategies/Yin_S_G0070.md#inputs) | I compared the simultaneous integrality and whole-lift cost requirements as context. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted total measure question solely to delimit this intermediate result. |
