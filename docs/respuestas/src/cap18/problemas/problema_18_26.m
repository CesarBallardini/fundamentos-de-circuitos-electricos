function problema_18_26()
  % Problema 18.26 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas: corrimiento, polo doble, rectángulo.
  % a) e^(−j2ω)/(1 + jω); b) 1/(jω + 4)²; c) 2u(ω + 1) − 2u(ω − 1), un rectángulo de altura 2 en |ω| < 1.
  % Planteo: a) corrimiento de 2 s de e^(−t)u(t); b) t e^(−at)u(t) ⇔ 1/(a + jω)²; c) integral inversa (1/2π) ∫
  % 2e^(jωt) dω entre −1 y 1.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(t) = %s\n', '$e^{-(t - 2)}u(t - 2)$');
  printf('b) h(t) = %s\n', '$te^{-4t}u(t)$');
  printf('c) g(t) = %s\n', '$\dfrac{2\operatorname{sen} t}{\pi t}$');
end
