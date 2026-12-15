function problema_19_97()
  % Problema 19.97 (Alexander y Sadiku, 3.ª ed., sección 19.9): un pasaaltas con una escalera CLC.
  % Figura 19.133.
  C3 = 12 / 24;   % 1/C3 = [1/(C1 L2 C3)]/[1/(C1 L2)]
  C1 = 1 / (6 - 1 / C3);
  L2 = 1 / (12 * C1);
  printf('C1 = %.6g F\n', real(C1));
  printf('L2 = %.6g H\n', real(L2));
  printf('C3 = %.6g F\n', real(C3));
end
