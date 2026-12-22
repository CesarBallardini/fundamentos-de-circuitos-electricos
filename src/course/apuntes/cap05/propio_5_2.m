function propio_5_2()
  % Ejemplo propio 5.2 (apuntes del capítulo 5, sección 5.5): no inversor real con carga.
  % vi = 0.5 V, R1 = 10 kΩ, Rf = 90 kΩ, RL = 2 kΩ; ideal y modelo del 741 (A = 2e5, Ri = 2 MΩ, Ro = 50 Ω).
  % Resultado de los apuntes: vo = 5 V ideal, 4.999742 V con el modelo; vo/vi = 9.998970 con A = 1e5.
  vi = 0.5;
  ideal = nodal({ ...
    {'V', 'p', '0', 0.5}, ...
    {'R', 'n', '0', 10e3}, ...
    {'R', 'n', 'o', 90e3}, ...
    {'R', 'o', '0', 2e3}, ...
    {'OA', 'p', 'n', 'o'}});
  printf('vo ideal = %.6g V\n', ideal.o);
  printf('io ideal = %.6g mA\n', ideal.i_o * 1e3);
  ganancia = 2e5;
  m = nodal({ ...
    {'V', 'p', '0', 0.5}, ...
    {'R', 'n', '0', 10e3}, ...
    {'R', 'n', 'o', 90e3}, ...
    {'R', 'o', '0', 2e3}, ...
    {'AO', 'p', 'n', 'o', ganancia, 2e6, 50.0}});
  s = nodal({ ...
    {'V', 'p', '0', 0.5}, ...
    {'R', 'n', '0', 10e3}, ...
    {'R', 'n', 'o', 90e3}, ...
    {'AO', 'p', 'n', 'o', 2e5, 2e6, 50.0}});
  vd = vi - m.n;
  printf('vo = %.6g V\n', m.o);
  printf('vd = %.6g µV\n', vd * 1e6);
  printf('vo/vi = %.6g\n', m.o / vi);
  printf('Rin = %.6g GΩ\n', vi / (vd / 2e6) / 1e9);
  printf('vo sin carga = %.6g V\n', s.o);
  printf('Rout = %.6g mΩ\n', (s.o - m.o) / (m.o / 2e3) * 1e3);
  ganancias = [1e5 1e3];
  nombres = {'1e5', '1e3'};
  for k = 1:2
    ganancia = ganancias(k);
    m = nodal({ ...
      {'V', 'p', '0', 0.5}, ...
      {'R', 'n', '0', 10e3}, ...
      {'R', 'n', 'o', 90e3}, ...
      {'R', 'o', '0', 2e3}, ...
      {'AO', 'p', 'n', 'o', ganancia, 2e6, 50.0}});
    printf('vo/vi con A de %s = %.6g\n', nombres{k}, m.o / vi);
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
