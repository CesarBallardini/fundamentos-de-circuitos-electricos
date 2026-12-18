function problema_13_91()
  % Problema 13.91 (Alexander y Sadiku, 3.ª ed., sección 13.9): potencia de un transformador de distribución.
  % S = V1 I1; I2 = S/V2.
  S = 25e3 * 75;   % VA
  printf('S = %.6g kVA\n', S / 1e3);
  printf('I2 = %.6g A\n', S / 240);
end
