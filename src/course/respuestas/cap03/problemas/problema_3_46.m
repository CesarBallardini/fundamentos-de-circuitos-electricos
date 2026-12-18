function problema_3_46()
  % Problema 3.46 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos lazos con una fuente controlada por tensión.
  % LTK en los dos lazos con vo = 3 i1 (figura 3.92).
  A = [3 + 8,    -8;       % lazo 1
       -8 + 2*3, 8 + 6];   % lazo 2: 2vo = 6 i1
  b = [12; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
end
