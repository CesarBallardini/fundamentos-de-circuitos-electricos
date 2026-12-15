function problema_13_64()
  % Problema 13.64 (Alexander y Sadiku, 3.ª ed., sección 13.5): relación para la máxima potencia en 30 kΩ.
  % 30 kohm/n^2 = 8 kohm; Pmáx = V^2/(4 R).
  n = sqrt(30 / 8);   % 30 kohm/n^2 = 8 kohm
  printf('n = %.6g\n', n);
  printf('Pmáx = %.6g W\n', 12^2 / (4 * 8e3));
end
