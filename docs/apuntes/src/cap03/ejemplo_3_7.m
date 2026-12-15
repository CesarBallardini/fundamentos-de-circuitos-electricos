function ejemplo_3_7()
  % Ejemplo 3.7 (Alexander y Sadiku, 3.ª ed., sección 3.5, pp. 99–100): superlazo con una fuente controlada.
  % Superlazo de los lazos 1, 2 y 3, LCK en P y Q y LTK en el lazo 4 (figura 3.24).
  % Respuesta del libro: i1 = −7.5 A, i2 = −2.5 A, i3 = 3.93 A, i4 = 2.143 A.
  A = [2,  6, 4 + 8, -8;       % superlazo: 2i1 + 4i3 + 8(i3 − i4) + 6i2 = 0
       -1, 1, 0,     0;        % nodo P: i2 = i1 + 5
       0,  1, -1,    3;        % nodo Q: i2 = i3 + 3Io, Io = −i4
       0,  0, -8,    2 + 8];   % lazo 4: 2i4 + 8(i4 − i3) + 10 = 0
  b = [0; 5; 0; -10];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
end
