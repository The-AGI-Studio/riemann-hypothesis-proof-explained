# Can every choice be made at once?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[The signed inequality](school-inequality.md) has many conditions. Imagine getting permission for a trip on Monday and transport on Tuesday. Knowing that each exists does not get us there. In this calculation x is fixed first. For **each** sufficiently large integer x we need one collection satisfying every condition. Below we build the collection using named inputs and show how the choices fit. The advanced inputs themselves remain obligations for a completely elementary proof.

## Step 6. Choose the sizes

Fix $`q_0=18480`$, a prime $`d\equiv9239\pmod {18480}`$, and any requested tolerance $`\varepsilon>0`$. Congruence means equality of remainders on division. Fix

```math
\eta=\min(1/200,\varepsilon/6),\quad W=x^{\eta/6},\quad x_1=\lfloor\exp W\rfloor .
```

Then $`0<\eta<1/100`$ and $`6\eta\le\varepsilon`$. Round $`\sqrt x`$ up to a power m of 2 and $`x^5`$ up to a power r of 3. Round an exact power to itself. The preceding powers were too small. Thus $`\sqrt x\le m<2\sqrt x`$ and $`x^5\le r<3x^5`$ for large x. If $`m=2^j`$, set $`s_0=22j`$. Then $`2^{s_0}=m^{22}\ge x^{11}`$. Set $`k_0=r+1-m`$ and $`t=5r`$. This $`k_0`$ is the source rank, distinct from the number of moves.

Take the first power l of 3 strictly above $`27s_0`$, so $`l\le81s_0`$. Set

```math
A=3l\,2^{s_0},\quad q_1=q_0 A,\quad q_2=(q_0d)^{s_0+6}.
```

Use the field K obtained by adjoining $`\sqrt{-d}`$ to the fractions, then adjoin a primitive $`q_1`$-th root of unity to get the field E. A primitive root here returns to 1 after exactly $`q_1`$ multiplications. The field results identify the infinite places, ways of reading E up to conjugation, with unit classes modulo $`q_1`$ using a fixed reading of K. They give $`f=3840A`$ places, including A above 1 modulo $`q_0`$. Indeed $`18480=2^4\cdot3\cdot5\cdot7\cdot11`$. Removing multiples of each prime gives $`8\cdot2\cdot4\cdot6\cdot10=3840`$ units. The extra factors in A are only 2 and 3, so every old unit lifts in A ways. The field identification is an import.

Choose b as the first multiple of $`q_1x_1`$ strictly above $`\exp(W^6)`$. Put $`L=\log b`$ and $`a=xb`$. For sufficiently large x,

```math
W-1\le\log x_1\le W,\qquad W^6<L\le W^6+1 .
```

For the first inequality, rounding down retains at least half when the original is at least 2 and $`\log 2<1`$. For the second, $`q_1`$ is at most a constant times $`x^{11}\log x`$ by the bounds above. Thus $`\log(q_1x_1)\le 12\log x+W\le W^6`$ eventually. Rounding up adds at most one multiple, so at most doubles the size. In particular $`L\ge128`$, $`L\le2x^\eta`$, $`\log x_1\ge\sqrt W=x^{\eta/12}`$ and $`x^{10^6}\le x_1,\ x_1^{10^6}\le b`$ eventually. For the last two compare $`10^6\log x`$ with $`W-1`$ and $`10^6 W`$ with $`W^6`$. Also $`L^{100}\le2^{100}x^{1/2}\le x`$ eventually. A fixed positive power beats any fixed power of log x. To check this put $`y=\log x`$ and use $`\exp(cy)\ge(cy)^{j+1}/(j+1)!`$ for fixed $`c>0`$, integer $`j\ge0`$, then divide by $`y^j`$.

## One set that works for every small prime

Our special places must lie over $`-1`$ and avoid two simultaneous ratios given by different small powers of the same prime. Here is how to choose them before knowing which prime will test them.

Take a fixed positive integer p so large that $`2^{s_0},q_2^2\le W^p`$ eventually. Such a p exists since $`s_0`$ grows at most like a constant times $`\log x`$, so both quantities are bounded by fixed powers of x. Set $`J=2l`$. Eventually $`J^p\le W,\ 3l p 2^p\le W`$ by the same powers versus logs comparison. Also $`2l(k_0t+1)<2^{s_0}`$, since the left is at most a constant times $`x^{10}\log x`$ and the right at least $`x^{11}`$.

Choose H as the largest power of 2 with $`H^p\le2^{s_0}/W`$. It exists since the ratio is eventually above 1. We have $`H\le W,\ (JH)^p\le2^{s_0}`$ and $`2^{s_0}<2^p H^p W`$ by testing twice H.

List all p-tuples of digits from 0 to $`H-1`$. They have at most $`pH^2`$ different sums of squares since the greatest sum is $`p(H-1)^2`$. Keep one sum shared by at least $`H^p/(pH^2)`$ tuples. Otherwise adding the counts would give fewer than the original $`H^p`$ tuples. Encode each as an integer e in base $`JH`$, exactly as digits 3 and 7 in base ten encode 37. Denote the set of codes by C.

If $`(v+w)e_2\equiv v e_1+w e_3\pmod {2^{s_0}}`$ with positive integer weights and $`v+w\le J`$, every weighted digit is below the base. No carrying takes place and both sides lie below $`2^{s_0}`$. Equality holds in each digit. For digits a and c at the ends, the weighted mean of their squares minus the square of their weighted mean is

```math
{va^2+wc^2\over v+w}-\left({va+wc\over v+w}\right)^2
 ={vw(a-c)^2\over(v+w)^2}.
```

Multiply out to check. Summed over all positions, the left side vanishes since the three sums of squares agree. Every right side is nonnegative, so each vanishes. The endpoint digits coincide and the middle ones equal them. Hence all three codes are identical.

Put $`g=1+3lq_0`$. Use the places with labels $`-g^e`$ modulo $`q_1`$ for $`e\in C`$. All are units over $`-1`$. Exactly four factors of 2 divide $`g-1`$. For an odd positive exponent the geometric sum factor is odd. Each squaring adds exactly one factor of 2, because every intermediate power is 1 modulo 4 and adding 1 gives 2 modulo 4. The first return to 1 modulo $`2^{s_0+4}`$ therefore occurs at exponent $`2^{s_0}`$. All our codes give different places. Their number B satisfies

```math
A=3l\,2^{s_0}<3l\,2^p H^p W\le B(3lp2^p)H^2W\le BW^4\le BL .
```

We used $`B\ge H^p/(pH^2)`$. This supplies exactly the ratio $`A/B\le L`$.

## Why the chosen set passes the ratio test

Fix any prime $`\ell\le k_0t`$. Remove all its factors from the modulus $`q_1`$. Suppose there are three selected places, repetitions allowed, with ratios of the second and third to the first equal to $`\pm\ell^i,\pm\ell^j`$ in the remaining modulus, $`0<i<j<l`$.

* For 2, the remaining modulus includes $`3l`$. All ratios equal 1 there. Squaring gives $`4^i\equiv1\pmod{3l}`$. The first return is at l. Indeed 4 minus 1 has one factor of 3. Cubing a number X equal to 1 modulo 3 adds one such factor because $`X^2+X+1`$ is 3 modulo 9. Other prime exponents add none by the geometric sum modulo 3. Thus i would have to be divisible by l.
* For odd $`\ell`$ the modulus still includes $`2^{s_0+4}`$. Square both equations to remove signs, raise the first to j and second to i, and equate. The powers of g imply

```math
2j e_2\equiv2(j-i)e_1+2i e_3\pmod {2^{s_0}} .
```

The positive weights sum to $`2j\le J`$. Thus all codes agree and $`2^{s_0+4}`$ divides $`\ell^{2i}-1`$. In $`(\ell-1)(\ell+1)`$ one factor contains exactly one 2, and the other contributes a power of 2 at most $`\ell+1`$. Starting from $`\ell^2\equiv1\pmod8`$, each doubling of the exponent adds one 2 and an odd power adds none as before. The entire power of 2 dividing $`\ell^{2i}-1`$ is at most $`2i(\ell+1)<2l(k_0t+1)<2^{s_0}`$. Impossible.

Give the B special places weight b and all others $`xb/x_1`$. This is an integer since $`x_1`$ divides b. It lies between 1 and b since $`x\le x_1\le b`$.

## The two level primes and the final prime

We import a theorem on finding primes. For this modulus $`q_2^2`$ and sufficiently large W, each required interval $`[U,U+W]`$ with $`W\le U\le W^{p+7}`$ contains the logarithm of a prime equal to 1 modulo $`q_2^2`$. It is essential here that the theorem allows this **changing** modulus. Our modulus is a power of the fixed number $`q_0d`$ and is at most $`W^p`$. All starts up to $`24mL`$ fit since $`m\le2^{s_0}\le W^p`$ and $`24(W^6+1)\le W^7`$ eventually.

The field K has a fixed finite number h of ideal classes. Think of a label for each ideal, with multiplication of labels, a neutral label for principal ideals and inverse labels for conjugate ideals here. This description uses the ideal theory of an imaginary quadratic field.

Choose $`h+1`$ windows starting at $`10L+2jW`$ for $`j=0,\ldots,h`$. They are disjoint and end before $`11L`$ since $`(2h+1)W\le L`$ eventually. Take a prime from each. Each splits in K by the field and congruence conditions. Take one prime ideal over each. Two must have the same label. Name their distinct rational primes $`p_0,p_1`$. Multiply the first ideal by the conjugate of the second. Its label is neutral, so one integral element $`\alpha`$ generates it. Norm multiplicativity gives $`\alpha\bar\alpha=M=p_0p_1`$. The positive sign follows from taking a complex number times its conjugate.

Write $`\bar\kappa`$ for the geometric mean of the weights, and $`\rho`$ for the root discriminant of E, a measure of its arithmetic size. We import $`1\le\rho\le q_1d\le b`$. Define

```math
U_N=m\log\bar\kappa+(m-1)\log(M\rho/(2\pi))-(15/2)L .
```

Since $`b^{20}\le M\le b^{22}`$ and $`1\le2\pi\le b`$, the middle logarithm lies between $`19L`$ and $`23L`$. The first log lies between 0 and L. Thus $`mL\le U_N\le24mL`$, using $`19(m-1)-15/2\ge m`$ for $`m\ge2`$. Take the window beginning at this exact $`U_N`$. Its prime N has $`\log N\le U_N+W\le U_N+\sqrt L`$ and $`N\ge b^m`$. N is 1 modulo 4. The two-square theorem supplies integers v and w with $`N=v^2+w^2`$. As 4 divides $`q_1`$, E contains i, so $`v+iw`$ times its conjugate gives N. Also $`f\le x^{12}\le b`$ eventually and $`m\ge10`$, hence $`f/(N-1)\le b/(b^{10}-1)\le b^{-8}`$.

All of this uses a single x and the same field, places, weights and primes. The formal data construction also needs the different, discriminant, class number, levels and the remaining large-scale comparisons. These are imported in the [field chapter](milestone-02-field-places-levels.md). The passage from an admissible tuple to the full record must preserve the witnesses. Least choices agree by uniqueness, since two least values are each at most the other. The exponent is fixed by $`2^{s_0}=m^{22}`$. The field construction keeps the same set and norm witnesses. Take the maximum of the finitely many eventual thresholds, with the window and sparse-set statements uniform over their test ranges. This proves compatibility **conditional on those results**. We do not have a school proof of every field or lift hypothesis.

## Step 7. Return to the prime sum called input A

Recall [the exact centring](school-centring.md). For $`q=1,q_0`$, give a prime power $`p^j\equiv1\bmod q`$ weight $`\log p`$ times 0, 1 or 2 according as its residue modulo d is a nonzero square, zero or a nonsquare. Other integers get zero. Multiply each weight through Y by $`1/n-1/Y`$ at the integer n and sum. Call the sum $`U_q(Y)`$. Subtract $`\log Y/\varphi(q)`$ and the exact constant from that chapter to obtain $`R_q(Y)`$. Here $`\varphi`$ counts unit classes.

In the geometric argument R is the **total** remainder. The finite prime sum identity gives

```math
R=a\{B(R_{q_0}(x)-R_{q_0}(x_1))+A R_1(x_1)\}.
```

With $`a,B,m>0`$, divide and rearrange first, without any absolute value on R.

```math
R_{q_0}(x)=R/(aB)+R_{q_0}(x_1)-(A/B)R_1(x_1).
```

The previous lesson gives $`R/(aB)\le10(f/B)L^4/m\le10\cdot3840 L^5/m`$. For the two terms at $`x_1`$ use the separate fixed-modulus theorem and the [tail calculation](input-a-centring-20261228.md). Take an integer $`J\ge24/\eta`$ and the larger of its two thresholds. Since $`\log x_1\ge x^{\eta/12}`$, each absolute error is at most $`(\log x_1)^{-J}\le x^{-2}`$. Only those two errors need absolute values.

Combine the bounds and use $`L\le2x^\eta,\ m\ge\sqrt x`$.

```math
R_{q_0}(x)\le10\cdot3840\cdot32 x^{-1/2+5\eta}+x^{-2}+2x^{\eta-2}
 \le1228803 x^{-1/2+5\eta}.
```

The last two exponents are each at most $`-1/2+5\eta`$. The coefficient is larger than in the earlier draft, but the exponent is smaller at the same scale. This gives the same final assertion.

For a real $`Y\ge1`$, let x be the first integer at least Y. All scores are nonnegative. Increasing Y to x increases every old weight factor and adds only nonnegative terms. Thus $`U_q(Y)\le U_q(x)`$. Subtract the two centring expressions. The constants cancel, giving

```math
R_{q_0}(Y)\le R_{q_0}(x)+\log(x/Y)/3840
 \le R_{q_0}(x)+1/(3840Y).
```

Indeed $`x/Y\le1+1/Y`$ and $`\log(1+t)\le t`$ for $`t\ge0`$ by $`\exp(t)\ge1+t`$. The exponent $`-1/2+5\eta`$ is negative and exceeds $`-1`$. Hence $`x^{-1/2+5\eta}\le Y^{-1/2+5\eta}`$ and $`1/Y\le Y^{-1/2+5\eta}`$. Once $`Y^\eta\ge1228804`$ we obtain

```math
R_{q_0}(Y)\le1228804 Y^{-1/2+5\eta}\le Y^{-1/2+6\eta}\le Y^{-1/2+\varepsilon}.
```

This is conditional input A for every fixed admissible d and every positive tolerance, eventually in Y. It gives no lower bound, no uniform threshold in d and no proof here of the later steps about zeros.

## Step 8. Which lessons are still needed?

[The guide to the exact sources and unfinished proofs](forms-bridge-20261228.md) separates what we have just deduced from the work still needed. An effective check is to try explaining why the average overlap bound holds for the actual functions, why the local matrices serve every allowed twist, or why the prime window works as its modulus grows. If the answer is only the name of a theorem, the school explanation still owes that proof.
