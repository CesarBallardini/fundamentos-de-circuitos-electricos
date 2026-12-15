function problema_14_94()
  % Problema 14.94 (Alexander y Sadiku, 3.ª ed., sección 14.12): pasaaltas RC con la mayor frecuencia de corte.
  % R = 1.8 kΩ ∥ 3.3 kΩ, C = 10 pF en serie con 30 pF y fc = 1/(2πRC).
  R = 1.8e3 * 3.3e3 / (1.8e3 + 3.3e3);
  C = 10e-12 * 30e-12 / (10e-12 + 30e-12);
  printf('R = %.6g Ω\n', R);
  printf('C = %.6g F\n', C);
  printf('fc = %.6g Hz\n', 1 / (2 * pi * R * C));
end
