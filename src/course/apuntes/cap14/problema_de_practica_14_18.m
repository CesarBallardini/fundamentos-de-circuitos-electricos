function problema_de_practica_14_18()
  % Problema de práctica 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 661): el pasabanda BP6 de 1336 Hz.
  % B = 2π(1477 − 1209), L = R/B con R = 600 Ω y C = 1/(4π²·1336²·L).
  % Respuesta del libro: L = 0.356 H, C = 39.83 nF.
  R = 600; f1 = 1209; f2 = 1477; f0 = 1336;
  B = 2 * pi * (f2 - f1);
  L = R / B;
  C = 1 / (4 * pi^2 * f0^2 * L);
  raiz = sqrt((R / (2 * L))^2 + 1 / (L * C));
  printf('B = %.6g rad/s\n', B);
  printf('L = %.6g H\n', L);
  printf('C = %.6g nF\n', C * 1e9);
  printf('f0 con L y C = %.6g Hz\n', 1 / (2 * pi * sqrt(L * C)));
  printf('f1 con L y C = %.6g Hz\n', (raiz - R / (2 * L)) / (2 * pi));
  printf('f2 con L y C = %.6g Hz\n', (raiz + R / (2 * L)) / (2 * pi));
end
