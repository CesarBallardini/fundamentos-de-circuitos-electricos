function problema_18_27()
  % Problema 18.27 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas por fracciones parciales en jω.
  % a) 100/(jω(jω + 10)); b) 10jω/((−jω + 2)(jω + 3)); c) 60/(−ω² + j40ω + 1300); d) δ(ω)/((jω + 1)(jω + 2)).
  % Planteo: Fracciones parciales en jω: a) 10/jω − 10/(jω + 10), con 1/jω ⇔ ½ sgn(t); b) 4/(2 − jω) − 6/(jω + 3);
  % c) polos −20 ± j30, 60/((jω + 20)² + 900); d) δ(ω)G(ω) = G(0)δ(ω) y δ(ω) ⇔ 1/2π.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(t) = %s\n', '$5\operatorname{sgn}(t) - 10e^{-10t}u(t)$');
  printf('b) g(t) = %s\n', '$4e^{2t}u(-t) - 6e^{-3t}u(t)$');
  printf('c) h(t) = %s\n', '$2e^{-20t}\operatorname{sen}(30t)\,u(t)$');
  printf('d) y(t) = %s\n', '$\dfrac{1}{4\pi}$');
end
