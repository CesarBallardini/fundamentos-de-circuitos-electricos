function problema_14_29()
  % Problema 14.29 (Alexander y Sadiku, 3.ª ed., sección 14.5): RLC en paralelo visto a través de un Thevenin.
  % R = 12 kΩ ∥ 45 kΩ en paralelo con L = 60 mH y C = 1 µF: ω0 = 1/√(LC), Q = ω0RC, B = 1/RC.
  R = 12e3 * 45e3 / (12e3 + 45e3);
  L = 60e-3;
  C = 1e-6;
  omega0 = 1 / sqrt(L * C);
  printf('R equivalente = %.6g Ω\n', R);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Q = %.6g\n', omega0 * R * C);
  printf('B = %.6g rad/s\n', 1 / (R * C));
end
