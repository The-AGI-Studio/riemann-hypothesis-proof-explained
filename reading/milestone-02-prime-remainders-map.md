# Source map for the prime remainder at two cutoffs

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Chapter SHA-256 `e7822703ae59c87c41a133d2c86e93ff45574bc679fe3e23758e2765ea18ba80`
Formal source `lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`.
The chapter takes the admissible datum from the construction. It derives the
finite identities, pointwise inequalities and substitution, taking the main
inequality and the fixed-modulus prime number theorem as named inputs.

| Use | Pinned source | What it supplies |
| --- | --- | --- |
| One datum and two scales | [Existence.lean 890–923](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L923) | Fix the parameters and exponent before the integer cutoff. One witness supplies the places, levels and both analytic scales. |
| Scale, rank and selected-place count | [AdmissibleData.lean 96–137](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L96-L137) | The inequalities hold on the same datum, with $`A\le BL`$ at the selected set. |
| Two weights and $`a=xb`$ | [Magnitudes.lean 86–117](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L86-L117) | The two exact real weights and the integral scales used to define the finite sum. |
| Ranks and constant comparisons | [Magnitudes.lean 53–85](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L85) | Use $`\phi\le C_0`$ and the primitive log comparisons. |
| Coprimality and odd prime | [FieldsAndPlaces.lean 136–192](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L136-L192) | Supply fixed $`d\ne2`$ and $`\gcd(d,q_0)=1`$ via the tower modulus. |
| The place action | [FieldsAndPlaces.lean 449–470](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L449-L470) | Class $`-1`$ for the place of $`-n`$ singles out class one for $`n`$. |
| Remainder normalization and Mertens bound | [PrimeError.lean 52–115](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L52-L115) | Keep $`c_q`$, $`0\le\lambda_q\le2\Lambda`$ and the factor 2 in the floor estimate. |
| Positive-part identity and counts | [PrimeSums.lean 36–108](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L36-L108) | Endpoint $`n=z`$ vanishes. The cardinality is $`B`$ in class one and zero otherwise. |
| Signed replacement and centering | [PrimeSums.lean 110–182](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L110-L182) | Terms are $`+A R_1(x_1)`$, $`+B R_{q_0}(x)`$, $`-B R_{q_0}(x_1)`$. The average uses all $`f`$ places. |
| Uniform pointwise bound | [PrimeSums.lean 184–229](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L184-L229) | For arguments up to $`a`$ inclusive, prime powers at or above $`x_1`$ vanish and $`4u\le L`$. |
| Grouping by rational prime | [Estimates.lean 58–127](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L58-L127) | The supported sum supplies the local gains with $`2\log p`$. |
| Period input | [LevelAndTwists.lean 184–195](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L184-L195) | The period is positive with $`1\le\Omega^{-1}\le x^{13}`$. |
| Principal level size | [Magnitudes.lean 503–531](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L503-L531) | The two prime windows bound $`M`$. |
| Direction and main amount | [PrimeSums.lean 231–295](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L231-L295) | Jet, direction and positivity. The chapter spells out the rank inequality after canceling $`bA`$. |
| Upper gain sign | [ArchimedeanSize.lean 143–184](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L143-L184) | The archimedean upper estimate uses $`H_{\rm main}-m\,\mathrm{rem}`$. |
| Short forms | [ShortAndEnough.lean 243–270](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L243-L270) | The upper norm exponent keeps the same signed remainder. |
| Lower long forms | [LongForms.lean 177–217](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L177-L217) | The lower estimate uses the same $`H_{\rm main}`$. |
| Main inequality | [MainInequality.lean 82–156](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L82-L156) | Only the sign of the main amount plus loss is needed in the dimension comparison. The resulting remainder input is signed. |
| Extraction | [OneSidedBound.lean 27–67](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L27-L67) | Divide by $`aB>0`$, recover the signs, retain the totient and add the sixth log power. |
| Fixed-modulus analytic input | [PrimeNumberTheorem.lean 178–228](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L178-L228) | The local zero-free region and Tauberian theorem give the inverse-log estimate for each of the two fixed moduli. |
| Integer output | [OneSidedBound.lean 69–154](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L69-L154) | The two absolute errors at $`x_1`$ are at most $`x^{-2}`$. The power bound at $`x`$ has coefficient $`64\phi+3`$. |
| Real cutoff and criterion | [OneSidedBound.lean 157–181](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L157-L181) | The floor estimates cost $`26/Y`$ and a factor 2. |
| Eventual real bound | [OneSidedBound.lean 197–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L235) | Absorb $`128\phi+32`$ with an extra exponent $`\delta`$. |
| Handoff to zero exclusion | [OneSidedBound.lean 237–264](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L237-L264) | The criterion calls this one-sided input with $`\varepsilon=\beta-1/2`$ for its chosen intermediate abscissa $`\beta`$. |

The printed counterpart is Liu, Definition 4.1, Corollary 6.2, Theorem 6.6,
Theorem 8.14, Lemma 9.1, Proposition 9.2, Theorem 9.4, Proposition 9.5 and
Theorem 9.6. [Definition](https://hexagonmath.org/pdf/2611.01236v1#page=15)
· [Analytic input](https://hexagonmath.org/pdf/2611.01236v1#page=23)
· [Finite identity](https://hexagonmath.org/pdf/2611.01236v1#page=34)
· [Division and real cutoff](https://hexagonmath.org/pdf/2611.01236v1#page=37)
