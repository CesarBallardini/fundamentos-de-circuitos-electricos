function problema_de_practica_5_12()
  % Problema de práctica 5.12 (Alexander y Sadiku, 3.ª ed., sección 5.10, p. 198): CDA de tres bits.
  % Pesos 1, 0.5 y 0.25 V. Respuesta del libro: a) 0.5 V, b) 1.5 V, c) [101], d) [111].
  modulos = zeros(1, 8);
  for k = 0:7
    bits = dec2bin(k, 3) - '0';
    x1 = bits(1); x2 = bits(2); x3 = bits(3);
    v = nodal({ ...
      {'V', 'b1', '0', x1}, ...
      {'V', 'b2', '0', x2}, ...
      {'V', 'b3', '0', x3}, ...
      {'R', 'b1', 'n', 10e3}, ...
      {'R', 'b2', 'n', 20e3}, ...
      {'R', 'b3', 'n', 40e3}, ...
      {'R', 'n', 'o', 10e3}, ...
      {'OA', '0', 'n', 'o'}});
    modulos(k + 1) = abs(v.o);
  end
  printf('a) |Vo| = %.6g V\n', modulos(bin2dec('010') + 1));
  printf('b) |Vo| = %.6g V\n', modulos(bin2dec('110') + 1));
  incisos = {'c', 'd'};
  tensiones = [1.25 1.75];
  for j = 1:2
    k = find(abs(modulos - tensiones(j)) < 1e-9) - 1;
    printf('%s) palabra = %s\n', incisos{j}, dec2bin(k, 3));
    printf('%s) |Vo| con esa palabra = %.6g V\n', incisos{j}, modulos(k + 1));
  end
end

function v = nodal(elementos)
  % Análisis nodal modificado de un circuito de cd con amplificadores operacionales.
  % Cada elemento es una celda: {'R', a, b, ohm}; {'V', a, b, volt}, con va - vb = volt; {'I', a, b, amp}, que
  % sale del nodo a y entra al nodo b; {'OA', p, n, o}, amplificador ideal: vp = vn, sin corriente por las
  % entradas; {'AO', p, n, o, A, Ri, Ro}, modelo de ganancia finita: Ri entre las entradas y la fuente
  % A (vp - vn) detrás de Ro. El nodo '0' es la referencia. Incógnitas: las tensiones de nodo, la corriente de
  % cada fuente de tensión y la corriente io que cada amplificador entrega por su salida. Devuelve una
  % estructura: v.(nodo) es la tensión de cada nodo y v.(['i_' o]) la corriente io del amplificador de salida o.
  nodos = {};
  for e = 1:numel(elementos)
    el = elementos{e};
    for c = 2:3 + any(strcmp(el{1}, {'OA', 'AO'}))
      if ~strcmp(el{c}, '0') && ~any(strcmp(el{c}, nodos))
        nodos{end + 1} = el{c};
      end
    end
  end
  tipos = cellfun(@(el) el{1}, elementos, 'UniformOutput', false);
  ramas = elementos(ismember(tipos, {'V', 'OA', 'AO'}));   % cada una agrega una incógnita: su corriente
  N = numel(nodos);
  tam = N + numel(ramas);
  M = zeros(tam);
  z = zeros(tam, 1);
  k = @(x) find(strcmp(x, nodos));   % índice del nodo x; vacío para la referencia
  for e = 1:numel(elementos)
    el = elementos{e};
    if strcmp(el{1}, 'R')
      M = conductancia(M, k(el{2}), k(el{3}), 1 / el{4});
    elseif strcmp(el{1}, 'I')   % la corriente sale de a y entra a b
      z(k(el{2})) = z(k(el{2})) - el{4};
      z(k(el{3})) = z(k(el{3})) + el{4};
    elseif strcmp(el{1}, 'AO')   % Ri entre las entradas
      M = conductancia(M, k(el{2}), k(el{3}), 1 / el{6});
    end
  end
  for r = 1:numel(ramas)
    el = ramas{r};
    j = N + r;
    a = k(el{2});
    b = k(el{3});
    if strcmp(el{1}, 'V')
      M(a, j) = M(a, j) + 1;   % la corriente de la fuente sale de a por dentro de ella
      M(b, j) = M(b, j) - 1;
      M(j, a) = M(j, a) + 1;   % va - vb = volt
      M(j, b) = M(j, b) - 1;
      z(j) = el{4};
    else
      o = k(el{4});
      ganancia = 1;
      if strcmp(el{1}, 'AO')
        ganancia = el{5};
      end
      M(o, j) = M(o, j) - 1;   % io entra al nodo de salida
      M(j, a) = M(j, a) + ganancia;   % ideal: vp - vn = 0
      M(j, b) = M(j, b) - ganancia;
      if strcmp(el{1}, 'AO')   % A (vp - vn) - Ro io - vo = 0
        M(j, j) = M(j, j) - el{7};
        M(j, o) = M(j, o) - 1;
      end
    end
  end
  x = M \ z;
  v = struct();
  for j = 1:N
    v.(nodos{j}) = x(j);
  end
  for r = 1:numel(ramas)
    if ~strcmp(ramas{r}{1}, 'V')
      v.(['i_' ramas{r}{4}]) = x(N + r);
    end
  end
end

function M = conductancia(M, a, b, g)
  % Suma la conductancia g entre los nodos de índices a y b (vacío: la referencia).
  M(a, a) = M(a, a) + g;
  M(b, b) = M(b, b) + g;
  M(a, b) = M(a, b) - g;
  M(b, a) = M(b, a) - g;
end
