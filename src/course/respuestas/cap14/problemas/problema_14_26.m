function problema_14_26()
  % Problema 14.26 (Alexander y Sadiku, 3.ª ed., sección 14.5): ω0, Q y B de una bobina con pérdidas y un capacitor.
  % RLC en serie con R = 3 + 6 Ω, L = 100 mH y C = 50 pF: ω0 = 1/√(LC), Q = ω0L/R, B = R/L.
  R = 3 + 6;
  L = 0.1;
  C = 50e-12;
  omega0 = 1 / sqrt(L * C);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Q = %.6g\n', omega0 * L / R);
  printf('B = %.6g rad/s\n', R / L);
end
