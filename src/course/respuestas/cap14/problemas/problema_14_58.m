function problema_14_58()
  % Problema 14.58 (Alexander y Sadiku, 3.ª ed., sección 14.7): rechazabanda RLC en serie.
  % ω0 = 1/√(LC), B = R/L, ω1,2 = ∓B/2 + √(ω0² + (B/2)²), con R = 2 kΩ, L = 0.1 H y C = 40 pF.
  R = 2e3;
  L = 0.1;
  C = 40e-12;
  omega0 = 1 / sqrt(L * C);
  B = R / L;
  raiz = sqrt(omega0^2 + (B / 2)^2);
  omega1 = raiz - B / 2;
  omega2 = raiz + B / 2;
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('ω1 = %.6g rad/s\n', omega1);
  printf('ω2 = %.6g rad/s\n', omega2);
  printf('Q = %.6g\n', omega0 / B);
end
