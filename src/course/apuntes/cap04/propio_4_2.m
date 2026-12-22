function propio_4_2()
  % Ejemplo propio 4.2 (apuntes del capítulo 4, sección 4.3): dos generadores y la corriente de una línea.
  % Matriz nodal de las barras 1, 2, 3, resuelta con cada generador solo, con los dos y con el redespacho.
  % Resultado de los apuntes: i12 = 2 A, i13 = 8 A (6 A por G1 y 2 A por G2), i23 = 7 A; redespacho: 7.8 A.
  G = [1 + 0.5, -1,       -0.5;
       -1,       1 + 0.5, -0.5;
       -0.5,    -0.5,      0.5 + 0.5 + 0.2];
  v = G \ [10; 5; 0];
  g1 = G \ [10; 0; 0];
  g2 = G \ [0; 5; 0];
  rd = G \ [9; 6; 0];
  printf('v1 = %.6g V\n', v(1));
  printf('v2 = %.6g V\n', v(2));
  printf('v3 = %.6g V\n', v(3));
  printf('i12 = %.6g A\n', (v(1) - v(2)) / 1);
  printf('i13 = %.6g A\n', (v(1) - v(3)) / 2);
  printf('i23 = %.6g A\n', (v(2) - v(3)) / 2);
  printf('i13 por G1 = %.6g A\n', (g1(1) - g1(3)) / 2);
  printf('i13 por G2 = %.6g A\n', (g2(1) - g2(3)) / 2);
  printf('P línea 1-3 = %.6g W\n', (v(1) - v(3))^2 / 2);
  printf('i13 redespachada = %.6g A\n', (rd(1) - rd(3)) / 2);
end
