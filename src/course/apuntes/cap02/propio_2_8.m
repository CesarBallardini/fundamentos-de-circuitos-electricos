function propio_2_8()
  % Ejemplo propio 2.8 (apuntes del capítulo 2, sección 2.3): topología de una red de tres barras.
  % Ramas por los nodos que unen (0 es tierra): Vs 1-0, R12 1-2, R23 2-3, R13 1-3, R2 2-0, R3 3-0.
  % Resultado de los apuntes: 6 ramas, 4 nodos, 3 lazos (2 con R13 abierta), ningún par en serie ni en paralelo.
  ramas = [1 0; 1 2; 2 3; 1 3; 2 0; 3 0];
  b = rows(ramas);
  nodos = unique(ramas(:));
  n = numel(nodos);
  en_paralelo = 0;
  for k = 1:b
    for m = k+1:b
      en_paralelo = en_paralelo + isequal(sort(ramas(k, :)), sort(ramas(m, :)));
    end
  end
  grado = arrayfun(@(x) sum(any(ramas == x, 2)), nodos);
  printf('ramas = %d\n', b);
  printf('nodos = %d\n', n);
  printf('lazos independientes = %d\n', b - n + 1);
  printf('lazos sin R13 = %d\n', (b - 1) - n + 1);
  printf('pares en paralelo = %d\n', en_paralelo);
  printf('pares en serie = %d\n', sum(grado == 2));
end
