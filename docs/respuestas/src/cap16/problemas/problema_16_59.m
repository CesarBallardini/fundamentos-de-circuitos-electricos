function problema_16_59()
  % Problema 16.59 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasabajos de Sallen–Key.
  R1 = 1e3;
  R2 = R1;                            % elegido
  C2 = (1 / R1 + 1 / R2) / 100;       % (1/R1 + 1/R2)/C2 = 100
  C1 = 1 / (R1 * R2 * 1e6 * C2);      % 1/(R1 R2 C1 C2) = 10^6
  printf('R2 = %.6g Ω\n', R2);
  printf('C1 = %.6g nF\n', C1 * 1e9);
  printf('C2 = %.6g µF\n', C2 * 1e6);
end
