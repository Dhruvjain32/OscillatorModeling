We start with the equation
$$
	\ddot{x} + \delta \dot{x} + \alpha x + \beta x^{3} = F\cos(\omega t)
$$
Lets assume 
$$
	x_{p}(t) = A\cos(\omega t) + B\sin(\omega t)
$$
$$
	\dot{x}_{p}(t) = -\omega A\sin(\omega t)+\omega B\cos(\omega t)
$$
$$
	\ddot{x}_{p}(t) = -\omega^{2}A\cos(\omega t)-\omega^{2}B\sin(\omega t)
$$
$$
	x^{3} = (A\cos(\omega t)+B\sin(\omega t))^{3} \implies \approx \frac{3}{4}(A^{2}+B^{2})A\cos(\omega t)+\frac{3}{4}(A^{2}+B^{2})B\sin(\omega t)
$$
plugging this into the equations, we get
$$
	-\omega^{2}A + \delta\omega B+\alpha A+\frac{3}{4}\beta(A^{2}+B^{2})A=F
$$
and
$$
	-\omega^{2}B-\delta\omega A+\alpha B+\frac{3}{4}\beta(A^{2}+B^{2})B=0
$$
Let $Z^{2}=A^{2}+B^{2}$, and $S=\alpha-\omega^{2}+\frac{3}{4}\beta Z^{2}$, which gives us
$$
	SA + \delta\omega B = F
$$
and
$$
	-\delta\omega A +SB = 0
$$
We square both equations and add them, giving us
$$
	(SA+\delta\omega B)^{2}+(-\delta\omega A+SB)^{2} = F^{2}
$$
expanding the left hand side cancels terms, giving us
$$
	S^{2}(A^{2}+B^{2})+(\delta\omega)^{2}(A^{2}+B^{2})=F^{2}
$$
Substitute back in $A^{2} + B^{2} = Z^{2}$, which gives us
$$
	\left[ \left( \alpha-\omega^{2}+\frac{3}{4}\beta Z^{2} \right)^{2}+(\delta\omega)^{2} \right]Z^{2}=F^{2}
$$
To find our omegas and to keep our math clean, let $\epsilon = a +\frac{3}{4}\beta z^{2}$, giving us
$$
	(\epsilon-\omega^{2})^{2} + \delta\omega^{2} - \frac{F^{2}}{Z^{2}} = 0
$$
expanding $(\epsilon-\omega^{2})^{2} = \epsilon^{2}-2\epsilon\omega^{2}+\omega^4$, which gives us
$$
	\omega^{4}+ (\delta-2\epsilon)\omega^{2} + \left( \epsilon^{2}-\frac{F^{2}}{Z^{2}} \right) = 0
$$
plugging it into the quadratic equation, we get 
$$
	\omega^{2} = \frac{-(\delta-2\epsilon) \pm \sqrt{ (\delta^{2}-2\epsilon)^{2} -4\left( \epsilon^{2}-\frac{F^{2}}{Z^{2}} \right)}}{2}
$$
we can simplify our our radical, giving us
$$
	\omega_{\pm}^{2}=\left( \epsilon-\frac{\delta}{2} \right) \pm \sqrt{ \frac{F^{2}}{Z^{2}}-\delta^{2}\left( \epsilon-\frac{\delta^{2}}{4} \right) }
$$
Questions

1. Why do we end with 2 omegas, and why do they build the end function
2. How do we find the dynamically unstable steady-state part of the curve, and is it relevant



Notice:
derivation assisted by gemini, specifically the $x^{3}$ term and conceptual questions