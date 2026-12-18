function problema_3_45()
  % Problema 3.45 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente de 4 A.
  % Superlazo i1–i2 con i2 − i1 = 4 y LTK en i3 e i4; i = i3 (figura 3.91).
  A = [6,  14, -2, -6;    % superlazo i1–i2
       -1, 1,  0,  0;     % fuente de 4 A: i2 − i1 = 4
       -2, 0,  5,  -3;    % lazo 3
       0,  -6, -3, 10];   % lazo 4
  b = [0; 4; 30; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('i = %.6g A\n', i3);
end
