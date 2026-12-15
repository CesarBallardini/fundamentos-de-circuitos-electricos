function problema_18_32()
  % Problema 18.32 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): cuatro transformadas inversas.
  % a) e^(jω)/(1 − jω); b) 2e^(−|ω|); c) 1/(1 + ω²)²; d) δ(ω)/(1 + j2ω).
  % Planteo: a) e^(t)u(−t) ⇔ 1/(1 − jω) y adelanto de 1 s; b) dualidad con e^(−|t|) ⇔ 2/(1 + ω²); c) convolución de
  % e^(−|t|)/2 consigo misma; d) δ(ω)G(ω) = G(0)δ(ω).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f1(t) = %s\n', '$e^{t + 1}u(-t - 1)$');
  printf('b) f2(t) = %s\n', '$\dfrac{2}{\pi(1 + t^{2})}$');
  printf('c) f3(t) = %s\n', '$\tfrac{1}{4}(1 + \lvert t\rvert)e^{-\lvert t\rvert}$');
  printf('d) f4(t) = %s\n', '$\dfrac{1}{2\pi}$');
end
