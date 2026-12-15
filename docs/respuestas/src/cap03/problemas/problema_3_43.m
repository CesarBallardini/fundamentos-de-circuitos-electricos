function problema_3_43()
  % Problema 3.43 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos fuentes en serie y una estrella.
  % LTK en los tres lazos; io = i3 y vab = 30 io (figura 3.89).
  A = [20 + 20 + 30, -20,          -30;             % lazo 1
       -20,          20 + 20 + 30, -30;             % lazo 2
       -30,          -30,          30 + 30 + 30];   % lazo 3
  b = [80; 80; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('vab = %.6g V\n', 30*i3);
  printf('io = %.6g A\n', i3);
end
