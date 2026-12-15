function ejemplo_7_9()
  % Ejemplo 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): integrales con impulsos (propiedad de filtrado).
  % Respuesta del libro: a) 10; b) −2.0885 (con los términos 0.1988 y 2.2873; la última cifra está truncada: −2.0886).
  a = 2^2 + 4 * 2 - 2;
  b = exp(-1) * cos(1) + exp(1) * sin(-1);
  printf('a) = %.6g\n', a);
  printf('b) = %.6g\n', b);
end
