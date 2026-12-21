function problema_de_practica_3_4()
  % Problema de práctica 3.4 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 93): un supernodo de tres nodos.
  % LCK del supernodo {1, 2, 3} de la figura 3.14, multiplicada por 12, y las restricciones de las dos fuentes.
  % Respuesta del libro: v1 = 3.043 V, v2 = −6.956 V, v3 = 0.6522 V.
  A = [6,    3,  4;    % supernodo: v1/2 + v2/4 + v3/3 = 0, por 12
       1,    -1, 0;    % fuente de 10 V: v1 − v2 = 10
       -2.5, -1, 1];   % fuente controlada: v3 − v2 = 5i = 2.5 v1
  b = [0; 10; 0];
  x = A \ b;
  printf('v1 = %.6g V\n', x(1));
  printf('v2 = %.6g V\n', x(2));
  printf('v3 = %.6g V\n', x(3));
end
