function problema_3_49()
  % Problema 3.49 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente controlada.
  % Superlazo inferior con i2 − i1 = 2io e io = −i1; LTK en el lazo superior (figura 3.94).
  A = [1,  1,  0;    % fuente controlada: i2 − i1 = 2io = −2 i1
       3,  2,  -3;   % superlazo de los lazos inferiores
       -1, -2, 6];   % lazo superior
  b = [0; -16; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('vo = %.6g V\n', 16 + 2*(i2 - i3));
  printf('io = %.6g A\n', -i1);
end
