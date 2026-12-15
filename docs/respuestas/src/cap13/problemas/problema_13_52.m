function problema_13_52()
  % Problema 13.52 (Alexander y Sadiku, 3.ª ed., sección 13.5): relación para la máxima potencia.
  % 10/n^2 = 40; Pmáx = V^2/(4 R) (eficaz).
  n = sqrt(10 / 40);   % 10/n^2 = 40
  printf('n = %.6g\n', n);
  printf('Pmáx = %.6g W\n', 120^2 / (4 * 40));
end
