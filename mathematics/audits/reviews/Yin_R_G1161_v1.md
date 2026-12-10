---
author: Yin
---

# Review of first trace disagreement and the reciprocal long-prefix family

On 2026-12-10T11:41 UTC an agent outside development of \(G0910\), physical version 3, independently reviewed the four fixed sections and their cited mathematical interfaces.
The reviewer knew the separately fixed radial trace interface from earlier work and received no development discussion of version 3.

<a id="finding"></a>
## The integral index factor, cutoff and scope of the examples

The first nonzero trace difference is a multiple of \(r p^{1+v_p(a)}\).
The family in (4) attains a first disagreement within \(p^J\) of half its degree at every prescribed depth, with the measure and angular bounds asserted for fixed \(p,J\).

### Newton identities and the first differing index

For an even-degree self-reciprocal monic input with constant coefficient one, the full root multiset is inverse-stable and has product one.
Both properties persist under all the indicated powers, including repetitions.
Thus \(F,G\) have constant coefficient one and are self-reciprocal, so their first \(d/2\) coefficients after the leading one determine them completely.
An odd-degree self-reciprocal polynomial vanishes at \(-1\) by substitution, so no positive-measure irreducible self-reciprocal minimum is excluded by the even-degree hypothesis.
The monic polynomials \(F,G\) differ since their measures are \(a\,m(P)\) and \(pa\,m(P)\).
There must consequently be a first coefficient mismatch at some \(1\le r\le d/2\).

For \(X^d+\sum_{i=1}^d c_iX^{d-i}\) and power sums \(u_i\), Newton's recurrence through degree \(d\) is \(u_j+\sum_{i=1}^{j-1}c_i u_{j-i}+j c_j=0\).
Induction gives equality of the preceding trace lists and identifies their first difference as \(-r(c_r(G)-c_r(F))\), since \(u_j(G)=t_{pj}\).
The full-list coefficient congruence gives \(p^{1+v_p(a)}\mid c_r(G)-c_r(F)\), with a nonzero quotient.
This proves the extra index factor with its entire prime-to-\(p\) part.

At frequency \(r\), the difference of projected traces has absolute value at most \(4rH\).
Adding the absolute contributions of every exterior occurrence and its conjugate-inverse partner costs at most \(\sum_i[A(pr b_i)+A(rb_i)]\) by the radial identity, including repeated exterior roots.
Dividing by \(r\) and using the nonzero multiple just proved gives the first inequality of (1).
The even series gives \(A(rb_i)\le p^{-2}A(prb_i)\), and \(A(prb_i)\le(b_i/b)A(prb)\) by convexity.
Therefore dividing by \(r\) gives the stated coefficient \(p+p^{-1}\) in front of \(\mu A(prb)/(prb)\).
Since \(A(tx)/t\) is nondecreasing for \(t>0,\ x\ge0\), strict inequality in (2) precludes a first mismatch through \(N\).
Newton's recurrence supplies equality of the corresponding coefficients and reciprocity supplies equality at the other end.
If \(N\ge d/2\), the strict condition itself cannot hold.

### The bounded-window implications

In (1), writing \(x=prb\), the assumptions imply \(\delta L\le(p+p^{-1})v A(x)/x\).
The right side remains bounded on bounded \(x>0\), so \(x\to\infty\).
Then \(A(x)\le e^x\) gives \(x\ge\log L+\log x-O_{p,v,\delta}(1)\), first \(x\ge\log L-O(1)\) and on reinsertion (3).
If \(db\le C\), then \(prb\le pC/2\), and (1) gives \(H\ge L/4-O_{p,v,C}(1)\) directly.
I checked Dimitrov's Theorem 1 at statement scope in the retained edition and its use for a monic irreducible noncyclotomic seed of degree \(d>1\).
The powered logarithmic house is \(b=a\log\operatorname{house}(P)\), so \(db\ge a\log2/4\).
The specific positive-window choice has \(a\asymp_{p,u,v}1/m(P)\asymp_{p,u,v}L\).
Consequently a uniform bound on \(db\) cannot hold along those exponents for vanishing seed measure.
The separate unconditional integral lower bound is \(H\ge\log L-\log2\), with the same logarithmic normalization.

### The polynomial family and preservation of degree

Expanding the model gives the five nonzero terms in degrees \(0,n-M,n,n+M,2n\), with coefficients \(1,-q,-(2+3q),-q,1\).
The assumption \(n>M\) makes the degrees distinct.
The choices \(q=3,7\) ensure \(q\ne p,5\), giving \(\gcd(M,n)=1\) and \(v_q(-5q)=1\).
In characteristic \(q\), \(X^n-1=(X-1)^n\).
Thus \(P_n(X+1)\equiv X^{2n}\pmod q\), with constant term \(P_n(1)=-5q\), proving irreducibility by Eisenstein.

For the claimed extremal root, the ratio \((2+3q+2q\cosh(Mt))/(2\cosh(nt))\) decreases strictly for \(t>0\) because the logarithmic derivative of \(\cosh(Mt)/\cosh(nt)\) is \(M\tanh(Mt)-n\tanh(nt)<0\) and the constant numerator term divided by \(\cosh(nt)\) also decreases.
Both summands tend to zero and the initial value exceeds one.
For a root \(e^{t+i\phi}\), \(t>0\), the left side of the root equation has normalized coordinates \((\cos(n\phi),\sin(n\phi))\).
The squared norm of the \(M\)-term in these coordinates is
\[
 \frac{\cosh^2(Mt)}{\cosh^2(nt)}\cos^2(M\phi)
 +\frac{\sinh^2(Mt)}{\sinh^2(nt)}\sin^2(M\phi).
\]
The second coefficient is strictly smaller than the first.
The triangle inequality now gives \(t\le t_0\), with equality only if \(\sin(M\phi)=0\) and the \(M\)-term points along the positive real constant, so \(e^{iM\phi}=1\).
The equation then also gives \(e^{in\phi}=1\), whence \(e^{i\phi}=1\) by coprimality.
Conversely \(e^{t_0}\) satisfies the equation.
The root of maximal modulus is therefore unique and its power has no other preimage in the root list under any positive integral power map.
The action of the Galois group on roots of the irreducible input is transitive and commutes with powering.
All fibers for each power have the same cardinality, so all are singletons and every conjugate preserves the full degree.

### The exact first mismatch and the size of the family

Reciprocity identifies \(P_n(X)\) with \(\prod_i(1-\alpha_i X)\), so the coefficient of \(X^j\) in \(-\log P_n\) is \(T_j/j\).
In \(1-P_n\) the three terms in degrees \(n-M,n,n+M\) have weight one and the term in degree \(2n\) has weight two.
Every product of positive weight \(w\) has degree congruent to \(nw\bmod M\) and at least \((n-M)w\).
For \(b_0\mid M\) a product in degree divisible by \(b_0\) must have \(b_0\mid w\).
If its degree is \(b_0(n-M)\), equality in both bounds forces all \(b_0\) factors to come from \(qX^{n-M}\).
The logarithmic coefficient is \(q^{b_0}/b_0\), so the corresponding trace is \((n-M)q^{b_0}\), and all earlier strictly positive multiples of \(b_0\) have zero trace.
For \(b_0=a,pa\) the first difference is consequently \((n-M)(q^{pa}-q^a)>0\) at \(r=n-M\).
As an arithmetic cross-check I evaluated the integer Newton recurrence from the five coefficients for \((p,J,n)=(2,1,9),(2,2,9),(3,1,7),(5,1,9),(3,2,49)\).
The first indices were respectively \(7,5,4,4,40\), with the stated difference at each.

The middle of the five nonzero coefficients has index two, so the indexed coefficient inequality contributes \(\binom42=6\).
The coefficient one-norm is \(4+5q\).
These give the positive lower and upper bounds on \(m(P_n)\).
The mean of \(\log|F|\) gives the lower bound on \(H\), and \(\log\max(|F|,|G|)\le\log^+|F|+\log^+|G|\).
The positive-part integral under a full \(b\)-th power is at most \(b\) times the unpowered one by factoring over preimages, giving \(H\le(a+pa)\log(4+5q)\).
On half-open arcs the sparse sector bound and its complementary-arc version give bounded discrepancy for the unpowered list.
Taking preimages of a proper arc under powering introduces at most \(a\) or \(pa\) arcs, with total normalized length equal to the original length.
The two centered counts therefore differ by \(O(a+pa)\), and the circular matching formula gives the claimed bound on total cost.
Thus \(r/d\to1/2\) and \(H,W\) are bounded as \(n\to\infty\) at each fixed \(p,J\).
Increasing \(J\) at fixed \(p\) also increases \(a=p^{J-1}\), and hence the powered measures diverge by the uniform positive lower bound for the seed measures.
The examples settle the prefix length obstruction at prescribed depth and leave the bounded positive measure window at growing depth open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First trace](../../claims/Yin_C_G0910_v3.md#first-trace) | Even degree, symmetry, Newton divisibility, radial upper bound and exact agreement through the cutoff. |
| [Finding](#finding) | [Bounded window](../../claims/Yin_C_G0910_v3.md#cutoff) | Logarithmic inversion, house estimate and scope at a prescribed window. |
| [Finding](#finding) | [Long prefix](../../claims/Yin_C_G0910_v3.md#long-prefix) | Irreducibility, strict maximum modulus, all power degrees, formal coefficient calculation and first mismatch. |
| [Finding](#finding) | [Size of examples](../../claims/Yin_C_G0910_v3.md#example-range) | Coefficient and angular estimates, fixed-depth bounds and exclusion from a bounded window at growing depth. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | The factor \(p^{1+v_p(a)}\) for the entire coefficient vector with multiplicities. |
| [Finding](#finding) | [Projected trace](../../claims/Yin_C_G0917_v3.md#trace) | Absolute trace bound \(4rH\) and the radial correction summed over exterior conjugates. |
| [Finding](#finding) | [House bound](../literature/Smy08/Yin_U001.md#smy08-house) | Dimitrov's house statement for the monic irreducible seed, inspected at statement scope. |
| [Finding](#finding) | [Interval exponents](../../claims/Yin_C_G0917_v3.md#interval) | Scales of \(a,L\) at vanishing seed measure in a fixed positive interval. |
| [Finding](#finding) | [Power-difference mean](../../claims/Yin_C_G0911_v7.md#difference) | Unconditional floor for the integral and positive-part transfer under powering. |
| [Finding](#finding) | [Maximum modulus method](../../claims/Yin_C_G0915_v2.md#full-powers) | Ellipse comparison adapted to \(M<n\) and Galois transfer of singleton fibers. |
| [Finding](#finding) | [Indexed coefficient bound](../../claims/Yin_C_G0912_v2.md#centered-logs) | Five nonzero terms and the binomial constant for the middle term. |
| [Finding](#finding) | [Sparse angular count](../../claims/Yin_C_G0879_v1.md#angular-count) | Two-sided centered discrepancy on arcs with multiplicity. |
| [Finding](#finding) | [Circular transport](../../claims/Yin_C_G0917_v2.md#transport) | Comparison of the two powered angle lists at unit mass per occurrence. |
