function problema_de_practica_14_11()
  % Problema de práctica 14.11 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 642): un pasabanda de alta Q.
  % L = R/B con B = 2π(f2 − f1); ω0 = 2π√(f1f2); C = 1/(ω0²L); Q = ω0/B (figura 14.35, R = 20 kΩ).
  % Respuesta del libro: L = 15.92 H, C = 3.9 pF, Q = 101.
  R = 20e3; f1 = 20.1e3; f2 = 20.3e3;
  B = 2 * pi * (f2 - f1);
  L = R / B;
  omega0 = 2 * pi * sqrt(f1 * f2);
  C = 1 / (omega0^2 * L);
  raiz = sqrt((R / (2 * L))^2 + 1 / (L * C));
  printf('L = %.6g H\n', L);
  printf('C = %.6g pF\n', C * 1e12);
  printf('Q = %.6g\n', omega0 / B);
  printf('f1 con L y C = %.6g kHz\n', (raiz - R / (2 * L)) / (2 * pi) / 1e3);
  printf('f2 con L y C = %.6g kHz\n', (raiz + R / (2 * L)) / (2 * pi) / 1e3);
end
