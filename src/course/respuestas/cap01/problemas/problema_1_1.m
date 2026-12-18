function problema_1_1()
  % Problema 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga de un número dado de electrones.
  % q = -n e para cada cantidad de electrones.
  e = 1.602176634e-19;                          % carga elemental, C
  n = [6.482e17, 1.24e18, 2.46e19, 1.628e20];   % electrones de a), b), c) y d)
  q = -n * e;                                   % C
  printf('a) q = %.6g C\n', q(1));
  printf('b) q = %.6g C\n', q(2));
  printf('c) q = %.6g C\n', q(3));
  printf('d) q = %.6g C\n', q(4));
end
