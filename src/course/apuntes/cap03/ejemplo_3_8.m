function ejemplo_3_8()
  % Ejemplo 3.8 (Alexander y Sadiku, 3.ª ed., sección 3.6, pp. 102–103): la matriz de conductancias por inspección.
  % Matriz de conductancias por inspección (figura 3.27); el libro sólo plantea el sistema.
  % Respuesta del libro: sólo el sistema; resolviéndolo, v1 = 13.90 V, v2 = 5.845 V, v3 = 3.348 V, v4 = 7.547 V.
  A = [1/10 + 1/5, -1/5,            0,               0;                  % nodo 1
       -1/5,       1/5 + 1/8 + 1/1, -1/8,            -1/1;               % nodo 2
       0,          -1/8,            1/8 + 1/8 + 1/4, -1/8;               % nodo 3
       0,          -1/1,            -1/8,            1/8 + 1/2 + 1/1];   % nodo 4
  b = [3; -1 - 2; 0; 2 + 4];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); v4 = x(4);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
