function problema_de_practica_14_8()
  % Problema de práctica 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 636): un RLC en paralelo de alta Q.
  % ω0 = 1/√(LC), B = 1/RC, Q = ω0RC, ω1,2 = ∓1/2RC + √((1/2RC)² + 1/LC).
  % Respuesta del libro: ω0 = 100, ω1 = 99, ω2 = 101 y B = 2 krad/s; Q = 50.
  R = 100e3; L = 20e-3; C = 5e-9;
  omega0 = 1 / sqrt(L * C);
  a = 1 / (2 * R * C);
  raiz = sqrt(a^2 + 1 / (L * C));
  printf('ω0 = %.6g krad/s\n', omega0 / 1e3);
  printf('ω1 = %.6g krad/s\n', (raiz - a) / 1e3);
  printf('ω2 = %.6g krad/s\n', (raiz + a) / 1e3);
  printf('Q = %.6g\n', omega0 * R * C);
  printf('B = %.6g krad/s\n', 1 / (R * C) / 1e3);
end
