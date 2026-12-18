function problema_3_41()
  % Problema 3.41 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos con dos fuentes en la fila media.
  % LTK en los tres lazos; i = i3 − i2 (figura 3.87).
  A = [10 + 2, -2,        0;        % lazo 1
       -2,     2 + 1 + 4, -1;       % lazo 2
       0,      -1,        1 + 5];   % lazo 3
  b = [6; -8; 2];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i = %.6g A\n', i3 - i2);
end
