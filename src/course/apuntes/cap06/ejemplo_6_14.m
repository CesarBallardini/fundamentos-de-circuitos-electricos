function ejemplo_6_14()
  % Ejemplo 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 236): un diferenciador con entrada triangular.
  % Figura 6.38: vo = -RC dvi/dt con RC = 1 ms y pendientes de +-4 V en 2 ms.
  % Respuesta del libro: vo es una onda cuadrada: −2 V mientras la entrada sube y 2 V mientras baja (figura 6.39).
  RC = 5e3 * 0.2e-6;                  % s
  sube = 4 / 2e-3; baja = -4 / 2e-3;  % V/s, pendientes de la entrada
  printf('vo mientras vi sube = %.6g V\n', -RC * sube);
  printf('vo mientras vi baja = %.6g V\n', -RC * baja);
end
