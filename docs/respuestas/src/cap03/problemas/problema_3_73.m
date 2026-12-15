function problema_3_73()
  % Problema 3.73 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, grilla de 2 × 2.
  % R por inspección (figura 3.117).
  A = [2 + 3 + 4, -3,    -4,        0;        % lazo 1
       -3,        3 + 5, 0,         0;        % lazo 2
       -4,        0,     4 + 1 + 1, -1;       % lazo 3
       0,         0,     -1,        1 + 1];   % lazo 4
  b = [6; 4; 2; -3];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('ecuaciones = %s\n', '9i1 − 3i2 − 4i3 = 6, −3i1 + 8i2 = 4, −4i1 + 6i3 − i4 = 2, −i3 + 2i4 = −3');
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
end
