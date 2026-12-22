function propio_4_3()
  % Ejemplo propio 4.3 (apuntes del capítulo 4, sección 4.4): reducción de una escalera.
  % Transformaciones de fuente hasta una fuente de corriente sobre la carga; comprobación nodal y potencias.
  % Resultado de los apuntes: vB = 28 V, vA = 26.67 V; la fuente de 36 V entrega 56 W y la de 3 A, 84 W.
  i1 = 36 / 6; r1 = 6;
  r2 = 1 / (1/r1 + 1/12);
  e2 = i1 * r2; r3 = r2 + 2;
  i_b = e2 / r3 + 3; r_b = 1 / (1/r3 + 1/12);
  G = [1/6 + 1/12 + 1/2, -1/2;
       -1/2,              1/2 + 1/12];
  x = G \ [36/6; 3];
  printf('vB = %.6g V\n', i_b * r_b);
  printf('vB nodal = %.6g V\n', x(2));
  printf('vA = %.6g V\n', x(1));
  printf('P de 36 V = %.6g W\n', 36 * (36 - x(1)) / 6);
  printf('P de 3 A = %.6g W\n', 3 * x(2));
end
