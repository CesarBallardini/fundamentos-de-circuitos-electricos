function problema_14_45()
  % Problema 14.45 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo alimentado a través de 30 kΩ.
  % R = 30 kΩ ∥ 50 kΩ en paralelo con L = 10 mH y C = 50 µF: ω0 = 1/√(LC), B = 1/RC, Q = ω0RC.
  R = 30e3 * 50e3 / (30e3 + 50e3);
  L = 10e-3;
  C = 50e-6;
  omega0 = 1 / sqrt(L * C);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('B = %.6g rad/s\n', 1 / (R * C));
  printf('Q = %.6g\n', omega0 * R * C);
end
