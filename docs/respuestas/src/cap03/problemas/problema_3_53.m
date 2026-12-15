function problema_3_53()
  % Problema 3.53 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos en kΩ y mA.
  % I4 = −3 mA por la fuente del borde; LTK en los otros cuatro lazos, en kΩ y mA (figura 3.98).
  A = [4,  -3, -1, 0,  0;     % lazo 1
       -3, 7,  0,  -4, 0;     % lazo 2
       -1, 0,  15, -8, -6;    % lazo 3
       0,  0,  0,  1,  0;     % fuente de 3 mA: I4 = −3
       0,  0,  -6, -8, 16];   % lazo 5
  b = [12; 0; 0; -3; 0];
  x = A \ b;
  I1 = x(1); I2 = x(2); I3 = x(3); I4 = x(4); I5 = x(5);
  printf('I1 = %.6g mA\n', I1);
  printf('I2 = %.6g mA\n', I2);
  printf('I3 = %.6g mA\n', I3);
  printf('I4 = %.6g mA\n', I4);
  printf('I5 = %.6g mA\n', I5);
end
