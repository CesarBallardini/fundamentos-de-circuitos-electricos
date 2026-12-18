function problema_2_7()
  % Problema 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.3): ramas y nodos de un circuito.
  % Figura 2.71: una rama por elemento; un nodo por cada unión de elementos.
  % Nodos a = 1, b = 2, c = 3, referencia = 0; una fila por elemento: 12 V, 1, 8, 4, 5 Ω y 2 A.
  ramas = [1 0; 1 2; 2 0; 2 3; 3 0; 3 0];
  printf('ramas = %.6g\n', size(ramas, 1));
  printf('nodos = %.6g\n', numel(unique(ramas)));
end
