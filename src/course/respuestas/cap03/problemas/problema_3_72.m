function problema_3_72()
  % Problema 3.72 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, cuatro lazos.
  % R por inspección (figura 3.116).
  A = [5 + 2, -2,    0,     0;        % lazo 1
       -2,    2 + 4, -4,    0;        % lazo 2
       0,     -4,    4 + 1, -1;       % lazo 3
       0,     0,     -1,    1 + 4];   % lazo 4
  b = [8; 4; -10; -4];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('ecuaciones = %s\n', '7i1 − 2i2 = 8, −2i1 + 6i2 − 4i3 = 4, −4i2 + 5i3 − i4 = −10, −i3 + 5i4 = −4');
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
end
