function propio_5_3()
  % Ejemplo propio 5.3 (apuntes del capítulo 5, sección 5.6): tensión residual en un relé de protección.
  % Sumador de cuatro resistores de 10 kΩ; pico de vo en una vuelta, cada 5°.
  % Resultado de los apuntes: a) 0; b) 1.4 V; c) 19.8 mV con R2 = 10.1 kΩ.
  amplitudes = [2 0.6 2];
  resistencias = [10e3 10e3 10.1e3];
  nombres = {'a) vo pico = %.6g V\n', 'b) vo pico = %.6g V\n', 'c) vo pico = %.6g mV\n'};
  escalas = [1 1 1e3];
  for caso = 1:3
    r2 = resistencias(caso);
    maximo = 0;
    for grados = 0:5:355
      t = grados * pi / 180;
      va = amplitudes(caso) * cos(t);
      vb = 2 * cos(t - 2 * pi / 3);
      vc = 2 * cos(t + 2 * pi / 3);
      v = nodal({ ...
        {'V', 'fa', '0', va}, ...
        {'V', 'fb', '0', vb}, ...
        {'V', 'fc', '0', vc}, ...
        {'R', 'fa', 'n', 10e3}, ...
        {'R', 'fb', 'n', r2}, ...
        {'R', 'fc', 'n', 10e3}, ...
        {'R', 'n', 'o', 10e3}, ...
        {'OA', '0', 'n', 'o'}});
      maximo = max(maximo, abs(v.o));
    end
    printf(nombres{caso}, maximo * escalas(caso));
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
