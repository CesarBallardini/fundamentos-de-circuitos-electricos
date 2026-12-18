function problema_3_52()
  % Problema 3.52 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo y una fuente controlada.
  % Superlazo i2–i3 con i3 − i2 = 3 y vo = 2(i1 − i2); LTK en i1 (figura 3.97).
  A = [6,  -2, -4;   % lazo 1
       0,  -1, 1;    % fuente de 3 A: i3 − i2 = 3
       -2, 6,  4];   % superlazo i2–i3
  b = [12; 3; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
end
