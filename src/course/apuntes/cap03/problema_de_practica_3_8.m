function problema_de_practica_3_8()
  % Problema de práctica 3.8 (Alexander y Sadiku, 3.ª ed., sección 3.6, p. 103): la matriz nodal por inspección.
  % G·v = i escrito por inspección para la figura 3.28 (siemens y amperes); el libro pide sólo el sistema.
  % Respuesta del libro: sólo el sistema; resolviéndolo, v1 = 12.35 V, v2 = 27.35 V, v3 = 10.59 V, v4 = 7.529 V.
  G = [1/10 + 1/5 + 1, -1/5, -1,      0;            % nodo 1
       -1/5,           1/5,  0,       0;            % nodo 2
       -1,             0,    1 + 1/4, -1/4;         % nodo 3
       0,              0,    -1/4,    1/4 + 1/2];   % nodo 4
  i = [0; 2 + 1; -1; 3];
  v = G \ i;
  printf('v1 = %.6g V\n', v(1));
  printf('v2 = %.6g V\n', v(2));
  printf('v3 = %.6g V\n', v(3));
  printf('v4 = %.6g V\n', v(4));
end
