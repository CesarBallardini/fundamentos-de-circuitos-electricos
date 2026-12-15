function problema_2_5()
  % Problema 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.3): nodos, ramas y lazos de un grafo.
  % Figura 2.69 en una grilla; cada segmento es una rama y cada vértice, un nodo; l = b - n + 1.
  % Cada fila es una rama: x1 y1 x2 y2.
  ramas = [0 0 1 0; 1 0 2 0; 2 0 3 0;
           0 1 1 1; 1 1 2 1; 2 1 3 1;
           0 0 0 1; 1 0 1 1; 2 0 2 1; 3 0 3 1;
           0 1 1 0; 2 1 3 0;
           1 1 2 2; 2 2 3 1; 2 1 2 2];
  n = size(unique([ramas(:, 1:2); ramas(:, 3:4)], 'rows'), 1);
  b = size(ramas, 1);
  printf('nodos = %.6g\n', n);
  printf('ramas = %.6g\n', b);
  printf('lazos independientes = %.6g\n', b - n + 1);
end
