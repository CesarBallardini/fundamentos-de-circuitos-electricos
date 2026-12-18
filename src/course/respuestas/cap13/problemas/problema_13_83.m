function problema_13_83()
  % Problema 13.83 (Alexander y Sadiku, 3.ª ed., sección 13.8): dos transformadores ideales y una fuente controlada.
  % Análisis nodal modificado con los dos ideales y la fuente controlada.
  elementos = {{'Vs', 's', '0', 6}
               {'Z1', 's', 'p', 1}
               {'T1', 'p', '0', 'a', 'g', 2}       % puntos arriba
               {'Zc', 'a', 'b', -10j}
               {'Z8', 'b', 'g', 8}
               {'Z6', 'b', 'c', 6}
               {'Ex', 'c', 'd', 'b', 'g', 2}       % 2Vx, con el + del lado del 6 ohm
               {'T2', 'g', 'd', 'h', 'e', 0.5}     % los dos puntos abajo
               {'Z4', 'e', 'f', 4}
               {'Zl', 'f', 'h', 2j}
               {'Vg', 'g', '0', 0}                 % cada lado se refiere a tierra
               {'Vh', 'h', '0', 0}};
  [v, i] = red(elementos);
  printf('Ix = %s A\n', cplx(i.Zc));
  printf('Vx = %s V\n', cplx(v.b - v.g));
  printf('Vo = %s V\n', cplx(v.e - v.h));
end

function [v, i] = red(elementos)
  % Análisis nodal modificado (el de SPICE) de una red de fasores. Cada elemento es una celda cuyo
  % nombre empieza con su tipo:
  %   {'Zx', p, q, z}: impedancia
  %   {'Vx', p, q, valor}: fuente de tensión, V(p) - V(q) = valor
  %   {'Ex', p, q, cp, cq, g}: fuente controlada, V(p) - V(q) = g (V(cp) - V(cq))
  %   {'Tx', d1, u1, d2, u2, n}: transformador ideal 1:n con los puntos en d1 y d2
  % v.(nodo): tensión de cada nodo (la referencia '0' no está); i.(nombre): corriente de cada
  % elemento, que entra por su primer nodo (en T, la que entra por el punto del secundario).
  nombres = {};
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case {'E', 'T'}
        extremos = e(2:5);
      otherwise
        extremos = e(2:3);
    end
    for m = 1:numel(extremos)
      if ~strcmp(extremos{m}, '0') && ~any(strcmp(nombres, extremos{m}))
        nombres{end + 1} = extremos{m};
      end
    end
  end
  nodos = numel(nombres);
  for k = 1:numel(elementos)
    if any(elementos{k}{1}(1) == 'VET')
      nombres{end + 1} = elementos{k}{1};
    end
  end
  A = zeros(numel(nombres));
  b = zeros(numel(nombres), 1);
  ix = @(x) find(strcmp(nombres, x));   % vacío para la referencia '0': esa fila o columna no se suma
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'Z'
        p = ix(e{2}); q = ix(e{3}); y = 1 / e{4};
        A(p, p) = A(p, p) + y; A(q, q) = A(q, q) + y;
        A(p, q) = A(p, q) - y; A(q, p) = A(q, p) - y;
      case 'V'
        p = ix(e{2}); q = ix(e{3}); r = ix(e{1});
        A(p, r) = A(p, r) + 1; A(q, r) = A(q, r) - 1;
        A(r, p) = A(r, p) + 1; A(r, q) = A(r, q) - 1;
        b(r) = e{4};
      case 'E'
        p = ix(e{2}); q = ix(e{3}); cp = ix(e{4}); cq = ix(e{5}); r = ix(e{1});
        A(p, r) = A(p, r) + 1; A(q, r) = A(q, r) - 1;
        A(r, p) = A(r, p) + 1; A(r, q) = A(r, q) - 1;
        A(r, cp) = A(r, cp) - e{6}; A(r, cq) = A(r, cq) + e{6};
      case 'T'
        r = ix(e{1}); n = e{6};
        signo = [-n, n, 1, -1];   % d1, u1, d2, u2
        for m = 1:4
          x = ix(e{m + 1});
          A(x, r) = A(x, r) + signo(m); A(r, x) = A(r, x) + signo(m);
        end
    end
  end
  x = A \ b;
  tension = @(n) sum(x(ix(n)));   % 0 en la referencia
  v = struct();
  i = struct();
  for m = 1:nodos
    v.(nombres{m}) = x(m);
  end
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'Z'
        i.(e{1}) = (tension(e{2}) - tension(e{3})) / e{4};
      case {'V', 'E', 'T'}
        i.(e{1}) = x(ix(e{1}));
    end
  end
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
