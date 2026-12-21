function problema_de_practica_3_1()
  % Problema de práctica 3.1 (Alexander y Sadiku, 3.ª ed., sección 3.2, p. 85): nodal con dos fuentes de corriente.
  % LCK en los nodos 1 y 2 de la figura 3.4, multiplicada por 6 y por 42.
  % Respuesta del libro: v1 = −2 V, v2 = −14 V.
  A = [4,  -1;    % nodo 1: v1/2 + (v1 − v2)/6 = 1, por 6
       -7, 13];   % nodo 2: (v2 − v1)/6 + v2/7 = −4, por 42
  b = [6; -168];
  x = A \ b;
  printf('v1 = %.6g V\n', x(1));
  printf('v2 = %.6g V\n', x(2));
end
