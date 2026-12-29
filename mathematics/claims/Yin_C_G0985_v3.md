---
author: Yin
---

# Why separate integral orbit sums obstruct the cyclic trace construction

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) in draft D214 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
This argument extends the [prime length test](Yin_C_G0985_v1.md#prime) to arbitrary real lists, including zeros and repetitions.

<a id="statement"></a>
## The obstruction from separate sums

Let \(I=\mathbb Z/n\mathbb Z\) with \(n\ge3\), and let \(G\) consist of the \(2n\) maps \(i\mapsto t\pm i\).
Take real parameters \(a_0=-1-\varepsilon\) with \(0<\varepsilon\le1\) and \(|a_i|<1\) for \(i\ne0\).
Suppose that
\[
 A(S)=\sum_{g\in G}\prod_{i\in S}a_{g(i)}\in\mathbb Z
 \qquad(S\subseteq I,\ |S|\text{ even}).
 \tag{1}
\]
There is an absolute \(\varepsilon_*>0\) such that
\[
 F(1)=\prod_i(1+a_i)+\prod_i(1-a_i)<0
 \quad\Longrightarrow\quad \varepsilon\ge\varepsilon_* .
 \tag{2}
\]
Here \(F(1)\) is the value of the [trace polynomial](Yin_C_G0985_v1.md#product) at one.
We impose no integrality on \(F\) and no parity restriction on \(n\).

We argue by contradiction along a sequence with \(F(1)<0\) and \(\varepsilon\to0\).
The largest degree of a nonzero orbit sum forces almost all the squared mass into parameters close to \(1\) or \(-1\).
The sign in (2) then forces almost all this mass close to \(1\).
We will choose partially specified signs that make every fourth mixed derivative of an integer polynomial vanish on the unspecified positions.
A weighted sum of these derivatives has strictly positive expectation, giving the contradiction.

<a id="degree"></a>
## The largest nonzero degree and the endpoint

Put \(E=\sum_i a_i^2\) and form the multiaffine polynomial
\[
 P(x)=\frac12\sum_{g\in G}\sum_{\tau=\pm1}\prod_{i\in I}(1+\tau x_i a_{g(i)})
     =\sum_{|S|\ {\rm even}} A(S)\prod_{i\in S}x_i .
 \tag{3}
\]
Write \(d=\deg P\) and \(R(t)=P(t,\ldots,t)/(2n)\).
Then \(2R(t)=\prod_i(1+t a_i)+\prod_i(1-t a_i)\), so \(R(1)<0\).
In particular \(d>0\).

For even \(k=|S|\ge2\), write \(q_g=k^{-1}\sum_{i\in S}a_{g(i)}^2\).
Every index has two preimages in \(G\) under \(g\mapsto g(i)\) for any fixed \(i\), hence \(\sum_g q_g=2E\).
The arithmetic-geometric mean inequality gives
\[
 |A(S)|\le \sum_g q_g^{k/2}\le 2E(E/k)^{k/2-1}.
\]
Taking \(k=d\) and \(A(S)\ne0\) gives \(d\le E+O(\log(2E))\).
Indeed, for \(d\ge4\) and \(d>E\), we have \((d/2-1)\log(d/E)\ge(d-E)/4\).

For each nonempty even \(S\), the sum of the monomials over the distinct images of \(S\) is \(A(S)\) divided by the order of its stabilizer.
This order is at most \(2|S|\), by fixing one point of \(S\) and counting its possible images.
The coefficient of \(t^k\) in \(R\) for even \(k\) is the elementary symmetric sum of degree \(k\), obtained by adding these distinct-image sums once per orbit.
All coefficients of \(R\) therefore have a common denominator dividing \(\Lambda(2d)\), where \(\Lambda(m)=\operatorname{lcm}(1,\ldots,m)\).
Here orbits above degree \(d\) have zero sum individually.
We have \(\Lambda(m)\le\exp(O(m))\), since \(\Lambda(2r)/\Lambda(r)\) divides \(\binom{2r}{r}\le 4^r\) and we may iterate through powers of two.
Indeed, a prime power in \((r,2r]\) increases the corresponding exponent by one and contributes one in the factorial valuation of this binomial coefficient.
Thus
\[
       \varepsilon\prod_{i\ne0}(1+a_i)\ge |F(1)|\ge\exp(-O(d)).
 \tag{4}
\]
Also \(R(1/(1+\varepsilon))>0\) since the term with the exceptional zero factor leaves the other product strictly positive.
If \(d=2\), writing \(R(t)=1+c t^2\) gives \(-(1+\varepsilon)^2<c<-1\), impossible eventually since \(\Lambda(4)c\) is integral.
Hence \(d\ge4\) eventually.

For real \(|u|\le1\) we have \(|R(iu)|\le\exp(E/2)\), where \(i\) here denotes the imaginary unit.
Interpolating at the \(d+1\) equally spaced points on this imaginary segment gives \(|R(1/3)|\le\exp(O(E))\).
In fact each numerator in the Lagrange formula has modulus at most \(2^d\), while the denominator at point \(j\) has modulus \((2/d)^d j!(d-j)!\), so the sum of the absolute interpolation weights is at most \((2d)^d/d!\le(2e)^d\).
Both products defining \(2R(1/3)\) are positive.
Taking logarithms and using \(\log(1+y)\ge y-C y^2\) on \([-2/3,2/3]\) now gives
\[
                    \left|\sum_i a_i\right|=O(E).
 \tag{5}
\]
Consequently \(\prod_{i\ne0}(1+a_i)\le\exp(O(E))\), and (4) forces \(E\to\infty\).

<a id="concentration"></a>
## Concentration at positive parameters

For a set \(S\) write \(\partial_S=\prod_{i\in S}\partial/\partial x_i\).
When \(k=|S|\ge4\),
\[
         \sum_g\left|\prod_{i\in S} a_{g(i)}\right|^{1/2}\le C E .
 \tag{6}
\]
Indeed each term is at most \(q_g^{k/4}\le q_g(1+3/k)^{k/4}\), since at most one squared parameter exceeds one and it is at most four.
For a fair independent sign \(\xi\) and \(|a|\le1\),
\[
 \left(\mathbb E |1+\xi a|^{1/2}\right)^2
       =\frac{1+\sqrt{1-a^2}}2\le 1-\frac{a^2}4,
 \qquad \mathbb E |1+\xi a|^{1/2}\le e^{-a^2/8}.
 \tag{7}
\]
At the exceptional position the expectation of the square root is at most \(\sqrt3\).

Choose a \(d\)-set \(S\) with \(A(S)\ne0\).
Then \(\partial_S P=A(S)\) is a nonzero integer constant.
Let \(J\) be the index set of the \(d\) largest \(|a_i|\), breaking ties arbitrarily, and set \(T=\sum_{i\notin J}a_i^2\).
In particular \(0\in J\).
Evaluate the derivative with independent fair signs outside \(S\).
Use \(\left|\sum_j z_j\right|^{1/2}\le\sum_j|z_j|^{1/2}\) in the differentiated expression (3).
For every \(g\), we have \(\sum_{i\notin g(S)\cup\{0\}}a_i^2\ge T-4\).
Equations (3), (6) and (7) give
\[
         1\le \mathbb E|\partial_S P|^{1/2}\le C E e^{-T/8}.
\]
Thus \(T=O(\log E)\) and
\[
     \sum_{i\in J\setminus\{0\}}(1-|a_i|)
     \le\sum_{i\in J\setminus\{0\}}(1-a_i^2)
     \le d-E+T+3=O(\log E).
 \tag{8}
\]
In particular \(d=E+O(\log E)\).

Let \(h\) count the negative parameters in \(J\setminus\{0\}\).
The signed sum on the complement of \(J\) is \(O(E)\) by (5), so its contribution to \(\prod_{i\ne0}(1+a_i)\) is at most \(\exp(O(E))\).
If \(h>0\), the negative parameters in \(J\setminus\{0\}\) contribute at most \((C\log E/h)^h\) by (8).
All other factors in \(J\setminus\{0\}\) contribute at most \(2^d\).
Equation (4) excludes \(h\ge cE\) along any subsequence for fixed \(c>0\).
For the fixed threshold \(1-2^{-32}\) we therefore have
\[
 H=\{i:a_i\ge1-2^{-32}\},\qquad L=I\setminus H,
 \qquad |H|=(1+o(1))E,\quad \sum_{i\in L}a_i^2=o(E).
 \tag{9}
\]
Indeed at most \(h+1+O(2^{32}\log E)=o(E)\) positions of \(J\) can belong to \(L\) by (8), and at most \(O(\log E)\) positions outside \(J\) can belong to \(H\).

<a id="locality"></a>
## Which variables a derivative can see

Put \(B=\{i: |a_i|\ge 1/(100E)\}\) and \(V_s=s+(B-B)\) for \(s\in I\).
We have \(|B|=O(E^3)\) and \(|V_s|=O(E^6)\).
Every nonzero coefficient \(A(U)\) with \(k=|U|\ge4\) has \(g(U)\subseteq B\) for some \(g\).
Otherwise, in every term remove a factor of modulus less than \(1/(100E)\).
The product of the remaining factors in absolute value is at most
\[
     \left(\frac{k q_g}{k-1}\right)^{(k-1)/2}
     \le \frac{k q_g}{k-1}
           \left(1+\frac4{k-1}\right)^{(k-3)/2}
     \le 10q_g .
\]
This would give \(|A(U)|\le1/5\), contradicting integrality and nonvanishing.
Since \(B-B\) is symmetric, \(U\subset V_s\) for every \(s\in U\) whenever such a \(g\) exists.
In particular, for every four-element \(S\) and every \(s\in S\), the polynomial \(\partial_S P\) depends only on coordinates in \(V_s\setminus S\).
This restriction will keep the number of interacting conditions polynomial in \(E\), even if \(n\) is much larger.

<a id="probability"></a>
## Two elementary probability estimates

We use [Hoeffding's inequality for bounded independent sums](../audits/literature/Hoe63/Yin_U001.md#independent-sum).
If the summands have interval widths \(w_j\) with \(\sum_j w_j^2\le C E\), a deviation of at least \(cE\) from the mean has probability at most \(2\exp(-2c^2 E/C)\) for fixed \(C,c>0\).
Indeed the log moment generating function of a centered summand has zero value and derivative at zero.
Its second derivative is a variance under exponential weighting, bounded by \(w_j^2/4\) by comparison with the squared distance to the interval midpoint.
Adding the bounds after two integrations and applying exponential Markov with parameter \(4c/C\) in each direction gives the estimate.

We also use the conditional induction in the Lovász local lemma, as in [Schulman's notes, §5.1, Lemma 90 and (5.1), printed pp. 97–99](../literature/pdf/Sch18.pdf#page=98).
Suppose a finite family of bad events in independent variables has probabilities at most \(p=\exp(-cE)\), each event uses polynomially many variables in \(E\), and each variable belongs to polynomially many events.
These polynomial bounds are uniform in \(n\).
Then avoidance of all events has positive probability for large \(E\).
Moreover for a one-coordinate event \(A\),
\[
     \Pr(A\mid\text{all bad events avoided})\le (1+o(1))\Pr(A).
 \tag{10}
\]
To see this, let \(M\) bound the number of events meeting any event's variables and also the number meeting any one coordinate.
We can take \(M\) polynomial in \(E\).
Induct on the size of a conditioning set of other events to prove that a bad event has probability at most \(2p\) conditional on their avoidance.
For the empty set this is immediate.
For a nonempty set the conditioning has positive probability by the preceding bounds applied in sequence.
First condition only on avoiding the events disjoint from the given event's variables, which leaves its probability unchanged.
Avoidance of the remaining at most \(M\) events then has conditional probability at least \((1-2p)^M\), by exposing them successively and using the induction hypothesis.
Thus the new conditional bound is \(p/(1-2p)^M\le2p\).
This proves positivity also for the full avoidance event and gives (10) by the same separation with \(A\) in place of a bad event.

<a id="signs"></a>
## A choice of positions for the two signs

Use the sets
\[
        H_g=g^{-1}H,\qquad K_{sg}=V_s\cap H_g,\qquad
        b_{sg}(i)=\mathbf 1_{\{i\in V_s\setminus H_g\}}a_{g(i)} .
\]
We call \(K_{sg}\) large when \(|K_{sg}|\ge E/100\).
Fix \(\eta=10^{-3}\).
The following conditions on independent coordinates have polynomially bounded incidence as required above.
We use counts on the \(H_g\) and on the large \(K_{sg}\), and weighted sums with weights \(b_{sg}(i)\).
For the latter it suffices to impose the conditions when \(\max_i |b_{sg}(i)|\ge E^{-10}\), because in the other cases even the sum of absolute weights is \(O(E^{-4})\).
For fixed \(s\), at most \(2|V_s||H|\) choices of \(g\) give \(V_s\cap H_g\ne\varnothing\).
For a weight of modulus at least \(E^{-10}\), at most \(2|V_s|E^{21}\) choices of \(g\) are possible since \(\sum a_i^2=E\).
Each position belongs to at most \(|B-B|\) sets \(V_s\) and exactly \(2|H|\) sets \(H_g\), counting multiplicity.
This proves the asserted incidence bounds.

First partition \(I=D\sqcup T_+\sqcup T_-\) so that each \(H_g\) and each large \(K_{sg}\) has at least one quarter of its positions in each of the three parts, and
\[
 \left|\sum_i b_{sg}(i)(\mathbf 1_{T_+}(i)-\mathbf 1_{T_-}(i))\right|
      \le \eta E\qquad(s\in I,\ g\in G).
 \tag{11}
\]
For independent uniform choices of the part at each coordinate, the count means are one third of the relevant sizes and the signed sums have mean zero.
The sums of squared widths are \(O(E)\) by (9) and \(\sum_i b_{sg}(i)^2\le E\).
Hence failure of any one requirement has exponentially small probability in \(E\), and the preceding induction gives the partition.

Keep \(x_i=0\) on \(D\).
In each \(T_\sigma\), \(\sigma\in\{+1,-1\}\), choose independent fair bits \(Y_i\) and put \(x_i=\sigma Y_i\).
In that part alone impose the event \(\mathcal G_\sigma\) consisting of the following requirements.

* Each large \(K_{sg}\) has at least \(|K_{sg}|/16\) positions in \(T_\sigma\) with \(Y_i=1\).
* For every \(s,g\),
  \[
   \left|\sum_{i\in T_\sigma} b_{sg}(i)(Y_i-1/2)\right|\le \eta E.
   \tag{12}
  \]

Both events have positive probability, since the count means are at least \(|K_{sg}|/8\) and the concentration and incidence estimates apply once again.
Condition each part on its event, keeping the parts independent.
For every resulting \(x\), (11) and (12) imply
\[
                 \left|\sum_i b_{sg}(i)x_i\right|\le3\eta E
                      \qquad(s\in I,\ g\in G).
 \tag{13}
\]

<a id="vanishing"></a>
## Every fourth derivative on the unused positions vanishes

Fix \(x\) as above, \(S\subset D\) of size four and \(s\in S\).
Keep \(x\) in \(V_s\) and replace every coordinate outside \(V_s\) by an independent fair sign, writing \(z\) for the resulting vector.
The [locality of derivatives](#locality) gives \(\partial_S P(z)=\partial_S P(x)\).
In each term of (3) after differentiation the factors outside \(S\) give the product
\[
                    \prod_{i\notin S}(1+\tau z_i a_{g(i)}).
\]
Its factors in \(V_s\setminus H_g\) have absolute product at most \(\exp(3\eta E+O(1))\), by \(1+u\le e^u\), (13) and \(x_i=0\) on \(S\).
Here the one possible exceptional factor has modulus at most three and its exponent can be removed at cost at most two in the logarithmic bound.

If \(K_{sg}\) is large, at least \(|K_{sg}|/16\) positions in it have \(x_i=-\tau\).
These positions are outside \(S\) and each factor has modulus at most \(2^{-32}\).
The other factors from \(K_{sg}\) have modulus at most two.
Thus the absolute product there is at most \(2^{|K_{sg}|-32|K_{sg}|/16}=2^{-|K_{sg}|}\).
For the factors outside \(V_s\), (7) bounds the expected square root of the absolute product by \(\sqrt3\).

If \(K_{sg}\) is small, its factors contribute at most \(2^{E/100}\) in absolute value.
The indices outside \(V_s\cup S\) include at least \(|H|-E/100-4\) positions of \(H_g\), whose squared parameters sum to at least \(0.9E\) for large \(E\).
By (7) the exterior expected square root is at most \(\sqrt3\exp(-0.9E/8)\).
In both cases the expected square root of the absolute product outside \(S\) is \(O(e^{-cE})\) for some absolute \(c>0\), since \(3\eta<(\log2)/100\) and \((3\eta+(\log 2)/100)/2<0.9/8\).
The differentiated factors contribute the multiplier \(\prod_{i\in S}a_{g(i)}\), since \(\tau^4=1\).
Using (6) to sum the square roots gives
\[
          |\partial_S P(x)|^{1/2}\le C E e^{-cE}<1 .
\]
The derivative has integer coefficients by (1) and the vector \(x\) has integer entries.
Consequently
\[
               \partial_S P(x)=0\qquad(S\subset D,\ |S|=4).
 \tag{14}
\]

<a id="positive"></a>
## Positive expectation at the exceptional factor

For every \(g,\tau\) we claim that
\[
        \mathbb E\prod_{i\in I}(1+\tau x_i a_{g(i)})>0
 \tag{15}
\]
under the two independent conditional choices above.
All factors except the one at \(j=g^{-1}(0)\) are strictly positive.
The exceptional factor is positive unless \(j\in T_\tau\) and \(Y_j=1\).
In particular (15) holds if \(j\notin T_\tau\).

Suppose \(j\in T_\tau\).
The product on \(T_{-\tau}\) has strictly positive expectation, and the factors in \(D\) equal one.
In \(T_\tau\) start again from the fair product law and weight it by
\[
                 \prod_{i\in T_\tau\setminus\{j\}}(1+Y_i a_{g(i)}).
\]
After normalization this gives a product law \(Q\) with \(Q(Y_j=1)=1/2\) and
\[
       Q(Y_i=1)=\frac{1+a_{g(i)}}{2+a_{g(i)}}\quad(i\ne j,\ i\in T_\tau).
\]
We verify that the same conditions defining \(\mathcal G_\tau\) have exponentially small individual failure probabilities under \(Q\).
For any large \(K_{su}\), with \(u\) arbitrary in \(G\), the sum of the negative shifts of the success probabilities is bounded in absolute value by
\[
       \sum_{i\in K_{su}:\,a_{g(i)}<0}|a_{g(i)}|
           \le |K_{su}|^{1/2}\left(\sum_{v\in L}a_v^2\right)^{1/2}=o(E).
\]
Here the displacement of a success probability from \(1/2\) is at most \(|a_{g(i)}|\), and positive parameters only increase the probability.
The count mean is at least \(|K_{su}|/8-o(E)\), still exceeding \(|K_{su}|/16\) by a fixed multiple of \(E\).
For a weighted condition (12) with indices \(s,u\) the shift of the mean has modulus at most
\[
          \sum_i |b_{su}(i)a_{g(i)}|
             \le\left(\sum_{v\in L}a_v^2\right)^{1/2}\sqrt E=o(E).
\]
All concentration and incidence bounds therefore apply to \(Q\) uniformly in \(g,\tau\).
By (10),
\[
              Q(Y_j=1\mid\mathcal G_\tau)\le (1+o(1))/2 .
\]
The conditional expectation of the exceptional factor under this law is
\[
        1-(1+\varepsilon)Q(Y_j=1\mid\mathcal G_\tau)>0
\]
for large \(E\).
The change of law multiplies this last expectation by a positive constant to recover the original conditional expectation of the whole product on \(T_\tau\).
This proves (15).
In particular the constraints on the opposite sign need no uniform lower probability after the change of law.

<a id="contradiction"></a>
## A positive linear combination after averaging over translates

For a real list \(y\) denote its fourth elementary symmetric sum by \(e_4(y)\).
With \(p_r=\sum_i y_i^r\) we have
\[
        24 e_4(y)=p_1^4-6p_1^2p_2+3p_2^2+8p_1p_3-6p_4
                     \ge -C p_2^2 .
\]
The identity follows by expanding the powers and retaining distinct indices.
For \(p_2>0\) the bound follows from \(|p_3|\le p_2^{3/2}\), \(p_4\le p_2^2\) and the finite lower bound of \(v^4-6v^2-8|v|-3\) for \(v=p_1/\sqrt{p_2}\).
The case \(p_2=0\) is immediate.

For fixed \(g\), put
\[
             W_g=\sum_{u\in G}e_4\big((a_{g(i)})_{i\in D\cap H_u}\big).
\]
The summand for \(u=g\) is at least \(\binom{|D\cap H_g|}{4}(1-2^{-32})^4\), which is bounded below by a positive constant times \(E^4\).
For the whole family of lists, \(p_2\le E\) and
\[
         \sum_{u\in G}\sum_{i\in D\cap H_u} a_{g(i)}^2
               =2|H|\sum_{i\in D}a_{g(i)}^2=O(E^2).
\]
Hence all negative contributions have total magnitude at most \(O(E^3)\).
It follows that \(W_g>0\) uniformly for large \(E\).

For every \(x\) under consideration, \(x_i=0\) on \(D\), so omitting the differentiated positions from the product leaves its value unchanged.
Sum (14) over four-element subsets of \(D\cap H_u\) and then over \(u\in G\), retaining multiplicities.
The result is
\[
             0=\frac12\sum_{g\in G} W_g\sum_{\tau=\pm1}
                       \prod_i(1+\tau x_i a_{g(i)}).
\]
Taking expectations contradicts (15) and proves (2).

<a id="denominators"></a>
## An exponential cost for common denominators of high degrees

The same method constrains cancellations even when none of the low degrees is controlled arithmetically.
Keep the real parameter bounds and \(F(1)<0\), drop (1), and suppose a positive integer \(q\) satisfies
\[
       q A(S)\in\mathbb Z\qquad (|S|\ {\rm even},\ |S|\ge 10^{-6}E).
 \tag{16}
\]
There are absolute \(c,\varepsilon_0>0\) such that for \(\varepsilon<\varepsilon_0\),
\[
   \log q+\max\{0,-\log |F(1)|\}\ge
             c\big(E+\log(1/\varepsilon)\big).
 \tag{17}
\]
In particular for integral trace coefficients the endpoint term on the left is zero.
This statement applies only when a common denominator exists.

Suppose instead that \(\varepsilon\to0\) and the left hand side of (17) is \(o(N)\) for \(N=E+\log(1/\varepsilon)\).
The inequality \(\log(1+x)\le x-x^2/4\) for \(-1<x<1\) and the first inequality in (4) give
\[
      \sum_i a_i\ge E/4+\log(1/\varepsilon)+\log|F(1)|-3\ge N/5
\]
eventually.
For \(t=1/100\), both products defining \(2R(t)\) are positive and \(\log(1+t a_i)\ge t a_i-t^2 a_i^2\).
Interpolate from the imaginary segment \([-it,it]\), where the distance from the evaluation point \(t\) to each node is at most \(2t\).
The same estimate on the interpolation weights gives
\[
       \tfrac12\exp(tN/5-t^2 E)\le R(t)\le(2e)^d\exp(t^2 E/2).
\]
Consequently \(d\ge10^{-4}N\) for large \(N\).
By (16) the top nonzero coefficient has modulus at least \(1/q\).
The degree estimate then gives
\[
        d\le E+4\log(2Eq)=E+o(N).
\]
Thus \(E\to\infty\), \(N=O(E)\) and \(\log q=o(E)\).

In the estimate with \(\partial_S P=A(S)\) for \(|S|=d\), the lower bound on the expected square root becomes \(q^{-1/2}\).
It follows that \(T=O(\log(2E q))=o(E)\) and the defect sum in (8) is \(o(E)\).
The interpolation argument for (5) still applies.
If \(h\ge c_0 E\) for some fixed \(c_0>0\), the negative factors in \(J\setminus\{0\}\) would now have product at most \((o(E)/h)^h\).
Even with all the other factors bounded together by \(\exp(O(E))\), this contradicts \(|F(1)|\ge\exp(-o(E))\).
Hence (9) holds unchanged.

Use the threshold \(1/(100Eq)\) in the definition of \(B\).
For coefficients of degrees covered by (16) the earlier locality argument applies, since the bound for a coefficient with no image in \(B\) becomes \(1/(5q)\).
Now \(|B|=O(E^3 q^2)\) and \(|V_s|=O(E^6 q^4)\).
In the incidence check discard weighted conditions only when \(\max_i |b_{sg}(i)|<E^{-10}q^{-4}\).
Their absolute weight sums are then still \(O(E^{-4})\), and at most \(2|V_s|E^{21}q^8\) choices of \(g\) for a fixed \(s\) remain.
All incidence bounds are now \(\exp(o(E))\).
The conditional induction and (10) still apply since \(pM=o(1)\), so the construction of the three parts, the conditional signs and (15) are unchanged.

For any even \(S\subset D\) in (16), the derivative has coefficients in \(q^{-1}\mathbb Z\) and depends only on \(V_s\setminus S\) for \(s\in S\).
Its order tends to infinity, so (6) applies.
The [vanishing estimate](#vanishing) for large \(K_{sg}\) is unchanged because every activated position lies outside \(D\).
For small \(K_{sg}\), at least \(|H|/2-E/100\) positions in \(H_g\) are outside \(V_s\cup S\), since each \(T_\sigma\) contains at least \(|H|/4\) positions of \(H_g\).
Their squared parameters sum to at least \(0.4E\), sufficient in place of \(0.9E\).
The resulting bound \(C E e^{-c_1 E}<q^{-1/2}\) with a fixed \(c_1>0\) proves
\[
                  \partial_S P(x)=0
      \qquad(S\subset D,\ |S|\ {\rm even},\ |S|\ge10^{-6}E).
 \tag{18}
\]

To sum (18) put \(r=\lceil 10^{-6}E\rceil\) and
\[
      U(y)=\sum_{\substack{k\ge r\\ k\ {\rm even}}}4^{-k}e_k(y)
\]
for any finite list \(y\), where \(e_k\) denotes its \(k\)-th elementary symmetric sum.
For fixed \(g\), let \(y_u=(a_{g(i)})_{i\in D\cap H_u}\), and write \(p_2(y_u)=\sum_{y\in y_u}y^2\) with multiplicity.
We claim \(\sum_u U(y_u)>0\).
Indeed, before omitting degrees below \(r\), the value is
\[
           \frac12\left(\prod_{y\in y_u}(1+y/4)+\prod_{y\in y_u}(1-y/4)\right)>0.
\]
For \(u=g\) it is at least \(\tfrac12(1+(1-2^{-32})/4)^{|H|/4}\), which exceeds \(\exp(0.04E)\) for large \(E\) by (9).
In every list \(\sum_{y\in y_u}|y|/4\le E\) for large \(E\).
The omitted degrees have total modulus at most
\[
            \sum_{j<r} E^j/j!\le r(e E/r)^r\le\exp(0.001E),
\]
using \(j!\ge(j/e)^j\) and monotonicity of \((e E/x)^x\) on \(0<x\le E\).
Only \(O(E^2)\) lists have \(p_2(y_u)\ge1\) by the earlier count of their total squared mass.
For all remaining lists, \(\sum_{y\in y_u}|y|/4\le\sqrt{E p_2(y_u)}\) by Cauchy-Schwarz, so \(r\ge2\) gives
\[
                  |U(y_u)|\le p_2(y_u)\exp(\sqrt E).
\]
Their combined contribution has modulus \(O(E^2\exp(\sqrt E))\).
This proves the claim.

Finally sum (18) over \(S\subset D\cap H_u\) with weights \(4^{-|S|}\), then over \(u\).
This yields the same zero identity as before with \(W_g\) replaced by \(\sum_u U(y_u)>0\).
Taking expectations contradicts (15), proving (17).

<a id="scope"></a>
## Scope and a limitation of the Fourier approach

In the odd lengths of the [reflection congruences](Yin_C_G0985_v1.md#reflection), their conclusion (1) now rules out the proposed limit even at composite lengths and with zero parameters.
The proof uses integrality of separate coefficients in (3).
It leaves open the [question for grouped trace coefficients](Yin_C_G0985_v1.md#remaining) and the unrestricted gap.

An example explains why extending the prime length Fourier argument by vanishing odd moments alone would be insufficient.
For odd \(n\), choose \(b_i=\lambda\cos(2\pi i/n+\theta)\) with generic \(\theta\) so that all absolute values are distinct and nonzero.
The excluded angles lie in finitely many classes modulo \(2\pi\), since distinct indices differ in phase by neither zero nor \(\pi\) modulo \(2\pi\).
Relabel by a cyclic shift and rescale with a sign so that the smallest absolute value occurs at zero and \(b_0=-1/(1+\varepsilon)\).
For sufficiently small positive \(\varepsilon\), all other absolute values exceed one.
Every product of an odd number \(r<n\) of shifted \(b_i\) has zero sum over the common cyclic shift, including when indices repeat.
Indeed the exponential expansion in the shift uses only odd frequencies of modulus at most \(r\), none divisible by \(n\).
For \(a_i=1/b_i\), taking complements in the full product implies \(A(S)=0\) for every nonempty even \(S\).
Thus (1) holds while \(F(1)=2\).
No reflection can send this list of \(b_i\) to its negative because each reflection has a fixed index.

## Assessment history

### Decision sums

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:25 |
| status | proved |
| reason | I accept both the uniform obstruction and the high degree denominator bound. The independent conditions on the two signs allow the reweighting argument with one exceptional entry, even for arbitrarily large length relative to the sum of squares. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All lengths and real lists, separate even orbit sums and absolute endpoint gap, including the later exponential denominator assertion and example. |
| argument | [Degree](#degree) | Normalization, degree and denominator estimates, interpolation and divergent squared mass. |
| argument | [Concentration](#concentration) | Top derivative, tail, defect, sign and threshold estimates (6)–(9). |
| argument | [Locality](#locality) | Small-factor bound and support of every contributing superset. |
| argument | [Probability](#probability) | Bounded sums, finite conditional induction and (10). |
| argument | [Signs](#signs) | Uniform incidences, partition, two conditional laws and (11)–(13). |
| argument | [Vanishing](#vanishing) | Exterior signs, both intersection sizes and discreteness in (14). |
| argument | [Positive expectation](#positive) | Tilt, margins for every translate and positivity in (15) for both signs. |
| argument | [Contradiction](#contradiction) | Fourth symmetric sum, multiplicities and expected weighted identity. |
| argument | [Denominators](#denominators) | Full statement and proof of (16)–(18), including the cutoff and all weighted tails. |
| argument | [Scope](#scope) | Odd reflection consequence, grouped limitation and Fourier example. |
| support | [Trace](Yin_C_G0985_v1.md#product) | Trace definition, word expansion and endpoint formula only. |
| dependency | [Reflection](Yin_C_G0985_v1.md#reflection) | Both fields and the local pairing yielding integral orbit sums at odd lengths. |
| support | [Prime comparison](Yin_C_G0985_v1.md#prime) | Earlier hypotheses, conclusion and use of nonzero Fourier coefficients. |
| support | [Grouped condition](Yin_C_G0985_v1.md#remaining) | Difference between grouped coefficients and individual orbit sums. |
| support | [Hoeffding](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, both tails and moment normalization. |
| support | [Schulman](../literature/pdf/Sch18.pdf#page=98) | Lemma 90 and conditional induction on printed pp. 97–99. |
| review | [R2712](../audits/reviews/Yin_R_G2712_v1.md#finding) | Independent check of all sections including the comparison, the direct probability sources and the change of heading. |

## Current assessment

[Selected decision](#decision-sums)
