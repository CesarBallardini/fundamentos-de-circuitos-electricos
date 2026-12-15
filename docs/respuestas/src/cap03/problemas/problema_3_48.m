function problema_3_48()
  % Problema 3.48 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cuatro lazos en kΩ y mA.
  % LTK en los cuatro lazos, en kΩ y mA (figura 3.93).
  A = [5,  -1,  0,   -4;    % lazo 1
       -1, 13,  -10, -2;    % lazo 2
       0,  -10, 15,  -5;    % lazo 3
       -4, -2,  -5,  14];   % lazo 4
  b = [4; 8; 6; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('i 10 kΩ = %.6g mA\n', i2 - i3);
end
