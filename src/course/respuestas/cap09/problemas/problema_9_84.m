function problema_9_84()
  % Problema 9.84 (Alexander y Sadiku, 3.ª ed., sección 9.8): el puente de Maxwell.
  % Rx + j omega Lx = R2 R3 (1/R1 + j omega Cs): Rx = R2 R3/R1 y Lx = R2 R3 Cs.
  R1 = 40e3; R2 = 1.6e3; R3 = 4e3; Cs = 0.45e-6;
  printf('Lx = %.6g H\n', R2 * R3 * Cs);
  printf('Rx = %.6g Ω\n', R2 * R3 / R1);
end
