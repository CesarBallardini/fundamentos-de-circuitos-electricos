function problema_14_55()
  % Problema 14.55 (Alexander y Sadiku, 3.ª ed., sección 14.7): media potencia de un pasabanda RLC en serie.
  % ω0 = 1/√(LC), B = R/L, ω1,2 = ∓B/2 + √(ω0² + (B/2)²), con R = 10 Ω, L = 25 mH y C = 0.4 µF.
  R = 10;
  L = 25e-3;
  C = 0.4e-6;
  omega0 = 1 / sqrt(L * C);
  B = R / L;
  raiz = sqrt(omega0^2 + (B / 2)^2);
  omega1 = raiz - B / 2;
  omega2 = raiz + B / 2;
  printf('ω1 = %.6g rad/s\n', omega1);
  printf('ω2 = %.6g rad/s\n', omega2);
  printf('f1 = %.6g Hz\n', omega1 / (2 * pi));
  printf('f2 = %.6g Hz\n', omega2 / (2 * pi));
  printf('Q = %.6g\n', omega0 / B);
end
