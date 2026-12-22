function problema_de_practica_6_15()
  % Problema de práctica 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 240): una computadora analógica.
  % vo'' + 3vo' + 2vo = 4 cos 10t, vo(0) = 2, vo'(0) = 0: c1 exp(-t) + c2 exp(-2t) + A cos 10t + B sen 10t.
  % Respuesta del libro: la figura 6.41, con RC = 1 s.
  x = [-98 30; -30 -98] \ [4; 0];          % particular A cos 10t + B sen 10t
  A = x(1); B = x(2);
  c = [1 1; -1 -2] \ [2 - A; -10 * B];     % vo(0) = 2 y vo'(0) = 0
  c1 = c(1); c2 = c(2);
  vo = @(t) c1 * exp(-t) + c2 * exp(-2 * t) + A * cos(10 * t) + B * sin(10 * t);
  printf('A = %.6g V\n', A);
  printf('B = %.6g V\n', B);
  printf('c1 = %.6g V\n', c1);
  printf('c2 = %.6g V\n', c2);
  printf('vo(0.5 s) = %.6g V\n', vo(0.5));
  printf('vo(1 s) = %.6g V\n', vo(1));
  printf('vo(2 s) = %.6g V\n', vo(2));
  printf('vo(3 s) = %.6g V\n', vo(3));
end
