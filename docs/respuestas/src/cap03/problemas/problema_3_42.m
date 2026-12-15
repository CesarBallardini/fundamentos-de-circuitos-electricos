function problema_3_42()
  % Problema 3.42 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos en fila.
  % LTK en los tres lazos (figura 3.88).
  A = [20 + 30, -30,          0;          % lazo 1
       -30,     30 + 30 + 40, -40;        % lazo 2
       0,       -40,          40 + 10];   % lazo 3
  b = [12; 8; 6];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
end
