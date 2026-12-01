# A degree-102 unit with one certified real and five-adic power approximation

<a id="witness"></a>
## The same parameter and exponent at both places

Use the [degree-51 trace pencil](explicit_quintic_pencil.md#construction), \(P_N=P_*-N U\), where \(U\) includes the factor two.
At \(v=7501\), the program selects the following positive integer.

~~~text
134466650380902347747439579377529082675195506856059230836490491927902332817329072444921566871542271694147905178740166185009865416667843889808438721347250537124325581648144974549357
~~~
For this exact \(N\) there is a real root \(1<\beta<(3/2)^{1/5}\) of the irreducible monic reciprocal polynomial \(Z^{51}P_N(Z+Z^{-1})\).
Put \(T=\beta^5,\ Y=(3T-2)/(3-2T)\).
The exact pole and endpoint checks in the [pencil construction](explicit_quintic_pencil.md#construction) give \(N_{\mathbb Q(\beta)/\mathbb Q}(3-2T)=25\) and \(Y\in\mathbb Z[\beta]^\times\).
The following bounds hold on this same row.
\[
  0<|Y/\beta^{7501}-1|<10^{-120},\qquad
  v_5(\beta_0^{7501}-Y_0)=7,\qquad M(\beta)>N .
\]
Here \(\beta_0\) denotes either local lift above the specified simple trace root at \(-2\bmod5\).
The [independent reproduction](../../../audits/reviews/Yin_R_G0562_v1370.md#finding) verified the real inequality with full integer powers and checked the valuation at both places.
For this integer \(v\), \(P_N(-2)=-625\) divides \((v-1)/2=3750\), with signed quotient \(-6=-1\bmod5\), and \(P_N(2)=-21\) divides \((25-v)/2=-3738\).

<a id="real"></a>
## Exact signs in a short real interval

The [verifier](explicit_quintic_real.py) works with integer endpoints on the grid of spacing \(2^{-2200}\).
To select \(N\) it bisects the equation \((3-2z^5)z^{7501}=3z^5-2\) near the pole from below, maintaining opposite signs.
Integer products rounded down and up at each multiplication bound \(z^{7501}\) on this grid.
At the midpoint \(z\) it rounds \(P_*(z+z^{-1})/U(z+z^{-1})\) to an integer, using homogeneous integer evaluation.
Selection of this integer is only the search step.

The final interval has grid radius \(\lfloor 2^{2200}/10^{390}\rfloor\) around that midpoint.
Direct integer evaluation at its endpoints gives the signs \(-,+\) for \(P_N(z+z^{-1})\), so there is an actual root inside.
Throughout the interval \(1<z<(3/2)^{1/5}\).
The graph value \((3z^5-2)/(3-2z^5)\) and \(z^{7501}\) are both positive and increasing.
The program bounds their ratio by using opposite endpoints for numerator and denominator, and checks both strict inequalities against \(1\pm10^{-120}\) by integer cross multiplication.
It also verifies \(P_N(N+2)<0\).
Monicity therefore gives a trace root above \(N+2\), whose larger reciprocal lift exceeds \(N\).
At that embedding \(T'>10,\ |Y'|<2<T'\).
At the small real embedding \(Y>T>1\).
These two inequalities exclude a multiplicative relation by the [two-embedding argument](../../../claims/Yin_C_G0901_v254.md#escape), proving strict nonzero error.

<a id="ramified"></a>
## Exact valuation at five

Hensel lifting the simple root of \(P_N\) gives \(\rho=-2+w\bmod5^{16}\) with \(v_5(w)=4\).
The verifier checks both the residue equation and the valuation.
With \(d=(7501-5)/2\), it calculates \(2D_{d+5}(\rho)-3D_d(\rho)\bmod5^{16}\) by \(D_0=0,\ D_1=1,\ D_{i+1}=\rho D_i-D_{i-1}\).
This residue has valuation six, below the working precision.
For \(\beta_0+\beta_0^{-1}=\rho\) at the lifted algebraic root, \(v_5(\beta_0-\beta_0^{-1})=2\) and \(v_5(3-2\beta_0^5)=1\).
The [exact graph factorization](../../../claims/Yin_C_G0901_v256.md#ramified) therefore gives valuation seven for the difference of the two units.

<a id="reproduction"></a>
## Running the real verifier

From the repository root, with Python and SymPy (tested with Python 3.14 and SymPy 1.14.0), run

~~~powershell
py -3.14 -B mathematics/computations/programs/Yin_J_G0185/explicit_quintic_real.py
~~~

The script imports the polynomial construction from `explicit_quintic_pencil.py` in the same directory.
It prints the selected \(N\), the two real signs, the certified relative error bound, the exact ramified valuation, and the lower bound on the full Mahler measure.
It uses no floating-point root approximation and writes no output file.
