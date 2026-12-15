function ejemplo_3_11()
  % Ejemplo 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8, pp. 106–107): fuente de tensión controlada por tensión.
  % Planteo MNA: incógnitas [vs; va; vx; vb; iV; iE]; E1 agrega la fila vb − vx = 3vo, con vo = vb.
  % Respuesta del libro: i1 = i2 = 1.333 A, i3 = 2.67 A.
  A = [1/4,  -1/4,                0,    0,             1, 0;    % nodo s
       -1/4, 1/4 + 1/2 + 1 + 1/2, -1/2, -1,            0, 0;    % nodo a
       0,    -1/2,                1/2,  0,             0, -1;   % nodo x
       0,    -1,                  0,    1 + 1/8 + 1/4, 0, 1;    % nodo b
       1,    0,                   0,    0,             0, 0;    % fuente: vs = 24
       0,    0,                   -1,   1 - 3,         0, 0];   % E1: vb − vx = 3vo, vo = vb
  b = [0; 0; 0; 0; 24; 0];
  x = A \ b;
  vs = x(1); va = x(2); vx = x(3); vb = x(4); iV = x(5); iE = x(6);
  P = [(vs - va)^2/4, va^2/2, (va - vb)^2/1, (va - vx)^2/2, vb^2/8, vb^2/4, vs*iV, (vb - vx)*iE];   % R1 a R6, V 24 V, E1
  suma = round((sum(P)) * 1e9) / 1e9 + 0;   % sin el ruido de redondeo (ni −0)
  printf('i1 = %.6g A\n', va/2);
  printf('i2 = %.6g A\n', vb/8);
  printf('i3 = %.6g A\n', vb/4);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
