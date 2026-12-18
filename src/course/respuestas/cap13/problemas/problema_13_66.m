function problema_13_66()
  % Problema 13.66 (Alexander y Sadiku, 3.ª ed., sección 13.6): autotransformador elevador 1:4.
  % V2 = 4 V1; I2 = V2/120; I1 = 4 I2 (sin pérdidas).
  V2 = 4 * 420;
  I2 = V2 / 120;
  printf('V2 = %.6g V\n', V2);
  printf('I2 = %.6g A\n', I2);
  printf('I1 = %.6g A\n', 4 * I2);
end
