function problema_18_31()
  % Problema 18.31 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): entrada desde la salida y h(t).
  % Entrada x(t) a partir de la salida y de la respuesta al impulso, X = Y/H.
  % Planteo: X = Y/H: a) (1/(a + jω)²)/(1/(a + jω)); b) H = 1; c) H = 2/jω (sgn), X = jω/(2(a + jω)) = ½ − (a/2)/(a
  % + jω).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) x(t) = %s\n', '$e^{-at}u(t)$');
  printf('b) x(t) = %s\n', '$u(t + 1) - u(t - 1)$');
  printf('c) x(t) = %s\n', '$\tfrac{1}{2}\delta(t) - \tfrac{a}{2}e^{-at}u(t)$');
end
