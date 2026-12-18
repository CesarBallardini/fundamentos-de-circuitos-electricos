function problema_5_42()
  % Problema 5.42 (Alexander y Sadiku, 3.ª ed., sección 5.6): un sumador de tres entradas como promediador.
  % Promediador: Rf/R = 1/3.
  R = 30e3; entradas = 3;
  printf('Rf = %.6g kΩ\n', (R / entradas) * 1e-3);
end
