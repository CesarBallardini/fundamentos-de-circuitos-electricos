function problema_3_65()
  % Problema 3.65 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos.
  % LTK en los cinco lazos (figura 3.109).
  A = [12, -6, 0,  -1, 0;    % lazo 1
       -6, 16, -8, -1, -1;   % lazo 2
       0,  -8, 15, 0,  -1;   % lazo 3
       -1, -1, 0,  7,  -2;   % lazo 4
       0,  -1, -1, -2, 8];   % lazo 5
  b = [12; 0; 9; 6; 10];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4); i5 = x(5);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
  printf('i5 = %.6g A\n', i5);
end
