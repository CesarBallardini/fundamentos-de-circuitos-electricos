function problema_13_84()
  % Problema 13.84 (Alexander y Sadiku, 3.ª ed., sección 13.8): primarios en serie de dos transformadores.
  % Análisis nodal modificado con los dos ideales (lo mismo que el .ac de ngspice).
  elementos = {{'Vs', 's', '0', 440}
               {'Z50', 's', 'p', 50}
               {'Zl', 'p', 'q', 80j}
               {'T1', 'q', 'm', 'g', 'r', 2}   % punto del primario arriba (q), del secundario abajo (g)
               {'Z40', 'r', 't', 40}
               {'Zc', 't', 'g', -30j}
               {'T2', '0', 'm', 'u', 'h', 3}   % punto del primario abajo (0), del secundario arriba (u)
               {'Z60', 'u', 'w', 60}
               {'Zl2', 'w', 'h', 50j}
               {'Vg', 'g', '0', 0}             % cada lado se refiere a tierra
               {'Vh', 'h', '0', 0}};
  [v, i] = red(elementos);
  printf('I1 = %s A\n', cplx(i.Zl));
  printf('I2 = %s A\n', cplx(i.Z40));
  printf('I3 = %s A\n', cplx(i.Z60));
end

function [v, i] = red(elementos)
  % Análisis nodal modificado (el de SPICE) de una red de fasores. Cada elemento es una celda cuyo
  % nombre empieza con su tipo:
  %   {'Zx', p, q, z}: impedancia
  %   {'Vx', p, q, valor}: fuente de tensión, V(p) - V(q) = valor
  %   {'Tx', d1, u1, d2, u2, n}: transformador ideal 1:n con los puntos en d1 y d2
  % v.(nodo): tensión de cada nodo (la referencia '0' no está); i.(nombre): corriente de cada
  % elemento, que entra por su primer nodo (en T, la que entra por el punto del secundario).
  nombres = {};
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case {'T'}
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
    if any(elementos{k}{1}(1) == 'VT')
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
      case {'V', 'T'}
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
