function problema_4_3()
  % Problema 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.2): puente de cinco resistores iguales.
  % Análisis nodal en a) 1 V y 1 ohm, b) 10 V y 1 ohm, c) 10 V y 10 ohm; io = vo/R.
  sa = nodal(circuito(1, 1));
  sb = nodal(circuito(10, 1));
  sc = nodal(circuito(10, 10));
  printf('a) vo = %.6g V\n', sa.d);
  printf('a) io = %.6g A\n', sa.d / 1);
  printf('b) vo = %.6g V\n', sb.d);
  printf('b) io = %.6g A\n', sb.d / 1);
  printf('c) vo = %.6g V\n', sc.d);
  printf('c) io = %.6g A\n', sc.d / 10);
end

function c = circuito(vs, r)
  % Filas {tipo, a, b, valor, nombre} del circuito; 0 es la referencia.
  c = {'V', 'a', '0', vs, '';
       'R', 'a', 'd', r, '';
       'R', 'a', 'b', r, '';
       'R', 'b', '0', r, '';
       'R', 'b', 'd', r, '';
       'R', 'd', '0', r, ''};
end

function s = nodal(elementos)
  % Tensiones de nodo y corrientes de las fuentes de tensión, por análisis nodal modificado.
  % Cada fila es {tipo, a, b, valor, nombre} y '0' es la referencia: 'R' resistor de valor ohm; 'I' fuente de
  % corriente que sale del nodo a y entra al b; 'V' fuente de tensión con v_a - v_b = valor, cuya corriente (de a
  % a b por dentro de la fuente) queda en s.i_<nombre>. LCK en cada nodo y una ecuación por fuente de tensión.
  nodos = {};
  fuentes = {};
  for k = 1:size(elementos, 1)
    for j = 2:3
      if ~strcmp(elementos{k, j}, '0') && ~any(strcmp(nodos, elementos{k, j}))
        nodos{end + 1} = elementos{k, j};
      end
    end
    if any(strcmp(elementos{k, 1}, {'V', 'E'}))
      fuentes{end + 1} = ['i_' elementos{k, 5}];
    end
  end
  incognitas = [nodos fuentes];
  n = numel(incognitas);
  A = zeros(n + 1);   % la fila y la columna n + 1 son la referencia: se descartan al resolver
  z = zeros(n + 1, 1);
  fila = numel(nodos);
  for k = 1:size(elementos, 1)
    [tipo, a, b, valor] = elementos{k, 1:4};
    ia = posicion(incognitas, a);
    ib = posicion(incognitas, b);
    switch tipo
      case 'R'
        A([ia ib], [ia ib]) = A([ia ib], [ia ib]) + [1 -1; -1 1] / valor;
      case 'I'
        z(ia) = z(ia) - valor;
        z(ib) = z(ib) + valor;
      otherwise   % 'V': su corriente es una incógnita más y su ecuación, una fila más
        fila = fila + 1;
        A(ia, fila) = A(ia, fila) + 1;
        A(ib, fila) = A(ib, fila) - 1;
        A(fila, ia) = A(fila, ia) + 1;
        A(fila, ib) = A(fila, ib) - 1;
        z(fila) = valor;
    end
  end
  x = A(1:n, 1:n) \ z(1:n);
  s = struct();
  for k = 1:n
    if ~strcmp(incognitas{k}, 'i_')
      s.(incognitas{k}) = x(k);
    end
  end
end

function k = posicion(incognitas, nombre)
  % Índice de una incógnita; la referencia '0' va a la fila n + 1, que se descarta.
  k = find(strcmp(incognitas, nombre));
  if isempty(k)
    k = numel(incognitas) + 1;
  end
end
