function problema_13_54()
  % Problema 13.54 (Alexander y Sadiku, 3.ª ed., sección 13.5): acoplamiento de un amplificador a un altavoz.
  % 8/n^2 = 128; I1 = 10/256; I2 = I1/n; V1 = 128 I1; V2 = n V1.
  n = sqrt(8 / 128);
  I1 = 10 / (128 + 8 / n^2);
  V1 = I1 * 8 / n^2;
  printf('n = %.6g\n', n);
  printf('I1 = %.6g A\n', I1);
  printf('I2 = %.6g A\n', I1 / n);
  printf('V1 = %.6g V\n', V1);
  printf('V2 = %.6g V\n', n * V1);
end
