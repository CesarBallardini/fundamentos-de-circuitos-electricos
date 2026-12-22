function propio_5_5()
  % Ejemplo propio 5.5 (apuntes del capítulo 5, sección 5.7): medición de corriente con un shunt y modo común.
  % v1 = 2 V, v2 = 2.075 V; R1 = R3 = 5 kΩ, R2 = 200 kΩ, R4 = 200 kΩ o 198 kΩ.
  % Resultado de los apuntes: a) 3.000 V; b) CMRR = 4060 (72.2 dB), vo = 2.97956 V; c) -0.66 A.
  casos = [2 2.075 200e3; 0 1 198e3; 1 0 198e3; 2 2.075 198e3; 2 2 198e3];   % v1, v2, r4
  vo = zeros(1, 5);
  for k = 1:5
    v1 = casos(k, 1); v2 = casos(k, 2); r4 = casos(k, 3);
    v = nodal({ ...
      {'V', 'x1', '0', v1}, ...
      {'V', 'x2', '0', v2}, ...
      {'R', 'x1', 'a', 5e3}, ...
      {'R', 'a', 'o', 200e3}, ...
      {'R', 'x2', 'b', 5e3}, ...
      {'R', 'b', '0', r4}, ...
      {'OA', 'b', 'a', 'o'}});
    vo(k) = v.o;
  end
  c2 = vo(2);
  G = -vo(3);
  Ad = (c2 + G) / 2;
  Acm = c2 - G;
  cmrr = Ad / abs(Acm);
  printf('a) vo = %.6g V\n', vo(1));
  printf('b) coeficiente de v2 = %.6g\n', c2);
  printf('b) Ad = %.6g\n', Ad);
  printf('b) Acm = %.6g\n', Acm);
  printf('b) CMRR = %.6g\n', cmrr);
  printf('b) CMRR en dB = %.6g dB\n', 20 * log10(cmrr));
  printf('b) vo = %.6g V\n', vo(4));
  printf('b) vo por el modo común = %.6g mV\n', vo(5) * 1e3);
  printf('c) error = %.6g A\n', vo(5) * 100 / 3);   % escala: 3 V por 100 A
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
