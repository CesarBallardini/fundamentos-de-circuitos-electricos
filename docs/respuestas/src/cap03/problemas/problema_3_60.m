function problema_3_60()
  % Problema 3.60 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): potencias con una fuente controlada.
  % io = −i1 e i3 = 0.5io; LTK en los lazos inferiores; p = R i^2 (figura 3.104).
  A = [1 + 4, 0,     -4;   % lazo 1
       0,     8 + 2, -8;   % lazo 2
       0.5,   0,     1];   % fuente controlada: i3 = 0.5io = −0.5 i1
  b = [-10; 10; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('p 1 Ω = %.6g W\n', i1^2);
  printf('p 4 Ω = %.6g W\n', 4*(i1 - i3)^2);
  printf('p 8 Ω = %.6g W\n', 8*(i2 - i3)^2);
  printf('p 2 Ω = %.6g W\n', 2*i2^2);
end
