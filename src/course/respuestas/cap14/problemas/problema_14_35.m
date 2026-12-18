function problema_14_35()
  % Problema 14.35 (Alexander y Sadiku, 3.ª ed., sección 14.6): ω0, B y Q de un RLC en paralelo.
  % ω0 = 1/√(LC), B = 1/RC y Q = ω0/B con R = 5 kΩ, L = 8 mH y C = 60 µF.
  R = 5e3;
  L = 8e-3;
  C = 60e-6;
  omega0 = 1 / sqrt(L * C);
  B = 1 / (R * C);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('B = %.6g rad/s\n', B);
  printf('Q = %.6g\n', omega0 / B);
end
