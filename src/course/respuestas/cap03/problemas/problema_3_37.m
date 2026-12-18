function problema_3_37()
  % Problema 3.37 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.8 por lazos.
  % LTK en los dos lazos de la figura 3.57 con vo = −2 i1.
  A = [2 + 3 + 1, -1;       % lazo 1
       -1 - 4*2,  1 + 5];   % lazo 2: 4vo = −8 i1
  b = [-3; 3];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('vo = %.6g V\n', -2*i1);
end
