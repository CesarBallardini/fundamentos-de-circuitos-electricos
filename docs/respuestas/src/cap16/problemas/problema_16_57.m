function problema_16_57()
  % Problema 16.57 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un adelanto-atraso.
  C1 = 10e-6;              % elegido
  R1 = 1 / (1000 * C1);    % R1 C1 = 1/1000
  C2 = 2 * C1;             % C1/C2 = 1/2
  R2 = 1 / (4000 * C2);    % R2 C2 = 1/4000
  printf('R1 = %.6g Ω\n', R1);
  printf('R2 = %.6g Ω\n', R2);
  printf('C2 = %.6g µF\n', C2 * 1e6);
end
