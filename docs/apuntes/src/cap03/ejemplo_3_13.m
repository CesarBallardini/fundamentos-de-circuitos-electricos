function ejemplo_3_13()
  % Ejemplo 3.13 (Alexander y Sadiku, 3.ª ed., sección 3.9, pp. 111–112): transistor con un divisor en la base.
  % Método 1 del libro: LTK en los dos lazos de la base; IC = β IB y vo = 16 − 1k IC (figura 3.43).
  % Respuesta del libro: I1 = 13 μA, I2 = IB = 9.5 μA, vo = 14.575 V.
  A = [100e3 + 200e3, -200e3;   % lazo 1: −2 + 100k I1 + 200k(I1 − I2) = 0
       -200e3,        200e3];   % lazo 2: 200k(I2 − I1) + VBE = 0
  b = [2; -0.7];
  x = A \ b;
  I1 = x(1); I2 = x(2);
  vo = 16 - 1e3*150*I2;   % lazo 3: IC = β IB = 150 I2
  printf('I1 = %.6g μA\n', I1*1e6);
  printf('I2 = %.6g μA\n', I2*1e6);
  printf('vo = %.6g V\n', vo);
end
