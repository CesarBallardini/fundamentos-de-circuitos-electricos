function problema_9_82()
  % Problema 9.82 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de capacitancia.
  % Equilibrio R1/(j omega Cx) = R2/(j omega Cs): Cx = (R1/R2) Cs.
  R1 = 100; R2 = 2e3; Cs_uF = 40;
  printf('Cx = %.6g µF\n', R1 / R2 * Cs_uF);
end
