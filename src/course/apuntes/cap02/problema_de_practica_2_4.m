function problema_de_practica_2_4()
  % Problema de práctica 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.3, p. 37): ramas, nodos y lazos de un circuito.
  % Figura 2.14: cada rama por los dos nodos que une (1 arriba a la izquierda, 2 arriba a la derecha, 3 abajo).
  % Respuesta del libro: 5 ramas y 3 nodos; 1 Ω y 2 Ω en paralelo; 4 Ω y la fuente de 10 V en paralelo.
  nombres = {'resistor de 1 Ω', 'resistor de 2 Ω', 'resistor de 5 Ω', 'fuente de 10 V', 'resistor de 4 Ω'};
  ramas = [1 3; 1 3; 1 2; 2 3; 2 3];
  b = rows(ramas);
  n = numel(unique(ramas(:)));
  paralelos = {};
  for k = 1:b
    for m = k+1:b
      if isequal(sort(ramas(k, :)), sort(ramas(m, :)))
        paralelos{end+1} = sprintf('%s y %s', nombres{k}, nombres{m});
      end
    end
  end
  printf('ramas = %d\n', b);
  printf('nodos = %d\n', n);
  printf('lazos independientes = %d\n', b - n + 1);
  printf('en paralelo = %s\n', strjoin(paralelos, '; '));
end
