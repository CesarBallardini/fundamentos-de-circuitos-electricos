function ejemplo_4_8()
  % Ejemplo 4.8 (Alexander y Sadiku, 3.ª ed., sección 4.5, pp. 140–141): equivalente de Thevenin y una carga variable.
  % Thevenin en a-b; IL = VTh/(RTh + RL).
  % Respuesta del libro: VTh = 30 V, RTh = 4 ohm; IL = 3 A, 1.5 A y 0.75 A.
  [vth, rth] = thevenin(circuito(), 'a', '0');
  IL = vth ./ (rth + [6 16 36]);
  printf('VTh = %.6g V\n', vth);
  printf('RTh = %.6g Ω\n', rth);
  printf('IL con 6 Ω = %.6g A\n', IL(1));
  printf('IL con 16 Ω = %.6g A\n', IL(2));
  printf('IL con 36 Ω = %.6g A\n', IL(3));
end

function c = circuito()
  % Filas {tipo, a, b, valor, nombre} del circuito; 0 es la referencia.
  c = {'V', 'p', '0', 32, '';
       'R', 'p', 'm', 4, '';
       'R', 'm', '0', 12, '';
       'I', '0', 'm', 2, '';
       'R', 'm', 'a', 1, ''};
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

function [vth, rth] = thevenin(elementos, a, b)
  % VTh y RTh entre a y b: la tensión a circuito abierto y lo que sube v_ab al inyectar 1 A en a (con las
  % fuentes encendidas, v_ab = VTh + RTh i por linealidad, aunque haya fuentes dependientes).
  s0 = nodal(elementos);
  s1 = nodal([elementos; {'I', b, a, 1, ''}]);
  vth = tension(s0, a) - tension(s0, b);
  rth = tension(s1, a) - tension(s1, b) - vth;
end

function v = tension(s, nodo)
  % Tensión de un nodo; la referencia '0' vale 0.
  v = 0;
  if ~strcmp(nodo, '0')
    v = s.(nodo);
  end
end
