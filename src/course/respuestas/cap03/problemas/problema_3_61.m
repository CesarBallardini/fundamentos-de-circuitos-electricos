function problema_3_61()
  % Problema 3.61 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): ganancia de corriente con una fuente controlada.
  % Por lazos con is = 1 A: i1 = is y LTK en los otros dos lazos; io/is = i3/i1 (figura 3.105).
  A = [1,    0,    0;     % fuente de corriente: i1 = is = 1 A
       -180, 200,  0;     % lazo 2, con vo = 30(i1 − i2)
       150,  -150, 50];   % lazo 3
  b = [1; 0; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('io/is = %.6g\n', i3/i1);
end
