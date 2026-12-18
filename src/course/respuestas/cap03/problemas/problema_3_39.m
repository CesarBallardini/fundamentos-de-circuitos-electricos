function problema_3_39()
  % Problema 3.39 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos lazos con una fuente controlada.
  % LTK en los dos lazos con Ix = i1 − i2 (figura 3.85).
  A = [4 + 6 - 2, -6 + 2;   % lazo 1: la fuente 2Ix pasa a la izquierda
       -6,        6 + 2];   % lazo 2
  b = [10; -12];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
end
