function problema_13_81()
  % Problema 13.81 (Alexander y Sadiku, 3.ª ed., sección 13.8): bobinas acopladas a 100 Hz.
  % Análisis nodal modificado a 100 Hz (lo mismo que el .ac de ngspice).
  omega = 2 * pi * 100;
  elementos = {{'Vs', 's', '0', 120}
               {'Z70', 's', 'p', 70}
               {'Zc1', 'p', 'q', 1 / (1j * omega * 50e-6)}
               {'L8', 'q', '0', 1j * omega * 8}   % punto arriba
               {'L4', 'm', 'r', 1j * omega * 4}   % punto abajo (m)
               {'L2', 'm', 'g', 1j * omega * 2}   % punto arriba (m)
               {'K84', 'L8', 'L4', 1j * omega * 2}
               {'K82', 'L8', 'L2', 1j * omega * 1}
               {'Z100', 'r', 't', 100}
               {'Z3', 't', 'u', 1j * omega * 3}
               {'Z200', 'm', 'u', 200}
               {'Zc2', 'u', 'g', 1 / (1j * omega * 60e-6)}
               {'Vg', 'g', '0', 0}};   % el secundario se refiere a tierra
  [v, i] = red(elementos);
  printf('I1 = %s A\n', cplx(i.Z70));
  printf('I2 = %s A\n', cplx(i.Z100));
  printf('I3 = %s A\n', cplx(i.Zc2));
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
