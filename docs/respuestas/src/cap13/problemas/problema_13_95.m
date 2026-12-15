function problema_13_95()
  % Problema 13.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diez focos con un 7200/120 V.
  % n = 120/7200; I2 = 120/14.4; I1 = n I2.
  n = 120 / 7200;
  I2 = 120 / (144 / 10);
  printf('n = %.6g\n', n);
  printf('I1 = %.6g A\n', n * I2);
end
