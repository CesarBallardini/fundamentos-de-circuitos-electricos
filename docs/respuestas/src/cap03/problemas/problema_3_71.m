function problema_3_71()
  % Problema 3.71 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, tres lazos.
  % R por inspección y tensiones de fuente de cada lazo (figura 3.115).
  A = [5 + 4, -4,        -5;           % lazo 1
       -4,    4 + 1 + 2, -1;           % lazo 2
       -5,    -1,        5 + 1 + 3];   % lazo 3
  b = [10; -5; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('ecuaciones = %s\n', '9i1 − 4i2 − 5i3 = 10, −4i1 + 7i2 − i3 = −5, −5i1 − i2 + 9i3 = 0');
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
end
