function ejemplo_2_4()
  % Ejemplo 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.3, pp. 36–37): ramas, nodos y lazos de un circuito.
  % Cada fila es una rama, con los dos nodos que une (figuras 2.12 y 2.13).
  % Respuesta del libro: 4 ramas, 3 nodos y 2 lazos independientes.
  ramas = [1 3;    % fuente de 10 V
           1 2;    % resistor de 5 Ω
           2 3;    % resistor de 6 Ω
           2 3];   % fuente de corriente de 2 A
  b = size(ramas, 1);
  n = numel(unique(ramas));
  printf('ramas = %d\n', b);
  printf('nodos = %d\n', n);
  printf('lazos independientes = %d\n', b - n + 1);   % ecuación (2.12): b = l + n - 1
end
