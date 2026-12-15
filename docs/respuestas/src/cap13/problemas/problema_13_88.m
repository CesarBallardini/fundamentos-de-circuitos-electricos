function problema_13_88()
  % Problema 13.88 (Alexander y Sadiku, 3.ª ed., sección 13.9): corriente y potencia de un reductor.
  % I2 = I1/n; P = V2 I2.
  I2 = 2.5 / 0.1;
  printf('I2 = %.6g A\n', I2);
  printf('P = %.6g W\n', 12.6 * I2);
end
