function ejemplo_14_18()
  % Ejemplo 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 661): el pasabanda de un tono telefónico.
  % B = 2π(852 − 697), L = R/B con R = 600 Ω y C = 1/(4π²·770²·L).
  % Respuesta del libro: B = 973.89 rad/s, L = 0.616 H y C = 69.36 nF.
  R = 600;
  f1 = 697;
  f2 = 852;
  f0 = 770;
  B = 2 * pi * (f2 - f1);
  L = R / B;
  printf('B = %.6g rad/s\n', B);
  printf('L = %.6g H\n', L);
  C = 1 / (4 * pi^2 * f0^2 * L);
  printf('C = %.6g nF\n', C * 1e9);
  raiz = sqrt((R / (2 * L))^2 + 1 / (L * C));   % frecuencias de media potencia exactas (14.33)
  printf('f0 con L y C = %.6g Hz\n', 1 / (2 * pi * sqrt(L * C)));
  printf('f1 con L y C = %.6g Hz\n', (raiz - R / (2 * L)) / (2 * pi));
  printf('f2 con L y C = %.6g Hz\n', (raiz + R / (2 * L)) / (2 * pi));
end
