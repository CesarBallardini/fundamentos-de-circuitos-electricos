function problema_3_35()
  % Problema 3.35 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.5 por lazos.
  % LTK en los dos lazos de la figura 3.54; vo = 4k i2.
  A = [2e3 + 5e3, -5e3;         % lazo 1
       -5e3,      5e3 + 4e3];   % lazo 2
  b = [30 - 20; 20];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('vo = %.6g V\n', 4e3*i2);
end
