function problema_6_16()
  % Problema 6.16 (Alexander y Sadiku, 3.ª ed., sección 6.3): el capacitor que da una capacitancia equivalente.
  % Figura 6.50: 14 + C 80/(C + 80) = 30 µF, así que la rama serie vale 16 µF.
  rama = 30 - 14;                  % µF
  C = 1 / (1 / rama - 1 / 80);
  printf('C = %.6g µF\n', C);
end
