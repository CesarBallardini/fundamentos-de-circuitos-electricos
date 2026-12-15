function problema_19_12()
  % Problema 19.12 (Alexander y Sadiku, 3.ª ed., sección 19.2): corrientes y tensiones de una red z con fuente y carga.
  % Figura 19.73.
  z = [10 -6; -4 12];
  i = (z + diag([6 10])) \ [12; 0];
  printf('I1 = %.6g A\n', real(i(1)));
  printf('I2 = %.6g A\n', real(i(2)));
  printf('V1 = %.6g V\n', real(12 - 6 * i(1)));
  printf('V2 = %.6g V\n', real(-10 * i(2)));
end
