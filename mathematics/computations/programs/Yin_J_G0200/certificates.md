---
author: Yin
---

# Rational certificates for the remaining strict endpoint costs

<a id="bounds"></a>
## Point and tangent values

The [certificate verifier](certificates.py) recovers the [input and product masks](moving.md#moving), checks that each interpolation node lies in the proper open gap, and verifies the following bounds in rational arithmetic.
An upper bound uses one specified product, while a lower-bound row checks that the supplied conductor lists exhaust every target-degree product without the endpoint at two.
The tangent is minimized on a rational outer rectangle enclosing the whole closed cell.
The [endpoint convexity criterion](../../../claims/Yin_C_G0147_v113.md#tangent) explains why this minimum is a valid lower certificate.

| Boyd row | Conductors | Interpolation nodes | Bound | Exact value |
| --- | --- | --- | --- | ---: |
| 4 | 3,16 | 3/2 | upper | 407/465 |
| 15 | 3,15 | -1/2 | upper | 74/87 |
| 23 | 3,4,7,28 | 7/5 | lower | 153029028189988145/151900998493100976 |
| 23 | 3,11,22 | 5/4 | lower | 5035694819512472/5005607297462937 |
| 23 | 3,12,60 | 5/4 | lower | 25317334037343320/12509111245403403 |
| 23 | 3,25 | 5/4 | lower | 2593100716301200/2515024860441867 |
| 23 | 5,14,42 | 5/4 | lower | 2133878125849289128/1298013347340576181 |
| 23 | 6,8,32 | -2/3 | lower | 7223663749/6223935410 |
| 23 | 23 | 6/5 | lower | 40561042767462924245/39952661286648222029 |
| 27 | 3,5,10,15,30 | 1 | lower | 973/905 |
| 27 | 4,5,10,20,30 | 1 | lower | 4133/3620 |
| 27 | 5,6,10,15,30 | -11/10 | lower | 283706007957338905575319181903/281738856527730458201607750873 |
| 27 | 5,6,10,20,30 | -1/4 | lower | 2042420882095752728/2038950171808369875 |
| 27 | 6,16,48 | -4/3 | lower | 3678272448261359/3394420719230702 |
| 29 | 3,6,12,14,42 | 1/3 | lower | 5682253326765/5122762275904 |
| 41 | 4,6,12,60 | -4/3 | upper | 12510205/13602512 |
| 41.5 | 22,66 | -9/5,4/5 | lower | 14969165378095026043654835871869902483470605789125/13064166921644069987272144977276272980795784740204 |
| 41.5 | 62 | -9/5,-1/5 | lower | 751116933774145270740507826549527628935154336925/738333272804213726649566373312370163714137199851 |
| 42 | 3,6,18,42 | 5/3 | lower | 16279970129407/15496679770112 |
| 42 | 12,18,36 | 1 | lower | 673/636 |

<a id="run"></a>
## Reproduction

Run from the repository root with assertions enabled, using Python and SymPy as in the [partial-cover search](moving.md#run).

~~~text
python mathematics/computations/programs/Yin_J_G0200/certificates.py
~~~
