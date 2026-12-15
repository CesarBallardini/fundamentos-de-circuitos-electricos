function problema_14_32()
  % Problema 14.32 (Alexander y Sadiku, 3.ª ed., sección 14.6): Q, ω0 y B de un RLC en paralelo.
  % ω0 = 1/√(LC), Q = ω0RC y B = 1/RC con R = 60 Ω, L = 1 mH y C = 50 µF.
  R = 60;
  L = 1e-3;
  C = 50e-6;
  omega0 = 1 / sqrt(L * C);
  printf('Q = %.6g\n', omega0 * R * C);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('B = %.6g rad/s\n', 1 / (R * C));
end
