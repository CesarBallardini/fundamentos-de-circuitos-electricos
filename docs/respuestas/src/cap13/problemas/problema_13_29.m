function problema_13_29()
  % Problema 13.29 (Alexander y Sadiku, 3.ª ed., sección 13.3): coeficiente de acoplamiento para una potencia dada.
  % |Zent| = 165/8 da una cuadrática en y = w^2 M^2/2900; para cada raíz, la energía en t = 1.5 s.
  omega = 1000; L1 = 30e-3; L2 = 50e-3;
  a = 2900; b = -2600; c = 1000 - (165 / 8)^2;
  y = [(-b - sqrt(b^2 - 4 * a * c)) / (2 * a), (-b + sqrt(b^2 - 4 * a * c)) / (2 * a)];
  k = zeros(1, 2); w = zeros(1, 2);
  for n = 1:2
    M = sqrt(2900 * y(n)) / omega;
    elementos = {{'Vs', 's', '0', 165}
                 {'Z10', 's', 'p', 10}
                 {'L1', 'p', '0', 1j * omega * L1}   % punto arriba
                 {'L2', 'q', 'g', 1j * omega * L2}   % punto arriba
                 {'K12', 'L1', 'L2', 1j * omega * M}
                 {'Z20', 'q', 'g', 20}
                 {'Vg', 'g', '0', 0}};   % el secundario se refiere a tierra
    [v, i] = red(elementos);
    t = 1.5;
    i1 = real(i.L1 * exp(1j * omega * t));
    i2 = real(i.L2 * exp(1j * omega * t));
    k(n) = M / sqrt(L1 * L2);
    w(n) = 0.5 * L1 * i1^2 + 0.5 * L2 * i2^2 + M * i1 * i2;
  end
  printf('k = %s\n', lista(k));
  printf('w(1.5 s) = %s J\n', lista(w));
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

function s = lista(x)
  % Valores reales separados por comas.
  s = strjoin(arrayfun(@(y) sprintf('%.6g', y), x, 'UniformOutput', false), ', ');
end
