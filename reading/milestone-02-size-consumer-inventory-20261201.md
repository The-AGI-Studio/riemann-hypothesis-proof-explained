# Where the proof uses the sizes of the admissible data

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Companion to [Choosing the field, places and levels](milestone-02-field-places-levels.md), 1 December 2026. The chapter SHA-256 is 267093fbb08e534caca61794780e9b378ddddfa68ec0471107118f5b4d4ff781. The source pin is 72fead102f663d5c7a407964a13dc0cf9d977207. The independent mathematical reading scoped to that chapter is at e03fe7bcd23bbf34e022adfa44956271aa681eed2a7e24a77aef656fe000acda. Its GPT-6.2 Sol high run leaves the required GPT-6.1 Sol extra-high reading open. This companion is an author audit.

## What remains owed

The index reproduces 326 physical code lines calling a logarithmic comparison helper in 56 files outside Reduction/Data. This count measures appearances of the helper family. Multiple calls share some lines and the proof also uses inherited bounds, implicit instances, and inline comparisons. Of 727 distinct cited-file/range targets across the current edition and the queue, 724 resolve against the retained local source. Three ranges in the queued 15 draft overrun their files: CuspidalComparison.lean 59–115 (ends at 114), SiegelClassSum.lean 759–900 (ends at 890), and AmplitudeSums.lean 882–960 (ends at 953). Keep the draft unchanged. A reader of 15 must match the intended statements before repairing those links.

The grouped table gives a source theorem where the later deduction is supplied there. The appendix locates additional uses. The inferred goals and local premises at those located-only lines have not all been transcribed. In particular the inventory gives the data input to Bessel normalization, filling and deep vanishing, with the analytic estimates from their named source theorems. The written bridges for milestones 04, 15 and 18 and the assembled argument still owe any analytic or algebraic steps those chapters currently import. Theorem A and C error comparisons isolated below have explicit uniform certificates. There is no fresh Lean replay or human review.

## Which data the estimates apply to

Use $`y=\log x,\ u=\log x_1,\ L=\log b,\ v=\log L`$, and write $`a=xb`$. The basic scale hypotheses are

```math
10^{12}C_0\le v,\quad 100v\le y,\quad 10^6y\le u,\quad
10^6u\le L,\quad u^6\le L.
```

The uniform arguments below start from these inequalities and the rank and field hypotheses of the formal record. Only the construction, use of $`W`$, and the conversion to the $`\varepsilon`$-dependent analytic rate use the particular least choices in chapter 02. The size implications for arbitrary formal data also have the primitive certificates in Magnitudes and the named lemmas in Sizes. For a power comparison below one can use $`L^{100}\le x,\ b\ge x^{10^{12}}`$, and $`y\ge 10^{14}`$. The latter follows from $`C_0\ge1`$. At these sizes $`x`$ dominates each fixed numerical coefficient used in the certificates below. For example any $`A x^{\nu}\le x^{\nu+\eta}`$ reduces to $`y\eta\ge\log A`$. Likewise $`L\gg 1`$ below can be read as $`L\ge 10^8`$ when only a numerical logarithmic comparison is used.

For multiplication add the log bounds. For positive sums take the maximum of the upper logs plus one for a sum of two. For division subtract the lower log of the denominator, which needs a positive lower bound. To compare $`F`$ and $`G`$, find $`|F|\le e^\alpha<e^\beta\le G`$. Use the actual data bounds for $`\alpha,\beta`$, including any domain or rank conditions required by the local theorem. Comparing exponents under a specific choice of $`x_1,b`$ would only prove a construction-specific claim. [Uniform scale and bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L49-L85) · [Comparison rule](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L388-L411)

## What is compared and where it is supplied

“Read” means the cited comparison and its inputs were examined on the named lines. “Source” means the displayed conclusion is supplied by the identified declaration over formal data. Its transitive proof is imported unless a certificate appears here. “Located” below refers only to the appendix search.

| What is compared | Form used and one consumer | Supplier and coverage |
| --- | --- | --- |
| Growth of ranks, rows and gaps | $`m^2\in[x,4x]`$, $`x^5\le r\le3x^5`$, $`100m\le k\le r\le2k`$, $`t=5r`$, $`n_m\le35x^{11/2}`$, $`\Delta=2r^8`$; $`k+t+1\le\Delta/2`$. A strengthened gap used for a row is $`500(2r+t)^3+t+2\le\Delta`$. | Chapter 02 lines 17–23, 128–147, [ranks and gaps](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L416-L605), [row gap](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L810-L829). Source. For the row gap use $`2r+t=7r`$ and $`r\ge x^5`$. |
| Tower size against ranks and base constants | $`2^s=m^{22}`$, $`s\le32y`$, $`27s<l_0\le81s`$, $`x^{11}\le2^s\le f\le q_1\le x^{12}`$, $`q_2\le x^{33q_0d}`$. One of $`2^s,5^s`$ is prime to the residue prime and exceeds $`m(4r+2)`$ in the root-exclusion comparison. | Chapter 02 lines 128–172; [tower lemmas](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L80-L153), [root exclusion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean#L101-L133). Read the inequalities; source for the label deduction. |
| One sparse set, its count and residue | $`D_s\le\#T L`$; both signs and repeated places in the same set $`T`$; $`2l_0(kt+1)<2^s`$ in its construction. The near-pair test uses $`p\le kt`$ and two powers shorter than $`l_0`$. The analytic normalization uses $`\#\Phi_a/\#T\le L`$. | Chapter 02 lines 33–40, 254–341; [source sparsity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L163-L267), [near-pair use](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/NearPairs.lean#L85-L109), [normalization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L35-L54). Read. The CM sign conditions are separate from the density estimate. |
| Two weights and their shifts | $`q_1\mid\kappa`$, $`a/x_1\le\kappa\le b`$, $`x^{999}\le a/x_1\le b/x^{999}`$; lifts through $`2m`$ have $`\kappa_j\le\kappa+x^{42}\le2b`$; the small off-place weight is $`a/x_1`$. A prime power $`\ge x_1`$ contributes zero in a positive-part prime sum at argument $`\le a`$. | Chapter 02 lines 37–40 and 343–363; [weight bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L57-L137), [off-weight](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L177-L194), [prime-sum support](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L72-L98). Read. |
| Scale powers, logarithms and marking | $`(4m+1)r^8\le x^{42}\le\kappa/x`$, $`x_1^{3l_0^2}\le\sqrt b`$, $`5L\le m`$, $`33q_0d\,u\le L/9`$ implies $`q_2\le b^{1/9}`$; $`m^{594}\le2^{l_0}`$ feeds the short-arc and order argument. | Chapter 02 lines 23–32, 128–147. [Shift bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L88-L101), [exponential bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L46-L120), [marking](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L70-L135), [conductor at level](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L588-L604). Read the scale routes; the marking algebra is a source input. |
| Principal primes, conjugate levels and freeness | $`b^{10}\le p_i\le b^{11}`$, $`b^{20}\le M\le b^{22}`$, $`p_i/p_{1-i}\le b`$; $`p_i>(8n_m)^2`$ and $`N\ge b^{101}>p_i>x_1`$. Each chosen or conjugate half has $`f`$ places; above each prime exactly one of the two norm factors vanishes to order one. The full $`q_2^2`$ congruence supplies higher order as well as splitting. | Chapter 02 lines 41–51, 397–477; [norm size](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L503-L517), [freeness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L500-L529), [level order](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L196-L211). Read. For the strict bound use $`64n_m^2\le64\cdot35^2x^{11}<b^{10}`$. |
| Pointwise different and geometric mean | $`x^{10}\le\lvert \delta_E\rvert _w\le x^{12}`$ at each $`w`$, hence $`2\pi\le\sqrt{\lvert \delta_E\rvert _w}`$ and $`\lvert \delta_E\rvert _w r\le x^{18}`$. The same interval encloses $`\mathrm{rd}_E`$, which enters the level and mass formulas. | Chapter 02 lines 174–228; [distinguished generator bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L366-L445), [frame uses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FrameMass.lean#L88-L154). Read. In moments that depend on the distinguished generator use the original compatible Weil data. |
| Fixed constant and infinite-place period | $`1\le\Omega^{-1}\le x^{13}`$, $`20L\le\log(M/\Omega)\le23L`$; also $`\lvert \log(M\mathrm{rd}_E/(2\pi))\rvert \le23L`$. A single vacuum bound $`V(P)`$ supplies $`\lvert c_s\,\mathrm{vac}\rvert_\infty\le\exp(V(P)q_1(s)^2)`$ with integral finite values for each $`s`$. | Chapter 02 lines 76–107 and 174–228; [period bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L213-L237), [vacuum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L225-L280). Read the use and quantifiers. The two period arguments involve different factors. |
| Level norm, width and exponent | $`U_N\le\log N\le U_N+\sqrt L`$, $`mL\le\log N\le30mL`$; $`N^k/b\le N^k-1`$; $`b^{11kf}\le {\cal D}_{\rm main}/{\cal D}_{\rm id}\le(M/b^6)^{kf}`$. | Chapter 02 lines 45–50, 411–442; [uniform levels](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L208-L244), [filling ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L604-L739). Read and derived below. |
| Filling rank and geometry | With $`n=\varrho+1=m/2`$, $`10^5\le\varrho`$, $`1000m^9\le k\le f`$, $`2^{-\varrho}\le b^{-6}`$, $`(\varrho+1)2f\le2^{2\varrho}`$, $`(200fk\,\mathrm{rd}_E)^{1000}\le b`$, and $`10^{10}n^4\le n^6,\ 3n^6+12\le n^7\le k`$. At a real place, $`10^9n^3+3n+6<k`$ and $`8r\le b\le b^{6n+2}`$. | [Filling setup](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L112-L146), [instantiation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L461-L524), [real sizes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L260-L303). Read the supplied conditions and compare below. Part of the lower-form class-mass and finite-sieve input for B. |
| Filling entries, period and cut | $`\lvert\lambda_i\rvert\le3a`$, rank-$`r`$ Weyl degree $`\le b^{2r^2}`$, scaled volume ratio $`\le b^{2r^2}`$; $`3\kappa_0+\mathrm{columnCount}(1)\le b^2`$, $`r+k+3a\le b^3`$, and $`10^{30}((r+k)^2\log(b^3))^3\le r^7`$. The period and cut costs use $`3\cdot20(r+k)^2+99r^2\le400r^2`$. | Chapter 02 lines 17–40 with [degree, volumes and parameter bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L155-L223) and [Bessel construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L275-L413). Read these comparisons. The stationary-point, period, cut-tail, Schur and local-band conclusions are the named source inputs at the calls in lines 360–413. |
| Labels and bad types | $`f(1+q_2+2r)/p_i+b^{-9}\le b^{-8}/2`$ and $`2r(2r\log p_i+1)9L\le f`$. They control the loss of the good-type idempotent. | [Exact application](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L218-L237); chapter 02 lines 41–44 and 128–172. Read. $`r\le3x^5,\ L^2\le x^{.02}`$, so even $`414r^2L^2\le x^{11}\le f`$. With $`q_2\le b^{1/9}`$, $`1+2r\le b^{1/9}`$ and $`f\le b^{1/9}`$, the first term is $`\le2b^{-88/9}`$, and the displayed comparison follows for $`b\ge e^{10}`$. |
| Near-isometry and spanning | The main/id energy interval, $`2\le\lvert \delta_E\rvert _w\le b`$, $`1\le M\lvert \delta_E\rvert _w/(2\pi)\le b^{23}`$, $`N\le b^{60n}`$, and moment bounds applied to good source. Scalar and non-scalar estimates enter at different steps. | [Filling admissibility fields](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L725-L774), [manuscript B note](b-near-isometry-second-moment.md#the-translated-second-moment). Source for the unfolding. The field, level and ratio certificates are read. |
| Deep-level vanishing and row reach | At rank $`r`$, $`A=r^4`$, $`J=20(2r+1)^2`$, $`\beta=(\sqrt M)^{\lceil x\rceil}`$, $`R=\beta^{20A(f+1)}`$. Require $`8(r+1)^2<A,\ J<A,\ 2f(r+1)+2\le A`$, $`M\kappa_{\rm cusp}^2,\ 2000(r+\lceil20b\rceil+1)^6,\ f\le\beta`$, and $`R^{3r+2}\le(\sqrt M)^b`$ pointwise. | [Condition fields](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean#L128-L147), [actual application](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean#L682-L766). Read and derived below. $`J`$ is a local exponent, $`R`$ a real radius and neither is the global $`N`$ or $`m`$. |
| Coefficients of lower chain | $`3fmn_m^2\log M+fmn_m\log N<x^{60}`$ for the weak-datum size. For the empty cut set, the proof also uses the exact $`M`$-power from the cut, evaluated pairs and common clearing. | [Size statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L412-L433), audit (earlier editorial record). Read the numerical use. The seesaw identity and its support and Fourier inputs are owed in prose. |
| Prime sums and pointwise support | $`4u\le L`$ for prime sums at arguments $`\le a`$; $`(\log b)^6/m`$ is the power error at $`x`$, whereas the fixed-modulus inverse-log errors are evaluated at $`x_1`$. The extraction uses $`x^4fa\le\mathrm{mainAmount}`$. | Chapter 02 lines 479–517; [prime sums](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L205-L295), [one-sided reduction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L26-L154); [zero criterion](one-sided-zero-criterion.md). Read the scales and remainder uses. |
| Local gain and A(a) upper errors | $`2mfb\log N\le8faL^2u`$ puts $`N`$ into the $`c=1`$ slot; $`32u(1+u)\le L`$ controls the four-slot sum by $`\mathcal E=faL^3`$. Further comparisons absorb $`m`$ times the chain slack in $`\mathcal E/2`$ and $`32faL`$ in $`\mathcal E/2`$. | [Local errors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L342-L393), [chain errors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L290-L405), [A(a) manuscript](theorem-a-squared-norm.md#from-a-short-source-to-the-projected-target). Read the exact local comparisons and the coefficient $`32`$; the shift-to-Weyl estimate is a source theorem. |
| A(a) short forms, index and final rate | $`\lceil x_1\rceil x_1+\log N\le b`$, $`x^{99}+4\mathcal E+2b\le faL^4`$, $`f/(N-1)\le1/2`$, $`4/b^2\le1/2`$, and $`8faL^4+40\log(1+2b^2)\mathcal E\le faL^5`$. | [Short and enough](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L109-L137) · [Short norm and dimension](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L303) · [Final comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156). Read and derive below; the spans, integrality and index are mathematical inputs to the comparison. |
| Finite group size, ideal and unitary classes | $`\log G\le x^{32}`$ for the chosen finite group, $`\log h_E\le x^{30}`$ for ideals, and $`\log H_1\le x^{30}`$ for level-$`U(1)`$ classes. The odd-class comparison is $`4(q_1+t+3)^{27}\log2+\log h_E\le x^{2000}`$. The Galois-cohomology bound for odd classes is a distinct input. | Chapter 02 lines 230–251 for $`h_E`$; [group order](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L605-L624), [odd and unitary classes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L153-L223). Read the uses; source for the odd-class group estimate and the class-mass argument. |
| C clearing, Selmer and reciprocal-height budgets | $`B_0=\mathcal E/(mk)`$. For each finite set of rational primes the weighted projection and $`H_1`$ allowances together are $`\le B_0`$. The bound sums the local defect term and the polynomial errors explicitly in lines 248–255. The twist error itself is $`\le x^{999}\le x_1`$. | [Clearing budget](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L137-L255) and [regular family](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L517-L535); [assembly](milestone-20-assembly.md). Read and derive the absorption below. Local Selmer lengths and the common choice of twists remain supplied by their own declarations. |
| C trivial lift, test factor and comparison operator | $`x^{33}+8f\le B_0`$, $`fmb/k+3x^{34}\le B_0`$, $`x_1\le B_0`$. With $`A_0=fmbL^2`$, $`6x^{999}\le A_0/2`$ and $`3A_0+rB_0+10mx_1+6kB_0\le kLB_0`$. The last comparison cancels the signed direction term on both sides. | [Trivial-lift height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L469-L511), [test height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L860-L936), [comparison setup](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L443-L474), [combined height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L749-L766). Read and derive below. |
| C long forms and lattice completion | $`x^{99}+x^{202}b^2\le2x_1^2b^2`$, $`4(2x_1^2+b^{-1})\le b`$, $`m^2tx_1\le b`$ for the chain, $`2m^2tx_1\le b`$ for the completion. | [Long forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L91-L131) · [Chain and completion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L180-L250). Read and derive below. The two occurrences apply to separate costs. |
| Theta, character and terminal assembly | The weight and gap comparisons supply integral weights, the even-rank range and $`\mu_\tau=d_\tau+s_0`$ in the transport. The residue support, disjointness from its conjugate and the signed archimedean interval are required again after transport. | Chapter 02 lines 17–23, 37–40 and 343–363; [theta chapter](c-theta-averaging-identity.md) and [finite-moment input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L721-L748). Source for the moment and Weil steps. The queued full milestone 18 and the terminal deductions remain open. |

## Uniform certificates for the omitted files

**Filling.** Here $`r-k=m-1,\ n=m/2`$, $`f\ge x^{11}`$, $`f\le x^{12}`$, $`k\ge x^5/2`$. For example $`1000m^9\le512000x^{9/2}\le x^5/2`$. Also $`(200fk\,\mathrm{rd}_E)^{1000}\le(600x^{29})^{1000}\le x^{30000}\le b`$. The bound $`2^{-\varrho}\le b^{-6}`$ follows from $`(\sqrt x/2-1)\log2\ge6x^{1/100}`$. The same estimate with $`10L`$ instead of $`6L`$ gives the lower log instance at lines 448–455. The dimension condition $`(\varrho+1)2f\le2^{2\varrho}`$ reduces to $`\log(2f n)\le 2\varrho\log2`$, using $`f\le x^{12}`$, $`n\le\sqrt x`$. The cube and power chain follow from $`n\ge\sqrt x/2`$ and $`k\ge x^5/2`$. The proof uses $`b^{19}\le M\le b^{23}`$ with slack from the original $`b^{20}\le M\le b^{22}`$. The remaining basic constants in the filling record ($`5\le N,\ 1000\le b,\ \varrho+1\le b,\ k\le b,\ f\le b/1000,\ \mathrm{rd}_E\le b`$) follow from the same bounds. For the real-place gap comparison,

```math
10^{30}((r+k)^2\log(b^3))^3\le 10^{30}\cdot12^3 r^6 L^3<r^7,
```

since $`L^3\le x^{.03}`$ and $`r\ge x^5`$. Similarly $`3\kappa_0+\mathrm{columnCount}(1)\le6b+a<b^2`$, using the shifted weight bound; $`r+k+3a<b^3`$; and $`3\cdot20(r+k)^2+99r^2\le339r^2`$. These uses leave the estimates internal to the Bessel system in their named source proofs. Finally $`M|\delta_E|_w/(2\pi)\le b^{23}`$ follows from $`M\le b^{22}`$, $`|\delta_E|_w\le b`$, and $`2\pi>1`$, which supplies the stated filling requirement. [Filling local inputs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L155-L413) · [Filling record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L448-L524)

**Deep vanishing.** In the application $`A=r^4\ge x^{20}`$, while $`2f(r+1)+2\le 8x^{17}+2`$ and $`J=20(2r+1)^2\le980x^{10}`$. The conductor in the cusp constant is $`q_1`$. In the displayed cusp formula each of $`8fr\,\mathrm{rd}_E`$ and $`48r^6 f^2q_1`$ has power of $`x`$ at most $`29`$ and $`66`$ respectively before constants. Thus $`\kappa_{\rm cusp}\le x^{68}`$ and $`M\kappa_{\rm cusp}^2\le b^{23}`$. Since $`\lceil x\rceil\ge3`$ and $`\sqrt M\ge b^{10}`$, $`\beta\ge b^{30}`$, enough also for $`f`$ and $`2000(r+\lceil20b\rceil+1)^6\le 2000(24b)^6`$. The equality for $`R`$ supplies its power condition. For the grid level, cancel the common base $`\sqrt M>1`$ and check

```math
\lceil x\rceil\,20r^4(f+1)(3r+2)\le x^{39}\le b.
```

The first inequality uses $`r\le3x^5,\ f\le x^{12}`$. The exponent bound in the local pairing at line 755 likewise follows from $`4+(2m+2)\le\lceil x\rceil`$, $`r+1\le\sqrt M`$, and $`6\kappa_0\le\sqrt M`$. For lines 756–759 use $`\log\beta\le22xL`$, $`2r+1\le7x^5`$, obtaining $`10^{30}(1078x^{11}L)^3<x^{35}\le r^7`$. The two actual gap inputs then come from the gap lemma at the two ranks. Vanishing of the orthogonal form uses the separate deep-level theorem at lines 593–679. [Cusp constant](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/Cuspidality.lean#L77-L88) · [Deep grid application](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean#L682-L766)

## The level window in the second moment

Put $`F=\#\mathrm{BesselCoord}\cdot((k-1)!)^f`$, $`U_N(\theta)=m\log\bar\kappa+(m-1)\log(M\mathrm{rd}_E/2\pi)-\theta L`$, and $`w=\log N-U_N(\theta)`$. The exact ratio before approximation is

```math
\frac{\#\mathrm{BesselCoord}\,(N^k-1)^f\,\mathrm{mass}(E,k)}
{\mathrm{besselDegree}\,\mathrm{mass}(E,r)\,\mathrm{unipotentOrder}}.
```

The ratio uses mass at rank $`k`$ in the numerator. The source telescopes the mass factors, includes the exact unipotent order, and leaves $`0\le\log F/(fk)\le5L/4`$. The formal remainder bound is $`L/4`$ after division by $`fk`$, including at most the window width on its upper side. The $`2f/N`$ term bounding the correction from $`N^k-1`$ is covered by the separately reserved $`4f/N`$ in the mass estimate. [Bessel factor](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L195-L224) · [Mass-error reservation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FrameMass.lean#L42-L86) · [Window and ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L604-L724)

Using the source's conservative $`\log M\ge19L`$, the two stated outputs follow from $`19-\theta-1/4\ge11`$ and $`-\theta+1/4+5/4\le-6`$. Thus $`[15/2,31/4]`$ is sufficient at that error allowance. At $`\theta=15/2`$ the upper comparison reaches equality only in the comparison of the bounds. It does not quantify the actual error or impose a necessity claim on all prime windows.

Here is a direct check that the selected width fits. In the notation of lines 671–675, $`\lvert\log(M\mathrm{rd}_E/(2\pi))\rvert\le23L`$, $`\lvert\log(\sqrt{\mathrm{rd}_E}/(2\pi))\rvert\le L`$, and $`0\le\log\kappa\le L`$. The absolute residual before the other allowances is at most $`15fm^2L`$, using $`\varrho\le m/2`$. The other terms, before allowing for the window, total at most $`fm^2L+fmr/x+\log(1+b^{-9})`$. The combined bound divided by $`fk`$ is at most

```math
(16m^2/k)L+2m/x+1/(fk)\le L/16.
```

Indeed $`m^2/k\le8x^{-4}`$, $`2m/x\le4/\sqrt x`$, and $`L\ge10^8`$. Also $`\sqrt L\le L/16`$. Thus the chosen window plus these allowances is at most $`L/8`$, inside $`L/4`$. This calculation only supplies the size comparison after the degree and mass inputs. As an arithmetic consequence the same comparison even has room for any $`0\le w\le 3L/16`$ if those other inputs and all other uses of $`N`$ still hold.

## Theorem A and C error comparisons

Write $`\mathcal E=faL^3`$, $`B_0=\mathcal E/(mk)`$ and $`A_0=fmbL^2`$. In A the level slot uses $`m\log N\le30m^2L\le120xL\le4xL^2u`$. The four-slot harmonic bound reduces to $`32u(1+u)\le L`$, which follows from $`L\ge u^6,\ u\ge4`$. At ArchimedeanSize.lean 307–323 the slack is $`25fL(b+a/x_1+n_m r^{16})`$. Each of the three summands is at most $`b`$, since $`35x^{11/2}(3x^5)^{16}\le x^{87}\le b`$. Thus $`m`$ times the slack is at most $`75fm bL\le\mathcal E/2`$, using $`150m\le xL^2`$. The earlier comparison of each actual row with that slack is a separate input. The other displayed comparison is $`32faL\le\mathcal E/2`$, from $`L^2\ge64`$. The short-form estimate uses $`\lceil x_1\rceil x_1+\log N\le2x_1^2+30mL\le b`$, since $`x_1^{10^6}\le b`$, $`m\le2\sqrt x`$, and $`b\ge x^{10^{12}}`$. Next $`x^{99}\le b\le fa`$ and $`4L^3+3\le L^4`$ supply the short-norm allowance. In the final comparison $`4/b^2\le1/2`$, $`\log(1+2b^2)\le3L`$ for $`b\ge3`$, and $`8L+40\log(1+2b^2)\le128L\le L^2`$. After division by $`\mathcal E`$ this is the final bound. The two PNT terms at $`x_1`$ and their $`x`$-rate are as in chapter 02 lines 479–517. [Short-form use](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L303) · [Final error](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L130-L156)

In C, $`mk\le6x^{11/2}`$ and $`f\ge x^{11}`$ give $`B_0\ge b`$. The three polynomial and fixed-cutoff bounds $`x^{33}+8f\le B_0,\ 3x^{34}\le B_0/2,\ x_1\le B_0`$ now follow. Also $`(fmb/k)/B_0=m^2/(xL^3)\le4/L^3\le1/2`$. In the joined comparison, divide by $`kB_0`$:

```math
\frac{3 A_0}{k B_0}+\frac rk+\frac{10mx_1}{kB_0}+6
\le \frac{12}{L}+2+\frac{1}{10}+6\le L .
```

For the rational-prime clearing aggregate, the local-defect term in FitTwistsExist.lean 248 divided by $`B_0`$ is at most $`16\cdot10^6e^{180}/L^2\le1/2`$. This last inequality uses $`\log L\ge10^{12}C_0`$; the smaller numerical bound $`L\ge10^8`$ alone would be insufficient here. The remaining terms of line 249 total at most $`x^{4001}\le b/2`$, using $`\log G\le x^{32}, t=5r,\ x\ge e^{10^{14}}`$. For the bracket at lines 141–145 put $`h=r^8`$. The three terms are $`b\log M,\ \log((2b)!),\ 60h^6\log(b+30h^3)`$. They are bounded by $`22bL,\ 4bL,\ bL`$, respectively, since $`b+30h^3\le b^2`$ and $`120h^6\le b`$. This verifies the requested $`\exp(180)bL`$ bound for the bracket. The local defect counting theorem supplying the terms is a separate input. For the long forms $`x^{202}\le x_1^2,\ x^{99}\le x_1^2b^2`$, $`4(2x_1^2+b^{-1})\le b`$, and $`2m^2t x_1\le120x^6x_1\le b`$ follow from the two $`10^6`$ comparisons. These verifications keep the rank and local losses separate from the budget that absorbs them. [Prime allowance](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L232-L255) · [Joined error](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L749-L766) · [Long-form costs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L91-L131)

## Controls and coverage boundary

A matched control for the two level hypotheses takes $`L=1024,\ m=256,\ \log M=21L,\ \log N=5300L`$, checking $`20L\le\log M\le22L`$ and $`mL\le\log N\le30mL`$. The clean pair passes both. Swap just the two enclosures and both fail: $`21<256`$ and $`5300>22`$. This is a control for the coarse log-level predicates, independent of the existence of an admissible datum at these toy values. At the conservative ratio endpoint the margin above the upper target is zero for $`\theta=15/2`$ when the two allowances are saturated. Decrease $`\theta`$ by $`1/8`$ and the upper comparison fails by $`L/8`$. The latter checks direction and arithmetic in the envelope.

The prose rows above distinguish an examined comparison from a named input to it. The following appendix locates calls and candidates across the bound manuscript files. A physical-line search cannot infer the target proposition in a call of an implicit comparison lemma. It can also miss comparisons expressed on multiple lines, under an alias, or by a different tactic, so the 326 lines and the broader candidate pass are not the cardinality of all comparisons. The next declaration-level reading owes those instantiated propositions, each exact premise when it is stronger than the table, and the prose proofs for any downstream steps claimed without citation. The tally retains its present status. No changes to the manuscript chapter, queued draft bytes, or referee report accompany this file.

### Discovery method

The historical count is reproduced by searching the exact substring of_hasLogBound in all retained New/*.lean descendants apart from Reduction/Data, counting one code line per match after stripping comments and quoted strings. The unfiltered 336-line count loses ten comment-only matches. FillingData contributes 49 code lines (50 raw), DeepLevelVanishing 19 (20 raw). This is the criterion that reproduces the old count. The two files' main data interfaces are read above, including the comparisons expressed directly rather than through that helper. The outer scan considered all 48 top-level edition and queue markdown files and 200 distinct cited Lean files, with 367 Lean files in the union of the cited set and New. The second list is a conservative lexical supplement: among cited files it looks for a data scale/member and a comparison operator, interval test or inequality-style name on the same code line, excluding the first-list helper lines. It locates 1260 candidates in 63 files. The source trace, covers and queue contribute leads. A third pass found 638 math-span start lines pairing a scale token with a comparison. All 367 scanned Lean files matched the retained 72fead10 archive by bytes. Its SHA-256 is 55b10ac94709eb3e00a3841b6c4e46c0ba6eefca9bda1f8f815f3b9630cfc3cd. Reviewed-text archives were excluded as superseded versions. All numbered source paths are relative to the retained pin.

## Located lines

### Direct calls to the logarithmic comparison lemmas

Physical source lines, inclusive ranges, paths relative to `grh/src/New`. Several calls can share a line.

- `Congruences/FirstOrder/DenominatorBound.lean` — 76,89,111,354,356.
- `Congruences/FirstOrder/TraceRelations.lean` — 883.
- `Congruences/FitTwistsExist.lean` — 145,171,185,208,219,255,344,498,506,530.
- `Congruences/GaloisRepresentations/BaseLevelOfLabel.lean` — 196.
- `Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean` — 95,122,209.
- `Congruences/GaloisRepresentations/RowsFromEigensystems.lean` — 155,163,216.
- `Congruences/LocalLoss/CrystallineDefect.lean` — 73-74,194,234,257,311,338,412-414,443,460,509.
- `Congruences/Selmer/ClassSums.lean` — 269.
- `Congruences/Selmer/TwistingTheorem.lean` — 248,250,396.
- `Derivatives/Sharpness/BoundAttained.lean` — 366.
- `Derivatives/Sharpness/Cases.lean` — 684.
- `Derivatives/Sharpness/NearPairs.lean` — 258,391,455,457,461.
- `Derivatives/Vacuum/ShortVectors.lean` — 701,712,746,797.
- `Determinant/AuxiliaryForms/DeepLevelPoincarePeriod.lean` — 80,132.
- `Determinant/AuxiliaryForms/DeepLevelVanishing.lean` — 712,719,729-734,738,740-741,753-755,759,762-764,766.
- `Determinant/AuxiliaryForms/LastPath.lean` — 375,580.
- `Determinant/AuxiliaryForms/PathData.lean` — 59,234.
- `Determinant/AuxiliaryForms/SpanningForms.lean` — 187,246,284,318,378,458,756,792.
- `Determinant/AuxiliaryForms/Turns.lean` — 705.
- `Determinant/Chain/Moduli.lean` — 280-281,284.
- `Determinant/Twist/LongForms.lean` — 98,127,193,231,247.
- `OneLift/ComparisonOperator/ExchangeData.lean` — 372,375,377,436,440.
- `OneLift/ComparisonOperator/FirstFactors.lean` — 179-181,391,411,421,465-466,675.
- `OneLift/ComparisonOperator/GluingMaps.lean` — 602,620,634,696.
- `OneLift/ComparisonOperator/LineCoordinates.lean` — 425,427.
- `OneLift/ComparisonOperator/ProductsSpan.lean` — 155,158,162,237,377,379,382,527,881-882,901.
- `OneLift/ComparisonOperator/ThetaKernelEstimates.lean` — 641-642,654-656.
- `OneLift/HeckeValues/AlgebraicPartIntegrality.lean` — 163,234,351.
- `OneLift/HeckeValues/AlgebraicPartSize.lean` — 95,103,130,153,423,509.
- `OneLift/HeckeValues/TwistedValueHeights.lean` — 223,718,727,873,880,936.
- `OneLift/LiftVolumeHeight.lean` — 466,765.
- `Reduction/MainInequality.lean` — 144,151.
- `Reduction/PrimeSums.lean` — 144-146,209,225,238,256,291.
- `Reduction/ShortAndEnough.lean` — 123,136,283,292,395,422,429.
- `Spanning/Bessel/FillingData.lean` — 160,164,187,196,201-203,223,240,264,267-270,287,294,303,351,354,373-375,387-389,397,408-409,413,455,481,501,504,507-510,513-524.
- `Spanning/Multiplicities/EqualMultiplicities.lean` — 259,261.
- `Spanning/SecondMoment/SpanningTheorem.lean` — 77,104,226-228,230,233,308,348,354.
- `Spanning/Unfolding/FillingAdmissible.lean` — 66,166,190,215,675,685,711-712,735,763,766.
- `Spanning/Unfolding/FrameMass.lean` — 59,71-72,89,133-134,150-151,180-181,223-224.
- `UpperBound/Divisibility/ChainDatumExpansion.lean` — 369,431.
- `UpperBound/Divisibility/ColengthAtLevel.lean` — 281.
- `UpperBound/Divisibility/HeckeEdges.lean` — 602.
- `UpperBound/Divisibility/JetExponent.lean` — 170,216-217,229,231,275,287,353,355,401,489,522,545,547.
- `UpperBound/Divisibility/LocalDivisibility.lean` — 310,429,479.
- `UpperBound/Divisibility/MarkOperator.lean` — 65,67,75-76,103,129.
- `UpperBound/Divisibility/MarkedPrimes.lean` — 199-200,539,543,548,554.
- `UpperBound/Divisibility/ValuationAtLevel.lean` — 213.
- `UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean` — 653-654.
- `UpperBound/Kernels/DefiniteKernelSize.lean` — 218,273.
- `UpperBound/Objects/Columns.lean` — 713.
- `UpperBound/Objects/LiftChains.lean` — 523,564,581,599,618.
- `UpperBound/Objects/Parameters.lean` — 333,444,462,674,766,856.
- `UpperBound/Objects/Rows.lean` — 500,724,820.
- `UpperBound/Size/ArchimedeanSize.lean` — 79,113,163,193,246,295,321,323,405,561,563.
- `UpperBound/Size/Estimates.lean` — 88,98,118,161,203,237,280,282,312,382,386,393.
- `UpperBound/Size/ShortColumns.lean` — 957-958,992.

### Additional explicit comparison candidates in the cited files

Paths are relative to `grh/src`. The numbers locate candidate lines for a later declaration-level audit. They can include positivity checks, generic estimates and references to an already indexed bound. Where a comparison crosses a line break without its data symbol, use the surrounding declaration.

- `Lib/Weil/MixedModel/IsotropicSplitting.lean` — 653.
- `New/Congruences/FirstOrder/DenominatorBound.lean` — 63,125-126,137,308,351-352,355,357,486,506,514,557,628,1277,1285,1292,1299.
- `New/Congruences/FirstOrder/RibetElement.lean` — 116-118,123,127,297,323,367,410.
- `New/Congruences/FirstOrder/TraceRelations.lean` — 75,78,85,90,93,141,144,147,150,152,163-165,167,169,175,177,182,189,642,717,725,731,741,751,969,977.
- `New/Congruences/FitTwistsExist.lean` — 91,93,95,98,100,119,142,149,162,169-170,183,205,217,223,248,253,529.
- `New/Congruences/GaloisRepresentations/AttachedRepresentations.lean` — 217-218,226.
- `New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean` — 73,77,80,92,95,98,101,103,105,107,124-125,130-131,137,161,181-182,184-185,206,215,217.
- `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean` — 91,445-446,592,672,674.
- `New/Congruences/LocalLoss/Basic.lean` — 89,93-95,97,107-108,257.
- `New/Congruences/LocalLoss/CrystallineDefect.lean` — 65-67,72,81-83,91,177,193,198,204,232,256,309,312,315-316,329,331,333,335,339,353,355,357,359,362,364,371,407,410,438,441,444,446,454,496,501,507,558.
- `New/Congruences/Selmer/TwistingTheorem.lean` — 245,247,249,253,318.
- `New/Derivatives/Field/ChosenPlaces.lean` — 290,430,433,436,438,451.
- `New/Derivatives/Sharpness/BoundAttained.lean` — 231,290,295,333,336,349,352,364,382,384,406,422.
- `New/Derivatives/Sharpness/Cases.lean` — 272,302,304,309,315,317,321-322,330,347,349,361,364-365,404,407,411,417,421,423,426,429,444,462,465,490,492,504,507,512-514,546,596,624,661,663,682.
- `New/Derivatives/Sharpness/NearPairs.lean` — 94,117,159,171,190,257,264,267-268,270-273,284,289,321,360,367,369-370,384-385,387-388,390,394,398,404-405,413-414,422-423,425,428,440,442,444,449,451,454,456,458-459,462-463,466.
- `New/Derivatives/Vacuum/ShortVectors.lean` — 698,700,711,715,717-718,727,734,740,744,758,764,768,790,794,800,802.
- `New/Determinant/Chain/Moduli.lean` — 277,313.
- `New/Determinant/Chain/NormOfChain.lean` — 176,256,273.
- `New/Determinant/Twist/FitTwists.lean` — 134,136,145,167,200,212.
- `New/Determinant/Twist/LongForms.lean` — 50,97,120,122,124,126,129,131,215,217,227,239,243,246.
- `New/OneLift/ComparisonOperator/ExchangeData.lean` — 164,455,457,544,552,554,556.
- `New/OneLift/ComparisonOperator/GluingMaps.lean` — 92,98,107,123,126,138,146,150,339,575,580,589,592,599,607,614,617,619,630-632,652,654-655,675,679,689,694,722,728,771,777,784,788,869,893.
- `New/OneLift/ComparisonOperator/ProductsSpan.lean` — 114,118-119,142,148-149,160,221,227,336-337,344,370,376,521-523,534,602,617,635,643,685-686,864,879,900,903,905-906.
- `New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean` — 634-635,639,643-644,653,660,671-672,687,702,704,706,710,715,729,761,787,805,809,826,842,846,855,859,884,900,904,981,985,993,1037,1044,1047.
- `New/OneLift/ComparisonOperator/ThreeExchanges.lean` — 94,97,102,108,116-117,124,126-127,145,154,171,759.
- `New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean` — 90,232.
- `New/OneLift/HeckeValues/AlgebraicPartSize.lean` — 90,93,116,124,141,147,149,152,157,159,289-290,313,342-343,358,374-375,408,421-422,451-454,456,458,477-478,486,490,492,496,498,506,512.
- `New/OneLift/HeckeValues/TwistedValueHeights.lean` — 469-470,675,703,716,719,724,747,868,881,919,992.
- `New/OneLift/LiftVolumeHeight.lean` — 194,430,445,449,451-453,459,462,472,504,508,517,523,685,710,751,757,763.
- `New/Reduction/Data/Existence.lean` — 739,806,886,902-905,920.
- `New/Reduction/Data/LevelAndTwists.lean` — 57,65-66,69-70,73,80-81,88,91,97-99,103-105,109-110,114-115,120,131-132,161,172,187,212,214,228,234,237,244-245,253.
- `New/Reduction/Data/Magnitudes.lean` — 78-82,120,175,179,183,193,210,230,233,338,341,346,361,369,377,381,421-422,426-427,445,453,458,480,483,490,500,504-505,508,517,522,527,532,537,542,576,596,598.
- `New/Reduction/Data/Sizes.lean` — 46,52,58,63,69,71,74-75,87-89,93,103,116,119,125,129-130,146-147,151,156,161,170,182-183,191,194,206,213,221,232.
- `New/Reduction/MainInequality.lean` — 88,92-93,105,122,128,135,139,146,153,156.
- `New/Reduction/OneSidedBound.lean` — 34,38-41,44,47,49-50,57,66,75-76,136-138,148-149.
- `New/Reduction/PrimeSums.lean` — 158,187,189,192,198-201,206-208,212,215,218,223,235,237,239,246-247,269,272,276,278,280,289.
- `New/Reduction/ShortAndEnough.lean` — 49,57,112-113,115,117,119,122,128,140,148,164,280,282,351,394,396,398,412-413,418-419,423,433-434,436,451-452.
- `New/Spanning/Bessel/FillingData.lean` — 156-157,161,171,179,181,184,191,194,200,205,212-213,222,236,284-285,291,300,350,364,393,398,436,452,483.
- `New/Spanning/Multiplicities/EqualMultiplicities.lean` — 260.
- `New/Spanning/SecondMoment/SpanningTheorem.lean` — 94,105,222,229,232,234,248,296-297.
- `New/Spanning/Unfolding/FillingAdmissible.lean` — 158,164,181-182,187,189,196,199,208,211,214,217,220,287,291,294,304,308,443,457,461,463-465,475,498-499,503,506,525,554,585,631,635-639,643-644,652-653,655,666-667,673,696,702,704,709,713,725-727,734,736,738-739,762.
- `New/UpperBound/Divisibility/ChainDatumExpansion.lean` — 198,204,208,213,274,342,368,430.
- `New/UpperBound/Divisibility/ChainValuation.lean` — 164,218,230,254,361,389.
- `New/UpperBound/Divisibility/ColengthAtLevel.lean` — 103,112,275,279,285,287.
- `New/UpperBound/Divisibility/HeckeEdges.lean` — 789.
- `New/UpperBound/Divisibility/JetExponent.lean` — 101,119,143,148,152-153,156,169,181,193-194,207-208,212,215,221-222,228,236-239,245,248,258,272-274,276,285,298,302,309-311,316,320,329-331,334,342,345,354,373,375,386-387,393-394,397,399,417,421,432,457,483,485,487,504,507,519,526,533,535,542,546,550.
- `New/UpperBound/Divisibility/LocalDivisibility.lean` — 195,203-204,207,213,229-230,260,265,267,275,281,296,298-299,301,303,306,316,323,367,440,467-468,472,499,501.
- `New/UpperBound/Divisibility/MarkOperator.lean` — 57,59,71,77,85-86,90-92,97-98,101,112,117-118,121-123,127,134,396,402.
- `New/UpperBound/Divisibility/MarkedPrimes.lean` — 120,123,127,129-131,136,230,235,277,314,523,532,552.
- `New/UpperBound/Divisibility/ValuationAtLevel.lean` — 62,71,157,209,333-334,341,411,426-427,492,554.
- `New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean` — 130,458,558,608,618-619,621,650,655,718,728-730,776,903,1002.
- `New/UpperBound/Objects/Columns.lean` — 659,690-691,702-703.
- `New/UpperBound/Objects/LiftChains.lean` — 478,482,520,526,529,536,548,577,595-596,598,605,607,610,612,615.
- `New/UpperBound/Objects/RowChain.lean` — 82,86,92,105,113,134,242.
- `New/UpperBound/Objects/Rows.lean` — 68,70,171,185-186,196,248,254,261,270,471,487-488,531,541,549,554,560,562,566-567,583,586,603,636,640-641,646-647,650,652,656-657,659,677,728-729,744,749,772,815,819,866.
- `New/UpperBound/Objects/Weights.lean` — 58,77,120,122,136,147,157,159,161,163,187,192,196,203,213,220,232,236,244-245,252,266,279,295,301,306,315,318,321,324,330,336,343,362,380,391,400,414,418,425,430-431,435,451,453,460,498,504,535,545,549-550,554,598.
- `New/UpperBound/Seesaw/Cut.lean` — 35,73,100,127,133,140,149,157,166,173,182,199,212,235,246,252,258,274,294,321,356.
- `New/UpperBound/Seesaw/GoodDatum.lean` — 147,167,421,494,547.
- `New/UpperBound/Seesaw/SeesawIdentity.lean` — 186,201,251,260,275,290,310,331,364-367,415,514,521.
- `New/UpperBound/Seesaw/UnfoldingStages.lean` — 569,598,611,618,623,629,638,649,657,665,691,717,762,808,819,839,872,911,1016,1044,1048,1073,1108.
- `New/UpperBound/Size/ArchimedeanSize.lean` — 75,78,80,84,106,110-111,114-115,117,122,131,133-134,192,194,196,199,227,239,241,291,293-294,298,308,310,318,320,325-326,339,375,378-379,382,389,393,398,404,408,412,419,528,557.
- `New/UpperBound/Size/Estimates.lean` — 74,78-80,84,92-93,107,111,154,156,177,192,197,200-202,235,249,251,279,281,292,304-305,310,330,334,343,352-353,361,364,372,374,385,392.
- `New/UpperBound/Size/ShortColumns.lean` — 87,556,608,646,811,813,823,870,879,881,888-889,924,936,945,955-956,959,983-984,991.

The working edition’s internal manuscript line index is omitted here. The code locations above refer to the pinned Lean revision.
