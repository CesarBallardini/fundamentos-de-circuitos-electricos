function problema_3_58()
  % Problema 3.58 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un círculo con un nodo central.
  % LTK en los tres lazos; por simetría i2 = 0 e i3 = −i1 (figura 3.103).
  A = [30 + 10, -10,          0;          % lazo 1
       -10,     30 + 10 + 10, -10;        % lazo 2
       0,       -10,          30 + 10];   % lazo 3
  b = [-120; 0; 120];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', round((i2) * 1e12) / 1e12 + 0);
  printf('i3 = %.6g A\n', i3);
end
