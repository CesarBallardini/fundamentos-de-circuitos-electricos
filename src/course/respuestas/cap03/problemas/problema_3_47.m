function problema_3_47()
  % Problema 3.47 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.19 por lazos.
  % iA = 5 A e iB = 3 A; LTK en iC, iD e iE (figura 3.68).
  A = [14, -8, -4;    % lazo C
       -8, 14, -2;    % lazo D
       -4, -2, 14];   % lazo E
  b = [6; 20; -12];
  x = A \ b;
  iC = x(1); iD = x(2); iE = x(3);
  printf('v1 = %.6g V\n', 4*(5 - iD));
  printf('v2 = %.6g V\n', 2*(iD - iE));
  printf('v3 = %.6g V\n', 12 + 8*iE);
end
