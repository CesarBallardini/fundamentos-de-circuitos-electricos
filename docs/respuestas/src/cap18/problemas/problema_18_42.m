function problema_18_42()
  % Problema 18.42 (Alexander y Sadiku, 3.ª ed., sección 18.4): corriente de un inductor con sgn y con un pulso.
  % Fuente de corriente i(t) sobre 2 Ω en paralelo con 1 H; io es la corriente del inductor.
  % Planteo: Divisor de corriente Io = 2I/(2 + jω). a) I = 2/jω: Io = 2/jω − 2/(2 + jω); b) I = 4(1 − e^(−jω))U(ω),
  % y 2U/(2 + jω) ⇔ (1 − e^(−2t))u(t).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) io(t) = %s A\n', '$\operatorname{sgn}(t) - 2e^{-2t}u(t)$');
  printf('b) io(t) = %s A\n', '$4(1 - e^{-2t})u(t) - 4(1 - e^{-2(t - 1)})u(t - 1)$');
end
