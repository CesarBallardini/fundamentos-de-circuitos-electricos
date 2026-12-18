function problema_13_92()
  % Problema 13.92 (Alexander y Sadiku, 3.ª ed., sección 13.9): transformador de una línea de 4800 V.
  % V2 = n V1; I2 = V2/10; I1 = n I2; P = V2 I2.
  n = 28 / 1200;
  V2 = 4800 * n;
  I2 = V2 / 10;
  printf('V2 = %.6g V\n', V2);
  printf('I1 = %.6g A\n', n * I2);
  printf('I2 = %.6g A\n', I2);
  printf('P = %.6g W\n', V2 * I2);
end
