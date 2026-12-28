# An upper bound at fourth powers suffices

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working mathematical note, 28 December 2026. This is a separate derivation of the real-cutoff step for [input A](RH-ORIGINAL-REDUCTION-20261228.md). It preserves the sign of the estimate. Its proof uses positivity of individual weights and an elementary inequality for the logarithm. No bound on prime counts in short intervals is needed for this step. No novelty or formal verification is claimed.

## 1. Check the definition before interpolating

Fix $`q=18480,\ h=\varphi(q)=3840`$, and a prime $`d\equiv9239\pmod q`$. Since $`q-2\cdot9239=2`$ and 9239 is odd, $`d`$ is odd and prime to q. Keep d fixed. For $`x\ge1`$ write

```math
w_n=\mathbf1_{n\equiv1\bmod q}\Lambda(n)(1-(n/d)),\qquad
 R(x)=\sum_{1\le n\le x}w_n(1/n-1/x)-\log(x)/h-c_d.
```

Here $`\Lambda(n)=\log p`$ at positive powers of primes p and zero otherwise. The Legendre symbol belongs to $`\{-1,0,1\}`$, so $`w_n\ge0`$.

The shorter formalisation defines [chiK, quadTwist and entireL](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/NumberTheory/ImaginaryQuadraticField.lean#L58-L69) with precisely this symbol, the product character at level $`qd`$, and the principal pole removed by multiplication by $`s-1`$. In [PrimeError 43–77](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L43-L77) the sum with index 0 is $`\sum w_n/n`$. At index 1 the n cancels and the outside factor gives $`\sum w_n/x`$. Subtracting gives exactly the sum above, including the zero term at an integer endpoint. Both definitions subtract the logarithm and then the constant. The source subtracts the real part of the mean at 1. The paper subtracts the mean itself. These agree since complex conjugation permutes the full set of characters and commutes with the real quadratic twist. At the real point 1 the regularised values and derivatives pair by conjugation, by continuation of the conjugation identity for the series from the right. The named nonvanishing at 1 makes the quotients defined. The single $`-1`$ is **inside** the division by h and outside the sum. See also [the formal reality lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L335-L345).

## 2. A bound between two arbitrary cutoffs

For $`1\le a<b,\ a\le x\le b`$, put $`p=(b-x)/(b-a),\ s=(x-a)/(b-a)`$. Thus $`p,s\ge0,\ p+s=1,\ pa+sb=x`$. Then

```math
\boxed{R(x)\le\frac{pa}{x}R(a)+\frac{sb}{x}R(b)
       +\frac{(x-a)(b-x)}{h x^2}.} \tag{1}
```

**Proof.** Multiply the defining identity by x, keeping terms through b by replacing negatives with zero. For any $`y\in[a,b]`$,

```math
yR(y)=\sum_{1\le n\le b} w_n (y/n-1)_+ - y\log y/h-c_d y,\qquad u_+=\max(u,0).
```

The weighted average of $`u_+`$ and $`v_+`$ is at least zero and at least $`pu+sv`$, hence at least $`(pu+sv)_+`$. Apply this with $`u=a/n-1,\ v=b/n-1`$. Nonnegative weights preserve the inequality when summing. The constant term is linear and cancels. Consequently

```math
xR(x)\le paR(a)+sbR(b)+[pa\log(a/x)+sb\log(b/x)]/h .
```

For $`z>0`$, $`\log z\le z-1`$. For $`z\ge1`$ integrate $`1/t\le1`$ from 1 to z. For $`z<1`$ integrate $`1/t\ge1`$ from z to 1 and reverse signs. Thus the bracket is at most

```math
(pa^2+sb^2-x^2)/x = ps(b-a)^2/x=(x-a)(b-x)/x .
```

The middle equality follows by expanding $`(pa+sb)^2`$ and using $`1-p=s`$ and $`1-s=p`$. Divide through by $`x>0`$. This proves (1) even across jumps of the unweighted count. It supplies only an upper estimate.

**Why positivity matters.** For an artificial single weight $`w_2=-1,\ a=1,\ x=2,\ b=3`$, take $`h=3840,\ c=0`$. Then $`R(2)=-\log2/h\ge-1/h`$. The proposed right side of (1) would be $`-1/8-(3/4)\log3/h+1/(4h)\le-1/8+1/(4h)<-1/h`$. Hence (1) fails for signed weights. The signed remainder is allowed to be negative. Its individual weights must be nonnegative for this proof.

## 3. The reduction

Fix $`0<\delta<1/100,\ t=-1/2+6\delta`$. Assume for some $`C>0`$ that

```math
R(m^4)\le C(m^4)^t \quad\text{for every sufficiently large integer }m. \tag{2}
```

Take $`m=\lfloor x^{1/4}\rfloor\ge4,\ a=m^4,\ b=(m+1)^4`$. Both endpoints eventually satisfy (2). The gap is

```math
b-a=4m^3+6m^2+4m+1
 \le (4+6/4+4/16+1/64)m^3 <6m^3\le6x^{3/4}.
```

By $`(u-v)^2\ge0`$, $`uv\le (u+v)^2/4`$. Thus the last term of (1) is at most $`9/(h\sqrt x)`$.

For a sharp coefficient put $`r=1+t\in(0,1)`$. The function $`y^r`$ has second derivative $`r(r-1)y^{r-2}<0`$, so its graph lies above the chord. Therefore $`pa^{1+t}+sb^{1+t}\le x^{1+t}`$. Applying (1) gives

```math
R(x)\le C x^t +9/(h\sqrt x)\le (C+9/h)x^t. \tag{3}
```

There is also an elementary route without the chord theorem. As $`b/a=(1+1/m)^4\le16`$, both endpoints are at least $`x/16`$. Since $`-1/2\le t<0`$, either endpoint raised to t is at most $`16^{-t}x^t\le4x^t`$. The coefficients $`pa/x,sb/x`$ are nonnegative and sum to one. This gives (3) with $`4C`$ in place of C, equally sufficient.

For any requested $`\varepsilon>0`$, choose $`\delta=\min(1/200,\varepsilon/7)`$. For $`K=C+9/h`$ or $`4C+9/h`$, once $`x\ge\max(1,K^{1/\delta})`$, $`Kx^t\le x^{t+\delta}\le x^{-1/2+\varepsilon}`$. Include the endpoint threshold as well. This proves the real estimate from (2) for the chosen tolerance. Conversely the real estimate for every tolerance implies (2) with $`C=1`$ by using tolerance $`6\delta`$ and restricting to fourth powers. The equivalence concerns eventual bounds, with thresholds allowed to depend on d and the tolerance.

## 4. What this actually saves

[OneSidedBound 125–155](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L125-L155) supplies the stronger integer conclusion formally, with $`C=64h+3=245763`$. The formal route [159–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L159-L235) uses a floor and a separate variation estimate. In the human proof we may omit that estimate at this step. We need the construction only at consecutive large fourth powers, where the square-root scale is an integer square. The index m in this note is independent of the number of lifts in that construction. No assertion that its chosen power of two equals this square is needed.

If keeping the full integer conclusion, an even shorter proof is available. The uncentred sum $`\sum w_n(1/n-1/x)_+`$ increases weakly with x. Round **up** to $`N=\lceil x\rceil`$. Then

```math
R(x)\le R(N)+\log(N/x)/h\le Cx^t+1/(hx).
```

Here $`N^t\le x^t`$ and $`N-x<1`$. This is the shortest route given the existing integer theorem. The fourth-power version weakens the input needed for a separate reconstruction.

The outstanding work is proving (2) independently on paper, even at those cutoffs. In particular this does not remove the construction, the fixed-modulus analytic estimates at the larger cutoff, or the auxiliary-prime argument. The original formal source is unchanged.
