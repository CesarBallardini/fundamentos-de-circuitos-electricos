function problema_de_practica_3_10()
  % Problema de práctica 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8, p. 106): tensiones de nodo con el simulador.
  % V3 = 200 V es dato; LCK en los nodos 1 y 2 de la figura 3.33, multiplicadas por 60 y por 100.
  % Respuesta del libro: V1 = 240 V (errata: debe decir V1 = −40 V), V2 = 57.14 V, V3 = 200 V.
  V3 = 200;
  A = [3, 0;    % nodo 1: V1/30 + V1/60 = −2, por 60
       0, 7];   % nodo 2: V2/50 + V2/25 + (V2 − V3)/100 = 2, por 100
  b = [-120; 200 + V3];
  x = A \ b;
  printf('V1 = %.6g V\n', x(1));
  printf('V2 = %.6g V\n', x(2));
  printf('V3 = %.6g V\n', V3);
end
