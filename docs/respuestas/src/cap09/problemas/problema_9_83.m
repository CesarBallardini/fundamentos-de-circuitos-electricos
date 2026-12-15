function problema_9_83()
  % Problema 9.83 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de inductancia.
  % Equilibrio R1 j omega Lx = R2 j omega Ls: Lx = (R2/R1) Ls.
  R1 = 1.2e3; R2 = 500; Ls_mH = 250;
  printf('Lx = %.6g mH\n', R2 / R1 * Ls_mH);
end
