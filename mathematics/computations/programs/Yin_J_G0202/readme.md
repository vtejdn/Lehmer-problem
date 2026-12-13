---
author: Yin
---

# Rational estimates at orders six and five for the inverse of the covering

<a id="bounds"></a>
## Question and exact result at order six

For the [covering calculation](../../../claims/Yin_C_G0345_v905.md#cover) use \(n=6,\ q=1/6\).
The calculation through (4) applies since \(q<1/2\).
Use \(a=1/R,\ g=a^2/(1-a^2),\ \tau=a/(1-a^2)\), and let \(h=H_+/H_-\), so that \(\psi=ah\).
The [exact program](order_six.py) verified
\[
  1.62596<R<1.62597,\qquad
  \log R-\sum_{m=1}^{14}\sum_{j=0}^{14}
                  \frac{([x^j]h(x)^m)^2}{m R^{2m}}<-1/5000 .
\]
This finite sum is the part needed for a strict bound on the mean in the [stationary calculation](../../../claims/Yin_C_G0345_v905.md#stationary).
The program also verified the following open intervals, with exact decimal endpoints.
Use
\[
       \Phi(x,y)=\frac{y\psi(xy^6)-a}{1-a y\psi(xy^6)}.
\]

| Quantity | Open interval |
| --- | --- |
| \(\tau\) | \((0.989,0.990)\) |
| \(g\) | \((0.608,0.609)\) |
| \([x]\partial_y\Phi(x,1)\) | \((0.696,0.697)\) |
| \([x]\Phi(x,1)\) | \((0.084,0.085)\) |
| \([x^2]\Phi(x,1)\) | \((0.042,0.043)\) |
| \([x^3]\Phi(x,1)\) | \((0.027,0.028)\) |
| \([x^2]\Phi(x,1-x)\) | \((-0.053,-0.052)\) |
| \([x^3]\Phi(x,1-x)\) | \((1.645,1.646)\) |

<a id="verification"></a>
## Method and arithmetic

Every operation used for a bound in the program is an integer or rational operation.
For \(\log x\) take the positive series in \(t=(x-1)/(x+1)\) through \(2t^{23}/23\), with remaining sum at most \(2t^{25}/(25(1-t^2))\).
For the odd zeta expansion of \(\log R\) retain the terms through exponent thirteen.
Use the sum through 256 in \(\zeta(j)\), with remaining sum at most \(256^{1-j}/(j-1)\) by integration.
The omitted odd exponents cost at most \((2q)^{15}/(1-4q^2)\) using \(\zeta(j)\le3/2\).
This gives strict comparisons with the two logarithms of the rational endpoints.
In the mean bound using the **upper** endpoint throughout increases the expression, by positivity of each square.
The coefficients of \(h\) through degree fourteen are obtained by series division using the rising-factorial recursion.
Multiplication back by \(H_-\) checks this truncation.
Repeated multiplication discards only degrees greater than fourteen, since the powers use no negative degrees.

For the other estimates write \(t=y h(xy^6)-1\), so that \(\Phi=\tau t/(1-g t)\).
At \(y=1\) the first three nonconstant coefficients of \(h\) are positive.
The coefficient recursion for \(\Phi\) through degree three therefore increases with \(\tau,g\), and \([x]\partial_y\Phi(x,1)=\tau h_1(7+2g)\) with \(h_i=[x^i]h\).
At \(y=1-x\) the first three coefficients of \(t\) are
\[
       t_1=-1+h_1,\qquad t_2=h_2-7h_1,\qquad
       t_3=h_3-13h_2+21h_1 .
\]
For the last two rows the program bounds
\(\tau(t_2+g t_1^2)\) and \(\tau(t_3+2g t_1 t_2+g^2t_1^3)\) by using the endpoint for each term determined by its sign.
The necessary signs are checked before multiplication.

<a id="run"></a>
## Reproduction and limits

Run the following command at the repository root with Python 3.

~~~text
python -B mathematics/computations/programs/Yin_J_G0202/order_six.py
~~~

There are no external inputs, nonstandard modules, stored outputs or random choices.
The program uses the standard library's exact fractions and raises an error on any failed comparison.
The run returned all three success lines, giving the radius interval, the strict negative mean bound and the eight coefficient bounds above.
The exact run supersedes exploratory floating-point checks used to select the truncation.
The calculation alone does not establish a Mahler gap or the transfer of finite coefficient tests to a limiting function.

<a id="five"></a>
## Order five

Run the [order-five program](order_five.py) from the repository root with Python 3.

~~~text
python -B mathematics/computations/programs/Yin_J_G0202/order_five.py
~~~

It imports only the arithmetic checks, logarithm brackets, hypergeometric coefficients and polynomial product from [the order-six file](order_six.py), in addition to the Python standard library.
No prior execution, generated files or external data are required.
It uses exact fractions and enclosing intervals with all endpoints included.
A failed comparison raises an exception.
The run reported that the radius, coefficient bounds and all three comparisons passed, with respectively \(2,2,1,0\) surviving prefixes at orders one through four for the equal-delay test.
The calculations check [the order-five argument](../../../claims/Yin_C_G0345_v910.md#statement) with the following inputs.

Use the [same logarithm and series methods](#verification) with \(q=1/5\), odd terms through 21, the first 512 terms in each zeta sum and the geometric tail starting at 23.
The letter \(f\) in the order-five program denotes \(H_+/H_-\), so that \(\psi=af\).
In this calculation
\[
        \Phi(x,y)=\frac{\tau t}{1-gt},\quad
        t=y f(xy^5)-1,\qquad
        \partial_y\Phi(x,1)=
         \frac{\tau(f(x)+5x f'(x))}{(1-g(f(x)-1))^2}.
\]
The series recursions use only nonnegative degrees and a denominator with constant term one after the indicated normalization.
Write \(B_j=[x^j]\Phi(x,1),\ D_j=[x^j]\partial_y\Phi(x,1)\) and \(e_j=[x^j](1-x)\partial_y\Phi(x,1)\).
The following strict bounds were verified.

| Quantity | Open interval |
| --- | --- |
| \(R\) | \((1.81756,1.81757)\) |
| \(\tau\) | \((.789,.790)\) |
| \(g\) | \((.434,.435)\) |
| \(B_1,B_2,B_3\) | \((.082,.083),(.041,.042),(.027,.028)\), respectively |
| \(D_1,e_2\) | \((.564,.565),(-.067,-.066)\), respectively |

<a id="five-tests"></a>
## Exact comparison procedure

For the [early and equal delays](../../../claims/Yin_C_G0345_v910.md#early), the necessary coefficient condition at each step is \(|C+\tau d|\le1\) for the next integer \(d\).
The enclosing interval for \(([-1,1]-C)/\tau\) includes all such integers since \(\tau>0\).
Keep the integers in this interval unless the determinant of \(I-T^tT\) for the indicated real triangular compression \(T\) has strictly negative upper endpoint.
This tests only a necessary condition, which is sufficient for exclusion since all possibilities are eventually discarded.
For equal delays the program starts with the constant term one, requires a nonzero first coefficient, and adds one coefficient at each of four steps.
For early delays the seven choices cover both signs in each possible coincidence with the second or third index and the case without coincidences.
For an index \(3k=2h\) the extra model term can have either sign after normalization by the first coefficient.

For the [later delay](../../../claims/Yin_C_G0345_v910.md#late) the program verifies a margin above 220 in both generic signed quadratic forms.
It bounds the half-integer correction by \(47^2 B_1<184\) and the large integer correction by
\[
              47^2(B_8-e_3)+2\cdot47\cdot54 B_4<205 .
\]
For integer ratios \(2,3,4\) the twelve signed tests each have margin greater than 40, using equality of the actual indices for the squared norm.
In particular two contributions with index one at ratio two are combined.
The exact inequalities replace exploratory floating-point tests used to choose the vectors.
The program does not prove the moment representation, the reduction to these cases or the transfer of the compression estimates.
