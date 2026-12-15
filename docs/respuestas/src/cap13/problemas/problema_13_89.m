function problema_13_89()
  % Problema 13.89 (Alexander y Sadiku, 3.ª ed., sección 13.9): datos de placa de un transformador de 10 kVA.
  % n = V2/V1; I = S/V.
  S = 10e3;
  printf('n = %.6g\n', 120 / 240);
  printf('I1 = %.6g A\n', S / 240);
  printf('I2 = %.6g A\n', S / 120);
end
