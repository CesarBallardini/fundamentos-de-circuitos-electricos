function problema_de_practica_3_6()
  % Problema de práctica 3.6 (Alexander y Sadiku, 3.ª ed., sección 3.4, p. 98): tres lazos y una fuente controlada.
  % LTK en los tres lazos de la figura 3.21, con corrientes horarias; la fuente controlada vale 10 Io = 10 i3.
  % Respuesta del libro: Io = −5 A.
  A = [6,  -2, -4;     % lazo 1: −20 + 4(i1 − i3) + 2(i1 − i2) = 0
       -2, 10, -18;    % lazo 2: 2(i2 − i1) + 8(i2 − i3) − 10i3 = 0
       -4, -8, 18];    % lazo 3: 6i3 + 8(i3 − i2) + 4(i3 − i1) = 0
  b = [20; 0; 0];
  x = A \ b;
  printf('i1 = %.6g A\n', x(1));
  printf('i2 = %.6g A\n', x(2));
  printf('i3 = %.6g A\n', x(3));
  printf('Io = %.6g A\n', x(3));
end
