function propio_3_6()
  % Ejemplo propio 3.6 (apuntes del capítulo 3, sección 3.7): el mismo circuito por los dos métodos.
  % Análisis nodal (dos ecuaciones, va = 30 V es dato) y análisis de lazo (tres ecuaciones) de la escalera.
  % Resultado de los apuntes: v1 = 18 V, v2 = 6 V; i1 = 6 A, i2 = 1.5 A, i3 = 0.5 A.
  G = [1/2 + 1/4 + 1/8, -1/8;                % nodo 1
       -1/8,            1/8 + 1/6 + 1/12];   % nodo 2
  R = [6,  -4, 0;     % lazo 1: −30 + 2i1 + 4(i1 − i2) = 0
       -4, 18, -6;    % lazo 2: 4(i2 − i1) + 8i2 + 6(i2 − i3) = 0
       0,  -6, 18];   % lazo 3: 6(i3 − i2) + 12i3 = 0
  v = G \ [30/2; 0];
  i = R \ [30; 0; 0];
  printf('v1 = %.6g V\n', v(1));
  printf('v2 = %.6g V\n', v(2));
  printf('i1 = %.6g A\n', i(1));
  printf('i2 = %.6g A\n', i(2));
  printf('i3 = %.6g A\n', i(3));
end
