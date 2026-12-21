function problema_de_practica_3_2()
  % Problema de práctica 3.2 (Alexander y Sadiku, 3.ª ed., sección 3.2, p. 88): nodal con una fuente controlada.
  % LCK en los nodos 1, 2 y 3 de la figura 3.6, con ix = v2/4.
  % Respuesta del libro: v1 = 80 V, v2 = −64 V, v3 = 156 V.
  A = [5,  -2, -3;   % nodo 1: (v1 − v2)/3 + (v1 − v3)/2 = 10, por 6
       4,  5,  0;    % nodo 2: (v1 − v2)/3 + 4ix = v2/4, con 4ix = v2, por 12
       3,  -6, -4];  % nodo 3: (v1 − v3)/2 = v3/6 + 4ix, por 6
  b = [60; 0; 0];
  x = A \ b;
  printf('v1 = %.6g V\n', x(1));
  printf('v2 = %.6g V\n', x(2));
  printf('v3 = %.6g V\n', x(3));
end
