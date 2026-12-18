function problema_3_54()
  % Problema 3.54 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos en kΩ y mA.
  % LTK en los tres lazos, en kΩ y mA (figura 3.99).
  A = [2,  -1, 0;    % lazo 1: 12 − 10
       -1, 3,  -1;   % lazo 2
       0,  -1, 2];   % lazo 3
  b = [2; 10; 12];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g mA\n', i1);
  printf('i2 = %.6g mA\n', i2);
  printf('i3 = %.6g mA\n', i3);
end
