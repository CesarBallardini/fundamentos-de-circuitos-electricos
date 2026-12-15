function problema_3_44()
  % Problema 3.44 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente de 3 A.
  % Superlazo i2–i3 con i3 − i2 = 3 y LTK en i1; io = i2 − i1 (figura 3.90).
  A = [7,  -1, -4;   % lazo 1
       0,  -1, 1;    % fuente de 3 A: i3 − i2 = 3
       -5, 6,  4];   % superlazo i2–i3
  b = [-6; 3; -12];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('io = %.6g A\n', i2 - i1);
end
