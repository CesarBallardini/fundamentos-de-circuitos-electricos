function problema_18_14()
  % Problema 18.14 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): cinco señales con exponenciales y senoides.
  % Cinco señales: exponenciales con senoides, un ciclo de seno, una corrida a t < 0 y una con sgn e impulso.
  % Planteo: a) cos(3t + π) = −cos 3t; b) señal impar, −2j ∫ sen πt sen ωt dt entre 0 y 1; c) e^(−2t)cos πt =
  % −e^(−2)e^(−2(t − 1))cos π(t − 1) y corrimiento de 1 s; d) se cambia t por −t; e) sgn ⇔ 2/jω, u ⇔ πδ(ω) + 1/jω, δ
  % ⇔ 1 y corrimiento de 2 s.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$-\dfrac{1 + j\omega}{(1 + j\omega)^{2} + 9}$');
  printf('b) G(ω) = %s\n', '$\dfrac{2\pi j\operatorname{sen}\omega}{\omega^{2} - \pi^{2}}$');
  printf('c) H(ω) = %s\n', '$-\dfrac{e^{-2}e^{-j\omega}(2 + j\omega)}{(2 + j\omega)^{2} + \pi^{2}}$');
  printf('d) P(ω) = %s\n', '$-\dfrac{4}{(2 - j\omega)^{2} + 16}$ (con $e^{2t}$)');
  printf('e) Q(ω) = %s\n', '$3 + \dfrac{6e^{-j2\omega}}{j\omega} - 2\pi\delta(\omega)$');
end
