function problema_3_62()
  % Problema 3.62 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un superlazo con los tres lazos.
  % Un superlazo con los tres lazos y las dos restricciones de las fuentes, en kΩ y mA (figura 3.106).
  A = [4,  8, 2;     % superlazo
       -1, 1, 0;     % fuente de 4 mA: i2 − i1 = 4
       -2, 1, -1];   % fuente controlada: i2 − i3 = 2 i1
  b = [100 - 40; 4; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g mA\n', i1);
  printf('i2 = %.6g mA\n', i2);
  printf('i3 = %.6g mA\n', i3);
end
