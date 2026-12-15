function ejemplo_3_6()
  % Ejemplo 3.6 (Alexander y Sadiku, 3.ª ed., sección 3.4, pp. 96–97): tres lazos con una fuente controlada.
  % LTK en los tres lazos con Io = i1 − i2: el sistema del libro (figura 3.20).
  % Respuesta del libro: i1 = 2.25 A, i2 = 0.75 A, i3 = 1.5 A, Io = 1.5 A.
  A = [11, -5, -6;   % lazo 1, entre 2
       -5, 19, -2;   % lazo 2, entre 2
       -1, -1, 2];   % lazo 3, entre 8
  b = [12; 0; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('Io = %.6g A\n', i1 - i2);
end
