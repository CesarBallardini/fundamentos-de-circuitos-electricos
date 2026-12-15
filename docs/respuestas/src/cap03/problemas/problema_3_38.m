function problema_3_38()
  % Problema 3.38 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cuatro lazos con dos fuentes de corriente.
  % Superlazo i1–i2, i3 fijada por la fuente de 2 A y LTK en i4; Io = i3 − i4 (figura 3.84).
  A = [6,  6,  -2, -2;   % superlazo i1–i2
       -1, 1,  0,  0;    % fuente de 4 A: i2 − i1 = 4
       0,  0,  1,  0;    % fuente de 2 A: i3 = −2
       0,  -2, -1, 7];   % lazo 4
  b = [24; 4; -2; -9];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('Io = %.6g A\n', i3 - i4);
end
