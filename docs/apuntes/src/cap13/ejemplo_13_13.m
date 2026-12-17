function ejemplo_13_13()
  % Ejemplo 13.13 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 587): tres bobinas acopladas entre dos fuentes.
  % Análisis nodal modificado a w = 12 pi rad/s (equivalente al .ac de ngspice a 6 Hz).
  % Respuesta del libro: I2 = 0.2114/-75.75° A; I1 e I3 del libro no se obtienen de la figura 13.53.
  omega = 12 * pi;
  elementos = {{'V1', 'a', '0', 60 * exp(-1j * 10 * pi / 180)}
               {'Z70', 'a', 't', 70}
               {'Z2H', 't', 'b', 1j * omega * 2}
               {'V2', 'b', '0', 40}
               {'Z100', 'a', 'm', 100}
               {'L1', 'c', 'm', 1j * omega * 3}   % punto a la derecha (c)
               {'L2', 'c', 'b', 1j * omega * 3}   % punto a la izquierda (c)
               {'L3', 'd', 'c', 1j * omega * 4}   % punto abajo (d)
               {'Zc', 'd', '0', 1 / (1j * omega * 270e-6)}
               {'K12', 'L1', 'L2', 1j * omega * 1}
               {'K13', 'L1', 'L3', 1j * omega * 1.5}
               {'K23', 'L2', 'L3', 1j * omega * 2}};
  [v, i] = red(elementos);
  printf('I1 = %s A\n', cplx(-i.V1));
  printf('I2 = %s A\n', cplx(i.Z70));
  printf('I3 = %s A\n', cplx(-i.V2));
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
