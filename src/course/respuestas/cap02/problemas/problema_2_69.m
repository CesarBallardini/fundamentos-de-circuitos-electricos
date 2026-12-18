function problema_2_69()
  % Problema 2.69 (Alexander y Sadiku, 3.ª ed., sección 2.8): un voltímetro de 100 kΩ sobre tres resistores.
  % Divisor de tensión; el medidor pone 100 kΩ en paralelo con R2 (figura 2.129).
  R2 = [1e3 10e3 100e3];
  R2m = 1 ./ (1 ./ R2 + 1 / 100e3);   % R2 con el medidor en paralelo
  sin_medidor = 40 * R2 ./ (30e3 + R2);
  con_medidor = 40 * R2m ./ (30e3 + R2m);
  printf('a) Vo sin medidor = %.6g V\n', sin_medidor(1));
  printf('a) Vo con medidor = %.6g V\n', con_medidor(1));
  printf('b) Vo sin medidor = %.6g V\n', sin_medidor(2));
  printf('b) Vo con medidor = %.6g V\n', con_medidor(2));
  printf('c) Vo sin medidor = %.6g V\n', sin_medidor(3));
  printf('c) Vo con medidor = %.6g V\n', con_medidor(3));
end
