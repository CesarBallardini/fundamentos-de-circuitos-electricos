function problema_13_35()
  % Problema 13.35 (Alexander y Sadiku, 3.ª ed., sección 13.4): tres mallas unidas sólo por inducción.
  % Análisis nodal modificado; las tres mallas se refieren a tierra con fuentes de 0 V.
  elementos = {{'Vs', 's', '0', 16}
               {'Z10', 's', 'p', 10}
               {'L1', 'p', '0', 4j}    % punto arriba
               {'L2', 'g', 'q', 6j}    % punto abajo (g)
               {'K12', 'L1', 'L2', 2j}
               {'Z30', 'q', 'r', 30}
               {'L3', 'r', 'g', 20j}   % punto arriba (r)
               {'L4', 'u', 'h', 15j}   % punto arriba (u)
               {'K34', 'L3', 'L4', 12j}
               {'Z5', 'u', 'w', 5}
               {'Zc', 'w', 'h', -4j}
               {'Vg', 'g', '0', 0}
               {'Vh', 'h', '0', 0}};
  [v, i] = red(elementos);
  printf('I1 = %s A\n', cplx(i.L1));
  printf('I2 = %s A\n', cplx(i.Z30));
  printf('I3 = %s A\n', cplx(i.Z5));
end

function [v, i] = red(elementos)
  % Análisis nodal modificado (el de SPICE) de una red de fasores. Cada elemento es una celda cuyo
  % nombre empieza con su tipo:
  %   {'Zx', p, q, z}: impedancia
  %   {'Vx', p, q, valor}: fuente de tensión, V(p) - V(q) = valor
  %   {'Lx', punto, otro, jwL}: bobina; su tensión es jwL I más la mutua de cada K
  %   {'Kx', 'La', 'Lb', jwM}: inductancia mutua entre dos bobinas
  % v.(nodo): tensión de cada nodo (la referencia '0' no está); i.(nombre): corriente de cada
  % elemento, que entra por su primer nodo.
  nombres = {};
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'K'
        extremos = {};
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
    if any(elementos{k}{1}(1) == 'VL')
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
      case 'L'
        p = ix(e{2}); q = ix(e{3}); r = ix(e{1});
        A(p, r) = A(p, r) + 1; A(q, r) = A(q, r) - 1;
        A(r, p) = A(r, p) + 1; A(r, q) = A(r, q) - 1;
        A(r, r) = A(r, r) - e{4};
      case 'K'
        la = ix(e{2}); lb = ix(e{3});
        A(la, lb) = A(la, lb) - e{4}; A(lb, la) = A(lb, la) - e{4};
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
      case {'V', 'L'}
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
