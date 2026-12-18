function problema_4_11()
  % Problema 4.11 (Alexander y Sadiku, 3.ª ed., sección 4.3): corriente y tensión del resistor de 10 Ω.
  % Superposición: cada fuente sola (las demás apagadas), por análisis nodal; las dependientes quedan.
  aportes_io = superposicion(circuito(), @(s) s.i_io);
  aportes_vo = superposicion(circuito(), @(s) s.l - s.m);
  printf('io = %.6g A\n', sum(aportes_io));
  printf('io por 6 A = %.6g A\n', aportes_io(1));
  printf('io por 30 V = %.6g A\n', aportes_io(2));
  printf('vo = %.6g V\n', sum(aportes_vo));
  printf('vo por 6 A = %.6g V\n', aportes_vo(1));
  printf('vo por 30 V = %.6g V\n', aportes_vo(2));
end

function c = circuito()
  % Filas {tipo, a, b, valor, nombre} del circuito; 0 es la referencia.
  c = {'I', '0', 'l', 6, '';
       'R', 'l', '0', 40, '';
       'V', 'l', 'l2', 0, 'io';
       'R', 'l2', 'm', 10, '';
       'F', '0', 'm', {'i_io', 4}, '';
       'R', 'm', 'r', 20, '';
       'V', '0', 'r', 30, ''};
end

function s = nodal(elementos)
  % Tensiones de nodo y corrientes de las fuentes de tensión, por análisis nodal modificado.
  % Cada fila es {tipo, a, b, valor, nombre} y '0' es la referencia: 'R' resistor de valor ohm; 'I' fuente de
  % corriente que sale del nodo a y entra al b; 'V' fuente de tensión con v_a - v_b = valor, cuya corriente (de a
  % a b por dentro de la fuente) queda en s.i_<nombre>; 'E' fuente de tensión y 'F' fuente de corriente (de a a b)
  % dependientes, de valor suma de ganancia*control, con valor = {control, ganancia; ...}, donde un control es un
  % nodo (su tensión) o 'i_<nombre>'. LCK en cada nodo y una ecuación por fuente de tensión.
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
      case 'F'
        for c = 1:size(valor, 1)
          x = posicion(incognitas, valor{c, 1});
          A(ia, x) = A(ia, x) + valor{c, 2};
          A(ib, x) = A(ib, x) - valor{c, 2};
        end
      otherwise   % 'V' o 'E': su corriente es una incógnita más y su ecuación, una fila más
        fila = fila + 1;
        A(ia, fila) = A(ia, fila) + 1;
        A(ib, fila) = A(ib, fila) - 1;
        A(fila, ia) = A(fila, ia) + 1;
        A(fila, ib) = A(fila, ib) - 1;
        if strcmp(tipo, 'V')
          z(fila) = valor;
        else
          for c = 1:size(valor, 1)
            x = posicion(incognitas, valor{c, 1});
            A(fila, x) = A(fila, x) - valor{c, 2};
          end
        end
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

function aportes = superposicion(elementos, salida)
  % Aporte de cada fuente independiente a salida(s): esa fuente sola, las demás apagadas (V en corto, I abierta).
  % Las fuentes dependientes quedan siempre; las de 0 V (amperímetros) no se apagan.
  fuentes = [];
  for k = 1:size(elementos, 1)
    if any(strcmp(elementos{k, 1}, {'V', 'I'})) && elementos{k, 4} ~= 0
      fuentes(end + 1) = k;
    end
  end
  aportes = zeros(1, numel(fuentes));
  for k = 1:numel(fuentes)
    sola = elementos;
    for j = setdiff(fuentes, fuentes(k))
      sola{j, 4} = 0;
    end
    aportes(k) = salida(nodal(sola));
  end
end
