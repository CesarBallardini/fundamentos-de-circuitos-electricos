function propio_1_1()
  % Ejemplo propio 1.1 (apuntes del capítulo 1, sección 1.3): de la carga a la corriente y de vuelta.
  % i = dq/dt con q = 4(1 - e^(-5t)) mC; Q = ∫ i dt entre 0 y 0.2 s (con integral, en forma numérica); n = Q/|e|.
  % Resultado de los apuntes: i(0) = 20 mA, i(0.2 s) = 7.3576 mA, Q = 2.5285 mC, n = 1.578e16.
  corriente = @(t) 20 * exp(-5 * t);     % mA: dq/dt de q = 4(1 - e^(-5t)) mC
  Q = integral(corriente, 0, 0.2);       % mA·s = mC
  printf('i(0) = %.6g mA\n', corriente(0));
  printf('i(0.2 s) = %.6g mA\n', corriente(0.2));
  printf('Q = %.6g mC\n', Q);
  printf('n = %.6g\n', Q * 1e-3 / 1.602e-19);
end
