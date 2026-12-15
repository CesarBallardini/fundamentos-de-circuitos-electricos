function problema_3_51()
  % Problema 3.51 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.14 por lazos.
  % i1 = 5 A; LTK en los dos lazos inferiores; vo = 4(i2 − i3) (figura 3.96).
  i1 = 5;   % la fuente de 5 A fija el lazo superior
  A = [1 + 2 + 4, -4;       % lazo 2
       -4,        4 + 8];   % lazo 3
  b = [40 + 2*i1; 20];
  x = A \ b;
  i2 = x(1); i3 = x(2);
  printf('vo = %.6g V\n', 4*(i2 - i3));
end
