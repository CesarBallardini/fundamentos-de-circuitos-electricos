function problema_13_20()
  % Problema 13.20 (Alexander y Sadiku, 3.ª ed., sección 13.3): corrientes y energía de dos bobinas acopladas.
  % Análisis nodal modificado; w = L1 i1^2/2 + L2 i2^2/2 + M i1 i2 con i = sqrt(2) Re(I e^(jwt)).
  omega = 1000;
  elementos = {{'Is', '0', 'a', 3j}
               {'Z4', 'a', '0', 4}
               {'L1', 'a', 'b', 10j}   % punto a la izquierda (a)
               {'Zc', 'b', '0', -5j}
               {'L2', 'b', 'c', 10j}   % punto a la izquierda (b)
               {'K12', 'L1', 'L2', 5j}
               {'Z8', 'c', 'd', 8}
               {'Vs', 'd', '0', 20}};
  [v, i] = red(elementos);
  L = 10e-3; M = 5e-3; t = 2e-3;
  i1 = sqrt(2) * real(i.L1 * exp(1j * omega * t));   % fasor eficaz: pico sqrt(2) |I|
  i2 = sqrt(2) * real(i.L2 * exp(1j * omega * t));
  w = 0.5 * L * i1^2 + 0.5 * L * i2^2 + M * i1 * i2;
  printf('I1 = %s A\n', cplx(i.L1));
  printf('I2 = %s A\n', cplx(i.L2));
  printf('I3 = %s A\n', cplx(i.Zc));
  printf('w(2 ms) = %.6g J\n', w);
end

function [v, i] = red(elementos)
  % Análisis nodal modificado (el de SPICE) de una red de fasores. Cada elemento es una celda cuyo
  % nombre empieza con su tipo:
  %   {'Zx', p, q, z}: impedancia
  %   {'Ix', p, q, valor}: fuente de corriente cuya corriente va de p hacia q por dentro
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
      case 'I'
        p = ix(e{2}); q = ix(e{3});
        b(p) = b(p) - e{4}; b(q) = b(q) + e{4};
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
      case 'I'
        i.(e{1}) = e{4};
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
