function problema_18_30()
  % Problema 18.30 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): respuesta al impulso desde entrada y salida.
  % Respuesta al impulso h(t) a partir de un par entrada-salida, H = Y/X.
  % Planteo: H = Y/X: a) Y = 2/jω (sgn) y X = 1/(a + jω), H = 2 + 2a/jω; b) H = (1 + jω)/(2 + jω) = 1 − 1/(2 + jω);
  % c) X = 1, h = y.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) h(t) = %s\n', '$2\delta(t) + a\operatorname{sgn}(t)$');
  printf('b) h(t) = %s\n', '$\delta(t) - e^{-2t}u(t)$');
  printf('c) h(t) = %s\n', '$e^{-at}\operatorname{sen}(bt)\,u(t)$');
end
