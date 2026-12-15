function problema_3_50()
  % Problema 3.50 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.17 por lazos.
  % Superlazo i2–i3 con i3 − i2 = 3io y LTK en i1; io = i1 (figura 3.95).
  A = [16,  -10, -2;    % lazo 1
       -3,  -1,  1;     % fuente controlada: i3 − i2 = 3 i1
       -12, 10,  10];   % superlazo i2–i3
  b = [0; 0; 60];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('io = %.6g A\n', i1);
end
