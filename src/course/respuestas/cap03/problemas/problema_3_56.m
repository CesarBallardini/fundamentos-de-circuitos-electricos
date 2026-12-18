function problema_3_56()
  % Problema 3.56 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos de 2 Ω.
  % LTK en los tres lazos; v1 = 2 i3, v2 = 2 i2 (figura 3.101).
  A = [2 + 2, -2,        -2;           % lazo 1
       -2,    2 + 2 + 2, -2;           % lazo 2
       -2,    -2,        2 + 2 + 2];   % lazo 3
  b = [12; 0; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('v1 = %.6g V\n', 2*i3);
  printf('v2 = %.6g V\n', 2*i2);
end
