function problema_18_25()
  % Problema 18.25 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas con polos en el semiplano derecho.
  % a) 5/(jω − 2); b) 12/(ω² + 4); c) 10/((jω − 1)(jω − 2)).
  % Planteo: Pares e^(−a|t|) ⇔ 2a/(a² + ω²) y e^(at)u(−t) ⇔ 1/(a − jω) (a > 0); c) fracciones parciales 10/(jω − 2)
  % − 10/(jω − 1).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) g(t) = %s\n', '$-5e^{2t}u(-t)$');
  printf('b) h(t) = %s\n', '$3e^{-2\lvert t\rvert}$');
  printf('c) x(t) = %s\n', '$10(e^{t} - e^{2t})u(-t)$');
end
