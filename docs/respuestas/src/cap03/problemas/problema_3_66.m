function problema_3_66()
  % Problema 3.66 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos con siete fuentes.
  % LTK en los cinco lazos; las ecuaciones y la solución del sistema de 5 × 5 (figura 3.110).
  A = [30, -4, -6, -2, 0;     % lazo 1
       -4, 30, 0,  -2, -6;    % lazo 2
       -6, 0,  18, -4, 0;     % lazo 3
       -2, -2, -4, 12, -4;    % lazo 4
       0,  -6, 0,  -4, 18];   % lazo 5
  b = [-12; -16; 30; 0; -32];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4); i5 = x(5);
  printf('ecuaciones = %s\n', '30i1 − 4i2 − 6i3 − 2i4 = −12, −4i1 + 30i2 − 2i4 − 6i5 = −16, −6i1 + 18i3 − 4i4 = 30, −2i1 − 2i2 − 4i3 + 12i4 − 4i5 = 0, −6i2 − 4i4 + 18i5 = −32');
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
  printf('i5 = %.6g A\n', i5);
end
