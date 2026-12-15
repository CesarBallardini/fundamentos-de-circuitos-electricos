function problema_18_15()
  % Problema 18.15 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): impulsos y sus derivadas.
  % a) δ(t + 3) − δ(t − 3); b) la integral de 2δ(t − 1) en todo el eje; c) δ(3t) − δ′(2t).
  % Planteo: δ(t − t0) ⇔ e^(−jωt0); b) la integral vale 2 para todo t y 1 ⇔ 2πδ(ω); c) δ(at) = δ(t)/|a| y,
  % derivando, δ′(2t) = δ′(t)/4, con δ′ ⇔ jω.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$e^{j3\omega} - e^{-j3\omega} = 2j\operatorname{sen} 3\omega$');
  printf('b) F(ω) = %s\n', '$4\pi\delta(\omega)$');
  printf('c) F(ω) = %s\n', '$\dfrac{1}{3} - \dfrac{j\omega}{4}$');
end
