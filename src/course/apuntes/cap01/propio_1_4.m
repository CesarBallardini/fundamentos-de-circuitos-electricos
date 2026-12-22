function propio_1_4()
  % Ejemplo propio 1.4 (apuntes del capítulo 1, sección 1.6): una fuente que absorbe potencia.
  % Cuatro elementos en paralelo con vab = 10 V; p4 del balance de potencia, i4 = p4/vab.
  % Resultado de los apuntes: p1 = -60 W, p2 = 40 W, p3 = -20 W, p4 = 40 W, i4 = 4 A (entra por el +).
  vab = 10; ix = 4;          % V, A
  p1 = -vab * 6;             % los 6 A salen por el +
  p2 = vab * ix;             % ix entra por el +
  p3 = -vab * 0.5 * ix;      % 0.5 ix sale por el +
  p4 = -(p1 + p2 + p3);      % balance de potencia
  printf('p1 = %.6g W\n', p1);
  printf('p2 = %.6g W\n', p2);
  printf('p3 = %.6g W\n', p3);
  printf('p4 = %.6g W\n', p4);
  printf('i4 = %.6g A\n', p4 / vab);
end
